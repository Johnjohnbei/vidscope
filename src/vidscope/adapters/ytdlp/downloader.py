"""YtdlpDownloader — yt-dlp implementation of the Downloader port.

Wraps :class:`yt_dlp.YoutubeDL` behind the Downloader Protocol from
:mod:`vidscope.ports.pipeline`. Every yt-dlp exception is translated
into a typed :class:`~vidscope.domain.errors.IngestError` with the
original exception preserved in ``cause``.

Design notes
------------

- **Single place where yt-dlp is imported.** Every other layer in the
  codebase goes through the :class:`Downloader` Protocol. When yt-dlp
  breaks upstream — and it will, periodically, especially for
  Instagram — the blast radius is confined to this file.

- **Retryable classification.** Transient failures (network errors,
  rate limits, CDN hiccups) are marked ``retryable=True`` so the
  pipeline runner can decide to re-invoke the stage on a later run.
  Permanent failures (unsupported URL, video unavailable, extractor
  broken) are ``retryable=False``.

- **Format selection.** ``format='best[ext=mp4]/best'`` asks yt-dlp
  for the best mp4 when available and falls back to the best-quality
  format of any container. mp4 is the default because faster-whisper
  (S03) and ffmpeg (S04) both handle it natively on every platform.

- **Extractor → Platform mapping.** yt-dlp identifies each platform
  via an extractor name string. We translate those strings to our
  :class:`Platform` enum. Unknown extractors raise an IngestError —
  we never return a platform we can't name.

- **Quiet mode by default.** yt-dlp prints progress to stderr by
  default; we pass ``quiet=True`` + ``no_warnings=True`` so the CLI
  output stays clean. Callers who need progress can wire a progress
  hook later.
"""

from __future__ import annotations

import itertools
import json
import logging
import re
from datetime import UTC, datetime
from pathlib import Path
from typing import Any, Final

import yt_dlp
from yt_dlp.utils import DownloadError, ExtractorError

from vidscope.domain import (
    CookieAuthError,
    IngestError,
    MediaType,
    Mention,
    Platform,
    PlatformId,
    VideoId,
)
from vidscope.ports import ChannelEntry, CreatorInfo, IngestOutcome, ProbeResult, ProbeStatus

__all__ = ["YtdlpDownloader"]


# Maps yt-dlp extractor ``ie_key`` values (or their lowercased forms)
# to our :class:`Platform` enum. Keys are lowercased for lookup.
_EXTRACTOR_TO_PLATFORM: Final[dict[str, Platform]] = {
    "youtube": Platform.YOUTUBE,
    "youtubetab": Platform.YOUTUBE,
    "youtubeclip": Platform.YOUTUBE,
    "youtubeshorts": Platform.YOUTUBE,
    "tiktok": Platform.TIKTOK,
    "instagram": Platform.INSTAGRAM,
    "instagramstory": Platform.INSTAGRAM,
}


# Substrings in an error message that indicate a permanent failure
# (not worth retrying). Matched case-insensitively.
_PERMANENT_ERROR_MARKERS: Final[tuple[str, ...]] = (
    "unsupported url",
    "video unavailable",
    "private video",
    "members-only",
    "requested format is not available",
    "is not a valid url",
    "no video formats found",
)

# Substrings that indicate the platform is asking for authentication
# (cookies missing, expired, or insufficient). Matched case-insensitively.
# When detected, we raise CookieAuthError instead of generic IngestError.
_COOKIE_AUTH_MARKERS: Final[tuple[str, ...]] = (
    "login required",
    "cookies needed",
    "use --cookies",
    "rate-limit reached",
    "this content isn't available",
    "this video is private",
    "sign in to confirm",
    "requires login",
    "restricted video",
    "age-restricted",
)


_logger = logging.getLogger(__name__)

_EMBED_URL = "https://www.instagram.com/p/{shortcode}/embed/captioned/"
_SHORTCODE_RE = re.compile(r"instagram\.com/(?:[\w.]+/)?(?:p|reel|reels|tv)/([\w-]+)")
_EMBED_CONTEXT_MARKER = '"contextJSON":'

# yt-dlp cannot download image-only Instagram posts: it reports one of these
# messages although the post and the login are fine. The slides are still
# listed in the metadata, so we fetch them ourselves.
_NO_VIDEO_MARKERS: Final[tuple[str, ...]] = (
    "no video formats found",
    "there is no video in this post",
)

# Instagram allows at most 20 items per carousel.
_MAX_SLIDES: Final[int] = 20

_IMAGE_CONTENT_TYPES: Final[dict[str, str]] = {
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/png": ".png",
    "image/webp": ".webp",
}


class YtdlpDownloader:
    """Downloader port implementation backed by yt-dlp.

    Parameters
    ----------
    format_spec:
        Optional override for yt-dlp's ``format`` option. Default
        ``'best[ext=mp4]/best'`` picks the best mp4 available and
        falls back to the best-quality format regardless of container.
    cookies_file:
        Optional path to a Netscape-format cookies file. When set,
        yt-dlp uses these cookies for every download — required by
        Instagram public Reels as of 2026-04 (R025) and useful for
        age-gated YouTube content and private TikTok videos. The
        path is validated at init time: if it does not exist, the
        constructor raises :class:`IngestError` (retryable=False)
        immediately so a misconfiguration fails loud at startup
        instead of silently degrading to "no cookies" or crashing
        on the first download.
    """

    def __init__(
        self,
        *,
        format_spec: str = "best[ext=mp4]/best[ext=jpg]/best[ext=png]/best[ext=webp]/best",
        cookies_file: Path | None = None,
    ) -> None:
        self._format_spec = format_spec
        self._cookies_file: Path | None = None

        if cookies_file is not None:
            resolved = Path(cookies_file).expanduser().resolve()
            if not resolved.exists():
                raise IngestError(
                    f"cookies file not found: {resolved}",
                    retryable=False,
                )
            if not resolved.is_file():
                raise IngestError(
                    f"cookies path is not a file: {resolved}",
                    retryable=False,
                )
            self._cookies_file = resolved

    # ------------------------------------------------------------------
    # Downloader protocol
    # ------------------------------------------------------------------

    def download(self, url: str, destination_dir: str) -> IngestOutcome:
        """Download ``url`` into ``destination_dir`` and return an
        :class:`IngestOutcome`.

        Raises
        ------
        IngestError
            Any failure during extraction or download. ``cause``
            carries the original yt-dlp exception.
        """
        if not url or not url.strip():
            raise IngestError("url is empty", retryable=False)

        dest = Path(destination_dir)
        dest.mkdir(parents=True, exist_ok=True)

        options = self._build_options(dest)

        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                info = ydl.extract_info(url, download=True)
        except DownloadError as exc:
            slides, reason = self._try_image_slides(url, dest, exc)
            if slides is not None:
                return slides
            raise _with_fallback_note(_translate_download_error(exc, url), reason) from exc
        except ExtractorError as exc:
            slides, reason = self._try_image_slides(url, dest, exc)
            if slides is not None:
                return slides
            raise _with_fallback_note(_translate_extractor_error(exc, url), reason) from exc
        except Exception as exc:
            # Any other exception is unexpected — wrap as a non-retryable
            # IngestError so the runner records it and stops.
            raise IngestError(
                f"unexpected yt-dlp failure for {url!r}: {exc}",
                cause=exc,
                retryable=False,
            ) from exc

        if info is None:
            raise IngestError(
                f"yt-dlp returned no metadata for {url!r}",
                retryable=False,
            )

        return _info_to_outcome(info, url=url, destination_dir=dest)

    def _try_image_slides(
        self, url: str, dest: Path, error: Exception
    ) -> tuple[IngestOutcome | None, str | None]:
        """Fetch the image slides of an image-only Instagram post.

        Returns ``(outcome, None)`` on success. Otherwise ``(None, reason)``
        so the caller re-raises the original error, annotated with *reason*
        (``None`` when the fallback does not apply to this error).
        """
        if not _is_instagram_url(url) or not _is_no_video_error(str(error)):
            return None, None

        options = self._build_options(dest)
        options["skip_download"] = True
        options["ignore_no_formats_error"] = True
        options.pop("format", None)

        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                info = ydl.extract_info(url, download=False)
                if not isinstance(info, dict):
                    return None, "metadata extraction returned nothing"
                try:
                    return _slides_to_outcome(ydl, info, url=url, destination_dir=dest), None
                except ValueError as first:
                    # Instagram often omits image URLs from the metadata yt-dlp
                    # gets for carousels: read them from the public embed page.
                    try:
                        return _embed_slides_to_outcome(ydl, url, dest), None
                    except Exception as second:
                        detail = f"{type(second).__name__}: {second}"
                        return None, f"{first} | embed page: {detail}"[:600]
        except Exception as exc:  # best effort: the caller reports the original error
            _logger.warning("instagram image fallback failed for %s: %s", url, exc)
            return None, f"{type(exc).__name__}: {exc}"[:300]

    def list_channel_videos(
        self, url: str, *, limit: int = 10
    ) -> list[ChannelEntry]:
        """List recent videos for a channel/account URL using yt-dlp's
        ``extract_flat`` mode.

        This is the cheap listing path used by the watchlist refresh
        loop (M003). ``extract_flat=True`` tells yt-dlp to return
        just the video IDs without fetching full metadata or
        downloading, which keeps the call fast (~0.5s for a YouTube
        channel on a fresh connection).

        Raises
        ------
        IngestError
            On any listing failure (unsupported platform, rate limit,
            channel not found, etc.). Cookie-gated channels raise with
            the usual yt-dlp auth error.
        """
        if not url or not url.strip():
            raise IngestError("url is empty", retryable=False)

        options: dict[str, Any] = {
            "quiet": True,
            "no_warnings": True,
            "noprogress": True,
            "extract_flat": True,
            "playlist_items": f"1-{limit}",
            "skip_download": True,
            "ignoreerrors": False,
        }
        if self._cookies_file is not None:
            options["cookiefile"] = str(self._cookies_file)

        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                info = ydl.extract_info(url, download=False)
        except DownloadError as exc:
            raise _translate_download_error(exc, url) from exc
        except ExtractorError as exc:
            raise _translate_extractor_error(exc, url) from exc
        except Exception as exc:
            raise IngestError(
                f"unexpected yt-dlp failure listing {url!r}: {exc}",
                cause=exc,
                retryable=False,
            ) from exc

        if info is None:
            raise IngestError(
                f"yt-dlp returned no metadata for channel {url!r}",
                retryable=False,
            )

        entries = info.get("entries") or []
        if not isinstance(entries, list):
            # Some extractors return a generator; drain it
            entries = list(entries)

        results: list[ChannelEntry] = []
        for entry in entries[:limit]:
            if not isinstance(entry, dict):
                continue
            raw_id = entry.get("id")
            if not raw_id:
                continue
            entry_url = (
                entry.get("webpage_url")
                or entry.get("url")
                or f"https://www.youtube.com/watch?v={raw_id}"
            )
            results.append(
                ChannelEntry(
                    platform_id=PlatformId(str(raw_id)),
                    url=str(entry_url),
                )
            )

        return results

    def probe(self, url: str) -> ProbeResult:
        """Fetch metadata only for ``url`` without downloading media.

        Returns a :class:`ProbeResult` describing the outcome — never
        raises. Used by ``vidscope cookies test`` to verify that
        cookies authenticate against gated platforms.
        """
        if not url or not url.strip():
            return ProbeResult(
                status=ProbeStatus.ERROR,
                url=url,
                detail="url is empty",
            )

        options: dict[str, Any] = {
            "quiet": True,
            "no_warnings": True,
            "noprogress": True,
            "skip_download": True,
            "ignoreerrors": False,
        }
        if self._cookies_file is not None:
            options["cookiefile"] = str(self._cookies_file)

        try:
            with yt_dlp.YoutubeDL(options) as ydl:
                info = ydl.extract_info(url, download=False)
        except DownloadError as exc:
            return _translate_probe_error(exc, url)
        except ExtractorError as exc:
            return _translate_probe_error(exc, url)
        except Exception as exc:
            return ProbeResult(
                status=ProbeStatus.ERROR,
                url=url,
                detail=f"unexpected yt-dlp failure: {exc}",
            )

        if info is None:
            return ProbeResult(
                status=ProbeStatus.NOT_FOUND,
                url=url,
                detail="yt-dlp returned no metadata",
            )

        title = info.get("title") if isinstance(info, dict) else None
        info_d: dict[str, Any] = info if isinstance(info, dict) else {}
        return ProbeResult(
            status=ProbeStatus.OK,
            url=url,
            detail=f"resolved: {title or info_d.get('id', '?')}",
            title=title if isinstance(title, str) else None,
            uploader=_str_or_none(info_d.get("uploader")),
            uploader_id=_str_or_none(info_d.get("uploader_id")),
            uploader_url=_str_or_none(info_d.get("uploader_url")),
            channel_follower_count=_int_or_none(
                info_d.get("channel_follower_count") or info_d.get("channel_followers")
            ),
            uploader_thumbnail=_resolve_thumbnail(info_d.get("uploader_thumbnail")),
            uploader_verified=_bool_or_none(
                info_d.get("channel_verified") or info_d.get("uploader_verified")
            ),
        )

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    def _build_options(self, destination_dir: Path) -> dict[str, Any]:
        """Return the yt-dlp options dict for this downloader.

        The options live here so overriding the class (or instantiating
        with a different ``format_spec``) is the only way to change
        behavior — no module-level globals.
        """
        options: dict[str, Any] = {
            "format": self._format_spec,
            "outtmpl": str(destination_dir / "%(id)s.%(ext)s"),
            "quiet": True,
            "no_warnings": True,
            "noprogress": True,
            "writeinfojson": False,
            "writesubtitles": False,
            "writeautomaticsub": False,
            "skip_download": False,
            "ignoreerrors": False,
        }
        if self._cookies_file is not None:
            # yt-dlp expects a string path here, not a Path object.
            options["cookiefile"] = str(self._cookies_file)
        return options


# ---------------------------------------------------------------------------
# Translators — yt-dlp info_dict / exceptions → domain types
# ---------------------------------------------------------------------------


def _info_to_outcome(
    info: dict[str, Any],
    *,
    url: str,
    destination_dir: Path,
) -> IngestOutcome:
    """Translate a yt-dlp ``info_dict`` into an :class:`IngestOutcome`.

    Raises
    ------
    IngestError
        If the info dict is missing the minimum required fields
        (id and a resolvable media path).
    """
    platform = _platform_from_info(info)
    raw_id = info.get("id")
    if not raw_id:
        raise IngestError(
            f"yt-dlp info_dict has no 'id' field for {url!r}",
            retryable=False,
        )

    platform_id = PlatformId(str(raw_id))

    media_type, media_paths = _detect_media_type_and_paths(
        info, destination_dir, platform_id
    )
    if not media_paths:
        raise IngestError(
            f"yt-dlp downloaded {url!r} but no media file was found in "
            f"{destination_dir}",
            retryable=False,
        )

    carousel_items: tuple[str, ...] = (
        tuple(str(p) for p in media_paths)
        if media_type == MediaType.CAROUSEL
        else ()
    )

    return IngestOutcome(
        platform=platform,
        platform_id=platform_id,
        url=str(info.get("webpage_url") or url),
        media_path=str(media_paths[0]),
        title=_str_or_none(info.get("title")),
        author=_str_or_none(info.get("uploader") or info.get("channel")),
        duration=_float_or_none(info.get("duration")),
        upload_date=_str_or_none(info.get("upload_date")),
        view_count=_int_or_none(info.get("view_count")),
        creator_info=_build_creator_info(info),
        description=_str_or_none(info.get("description")),
        hashtags=_extract_hashtags(info),
        mentions=_extract_mentions(info.get("description"), platform),
        music_track=_str_or_none(info.get("track")),
        music_artist=_extract_music_artist(info),
        media_type=media_type,
        carousel_items=carousel_items,
        like_count=_int_or_none(info.get("like_count")),
        comment_count=_int_or_none(info.get("comment_count")),
    )


def _platform_from_info(info: dict[str, Any]) -> Platform:
    """Look up a :class:`Platform` from a yt-dlp info_dict.

    Tries ``extractor_key`` first (canonical), then ``extractor``
    (lowercase fallback). Raises IngestError for anything we don't
    recognize.
    """
    extractor = info.get("extractor_key") or info.get("extractor") or ""
    key = str(extractor).lower()
    # Some extractor keys include colons ('youtube:tab') — normalize by
    # splitting on ':' and trying the first segment too.
    candidates = [key, key.split(":", 1)[0]]
    for candidate in candidates:
        if candidate in _EXTRACTOR_TO_PLATFORM:
            return _EXTRACTOR_TO_PLATFORM[candidate]
    raise IngestError(
        f"unsupported yt-dlp extractor: {extractor!r}. "
        f"Supported extractors: {sorted(_EXTRACTOR_TO_PLATFORM.keys())}",
        retryable=False,
    )


def _resolve_media_path(
    info: dict[str, Any],
    destination_dir: Path,
    platform_id: PlatformId,
) -> Path | None:
    """Find the actual downloaded file on disk.

    Internal helper for :func:`_detect_media_type_and_paths`. Encapsulates
    the multi-strategy search for the downloaded file path (via yt-dlp
    info_dict or directory scan).

    Preference order:
    1. ``info['requested_downloads'][0]['filepath']`` (yt-dlp 2024+)
    2. ``info['_filename']`` (older yt-dlp)
    3. Scan ``destination_dir`` for a file whose stem matches the id
    """
    requested = info.get("requested_downloads")
    if isinstance(requested, list) and requested:
        first = requested[0]
        if isinstance(first, dict):
            filepath = first.get("filepath") or first.get("_filename")
            if filepath:
                candidate = Path(str(filepath))
                if candidate.exists():
                    return candidate

    legacy = info.get("_filename")
    if legacy:
        candidate = Path(str(legacy))
        if candidate.exists():
            return candidate

    # Last resort: glob the destination directory for a file whose
    # stem equals the platform id (outtmpl is "%(id)s.%(ext)s").
    matches = list(destination_dir.glob(f"{platform_id}.*"))
    if matches:
        # Prefer files that aren't intermediate (no .part, no .info.json)
        for match in matches:
            if match.suffix in (".part", ".json", ".tmp"):
                continue
            return match
        return matches[0]

    return None


def _translate_download_error(exc: DownloadError, url: str) -> IngestError:
    message = str(exc)
    if _is_cookie_auth_error(message):
        return CookieAuthError(
            f"yt-dlp download failed for {url!r}: cookies missing or expired. "
            f"Run `vidscope cookies test {url}` to verify your cookies.",
            url=url,
            cause=exc,
        )
    retryable = not _is_permanent_error(message)
    return IngestError(
        f"yt-dlp download failed for {url!r}: {message}",
        cause=exc,
        retryable=retryable,
    )


def _translate_extractor_error(exc: ExtractorError, url: str) -> IngestError:
    message = str(exc)
    if _is_cookie_auth_error(message):
        return CookieAuthError(
            f"yt-dlp extractor failed for {url!r}: cookies missing or expired. "
            f"Run `vidscope cookies test {url}` to verify your cookies.",
            url=url,
            cause=exc,
        )
    # Extractor errors are usually permanent (the URL is malformed or
    # the platform changed its HTML). Mark retryable only if the error
    # explicitly mentions a transient condition.
    retryable = "temporarily" in message.lower() or "try again" in message.lower()
    return IngestError(
        f"yt-dlp extractor failed for {url!r}: {message}",
        cause=exc,
        retryable=retryable,
    )


def _is_permanent_error(message: str) -> bool:
    lowered = message.lower()
    return any(marker in lowered for marker in _PERMANENT_ERROR_MARKERS)


def _is_cookie_auth_error(message: str) -> bool:
    lowered = message.lower()
    return any(marker in lowered for marker in _COOKIE_AUTH_MARKERS)


def _with_fallback_note(error: IngestError, reason: str | None) -> IngestError:
    """Append why the image-slide fallback failed, keeping the error's type."""
    if not reason:
        return error
    note = f"{error.message} | image fallback: {reason}"
    error.message = note
    error.args = (note, *error.args[1:])
    return error


def _describe_images(entry: dict[str, Any], info: dict[str, Any]) -> str:
    """Short diagnostic of the image-related fields yt-dlp returned."""
    keys = sorted(k for k in {*entry, *info} if "thumb" in k or "image" in k or "url" in k)
    return (
        f"image keys: {keys}; entry thumbnails={str(entry.get('thumbnails'))[:160]!r}; "
        f"entry thumbnail={str(entry.get('thumbnail'))[:100]!r}; "
        f"post thumbnails={str(info.get('thumbnails'))[:160]!r}; "
        f"formats={str(entry.get('formats'))[:80]!r}"
    )


def _is_instagram_url(url: str) -> bool:
    return "instagram.com" in url.lower()


def _is_no_video_error(message: str) -> bool:
    lowered = message.lower()
    return any(marker in lowered for marker in _NO_VIDEO_MARKERS)


def _best_image_url(entry: dict[str, Any]) -> str | None:
    """Return the largest image URL listed for one carousel entry."""
    thumbnails = [
        t for t in (entry.get("thumbnails") or []) if isinstance(t, dict) and t.get("url")
    ]
    if thumbnails:
        best = max(thumbnails, key=_thumbnail_size)
        return str(best["url"])
    return _str_or_none(entry.get("thumbnail"))


def _thumbnail_size(thumbnail: dict[str, Any]) -> tuple[int, int]:
    width = _int_or_none(thumbnail.get("width")) or 0
    height = _int_or_none(thumbnail.get("height")) or 0
    return width * height, width


def _fetch_slide(ydl: Any, image_url: str) -> tuple[bytes, str] | None:
    """Download one image through yt-dlp's own session (cookies, headers)."""
    response = ydl.urlopen(image_url)
    try:
        data = response.read()
        content_type = str(response.headers.get("Content-Type") or "")
    finally:
        response.close()
    content_type = content_type.split(";", maxsplit=1)[0].strip().lower()
    if not data or (content_type and not content_type.startswith("image/")):
        return None
    return data, _IMAGE_CONTENT_TYPES.get(content_type, ".jpg")


def _slides_to_outcome(
    ydl: Any,
    info: dict[str, Any],
    *,
    url: str,
    destination_dir: Path,
) -> IngestOutcome:
    """Download every slide image of an image-only Instagram post.

    Raises ``ValueError`` with a short reason when nothing can be saved.
    """
    raw_entries = info.get("entries")
    entries: list[dict[str, Any]] = (
        [e for e in itertools.islice(raw_entries, _MAX_SLIDES) if isinstance(e, dict)]
        if raw_entries is not None
        else [info]
    )
    if not entries:
        raise ValueError("yt-dlp listed no entries for this post")

    # Playlist-level fields are often absent for carousels: fall back to the
    # first slide's metadata.
    merged: dict[str, Any] = dict(entries[0])
    merged.update({k: v for k, v in info.items() if k != "entries" and v not in (None, "")})
    raw_id = merged.get("id")
    if not raw_id:
        raise ValueError("yt-dlp returned no post id")

    paths: list[Path] = []
    missing_url = 0
    refused = 0
    for entry in entries:
        image_url = _best_image_url(entry)
        if image_url is None:
            missing_url += 1
            continue
        fetched = _fetch_slide(ydl, image_url)
        if fetched is None:
            refused += 1
            continue
        data, extension = fetched
        path = destination_dir / f"slide_{len(paths):04d}{extension}"
        path.write_bytes(data)
        paths.append(path)

    if not paths:
        raise ValueError(
            f"no slide image saved ({len(entries)} entries, {missing_url} without "
            f"image url, {refused} not an image; {_describe_images(entries[0], info)})"
        )

    media_type = MediaType.CAROUSEL if len(paths) > 1 else MediaType.IMAGE
    platform = Platform.INSTAGRAM
    return IngestOutcome(
        platform=platform,
        platform_id=PlatformId(str(raw_id)),
        url=str(merged.get("webpage_url") or url),
        media_path=str(paths[0]),
        title=_str_or_none(merged.get("title")),
        author=_str_or_none(merged.get("uploader") or merged.get("channel")),
        upload_date=_str_or_none(merged.get("upload_date")),
        creator_info=_build_creator_info(merged),
        description=_str_or_none(merged.get("description")),
        hashtags=_extract_hashtags(merged),
        mentions=_extract_mentions(merged.get("description"), platform),
        media_type=media_type,
        carousel_items=tuple(str(p) for p in paths) if media_type == MediaType.CAROUSEL else (),
        like_count=_int_or_none(merged.get("like_count")),
        comment_count=_int_or_none(merged.get("comment_count")),
    )


def _parse_embed_media(page: str) -> dict[str, Any] | None:
    """Return the ``shortcode_media`` object embedded in an Instagram embed page."""
    start = page.find(_EMBED_CONTEXT_MARKER)
    if start < 0:
        return None
    try:
        raw, _ = json.JSONDecoder().raw_decode(page, start + len(_EMBED_CONTEXT_MARKER))
        context = json.loads(raw)
    except (ValueError, TypeError):
        return None
    gql = context.get("gql_data") if isinstance(context, dict) else None
    media = gql.get("shortcode_media") if isinstance(gql, dict) else None
    return media if isinstance(media, dict) else None


def _embed_image_url(node: dict[str, Any]) -> str | None:
    """Best image URL of one embed node (a slide, or the post itself)."""
    resources = [
        r for r in (node.get("display_resources") or []) if isinstance(r, dict) and r.get("url")
    ]
    display = _str_or_none(node.get("display_url"))
    if display:
        return display
    if resources:
        best = max(resources, key=lambda r: _int_or_none(r.get("config_width")) or 0)
        return str(best["url"])
    return None


def _embed_slides_to_outcome(ydl: Any, url: str, destination_dir: Path) -> IngestOutcome:
    """Download the slides of an Instagram post from its public embed page.

    Raises ``ValueError`` with a short reason when nothing can be saved.
    """
    match = _SHORTCODE_RE.search(url)
    if match is None:
        raise ValueError("no shortcode in the url")
    shortcode = match.group(1)

    response = ydl.urlopen(_EMBED_URL.format(shortcode=shortcode))
    try:
        page = response.read().decode("utf-8", errors="replace")
    finally:
        response.close()
    media = _parse_embed_media(page)
    if media is None:
        raise ValueError("embed page has no media data")

    edges = (media.get("edge_sidecar_to_children") or {}).get("edges") or []
    nodes = [e["node"] for e in edges if isinstance(e, dict) and isinstance(e.get("node"), dict)]
    if not nodes:
        nodes = [media]
    image_urls = [
        u for u in (_embed_image_url(n) for n in nodes if not n.get("is_video")) if u
    ]
    if not image_urls:
        raise ValueError(f"embed page lists {len(nodes)} slides but no image url")

    paths: list[Path] = []
    for image_url in image_urls[:_MAX_SLIDES]:
        fetched = _fetch_slide(ydl, image_url)
        if fetched is None:
            continue
        data, extension = fetched
        path = destination_dir / f"slide_{len(paths):04d}{extension}"
        path.write_bytes(data)
        paths.append(path)
    if not paths:
        raise ValueError(f"none of the {len(image_urls)} slide images could be downloaded")

    caption_edges = (media.get("edge_media_to_caption") or {}).get("edges") or []
    caption = None
    if caption_edges and isinstance(caption_edges[0], dict):
        caption = _str_or_none((caption_edges[0].get("node") or {}).get("text"))
    username = _str_or_none((media.get("owner") or {}).get("username"))
    timestamp = _int_or_none(media.get("taken_at_timestamp"))
    merged: dict[str, Any] = {
        "id": shortcode,
        "uploader": username,
        "channel": username,
        "description": caption,
        "like_count": _int_or_none((media.get("edge_liked_by") or {}).get("count")),
        "comment_count": _int_or_none(
            (media.get("edge_media_to_comment") or {}).get("count")
        ),
    }
    if timestamp:
        merged["upload_date"] = datetime.fromtimestamp(timestamp, tz=UTC).strftime("%Y%m%d")

    media_type = MediaType.CAROUSEL if len(paths) > 1 else MediaType.IMAGE
    platform = Platform.INSTAGRAM
    return IngestOutcome(
        platform=platform,
        platform_id=PlatformId(shortcode),
        url=url,
        media_path=str(paths[0]),
        title=f"Post by {username}" if username else None,
        author=username,
        upload_date=_str_or_none(merged.get("upload_date")),
        creator_info=_build_creator_info(merged),
        description=caption,
        hashtags=_extract_hashtags(merged),
        mentions=_extract_mentions(caption, platform),
        media_type=media_type,
        carousel_items=tuple(str(p) for p in paths) if media_type == MediaType.CAROUSEL else (),
        like_count=_int_or_none(merged.get("like_count")),
        comment_count=_int_or_none(merged.get("comment_count")),
    )


def _translate_probe_error(
    exc: DownloadError | ExtractorError, url: str
) -> ProbeResult:
    """Translate a yt-dlp exception into a :class:`ProbeResult`.

    Walks the same auth-marker list as the download translators so the
    probe and the download stage agree on what counts as a cookie
    failure.
    """
    message = str(exc)
    lowered = message.lower()

    if _is_cookie_auth_error(message):
        return ProbeResult(
            status=ProbeStatus.AUTH_REQUIRED,
            url=url,
            detail=f"authentication required: {message[:200]}",
        )
    if "unsupported url" in lowered or "is not a valid url" in lowered:
        return ProbeResult(
            status=ProbeStatus.UNSUPPORTED,
            url=url,
            detail=message[:200],
        )
    if "video unavailable" in lowered or "not found" in lowered:
        return ProbeResult(
            status=ProbeStatus.NOT_FOUND,
            url=url,
            detail=message[:200],
        )
    if "name resolution" in lowered or "connection" in lowered or "timed out" in lowered:
        return ProbeResult(
            status=ProbeStatus.NETWORK_ERROR,
            url=url,
            detail=message[:200],
        )
    return ProbeResult(
        status=ProbeStatus.ERROR,
        url=url,
        detail=message[:200],
    )


def _str_or_none(value: Any) -> str | None:
    if value is None:
        return None
    text = str(value).strip()
    return text or None


def _int_or_none(value: Any) -> int | None:
    if value is None:
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def _float_or_none(value: Any) -> float | None:
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _bool_or_none(value: Any) -> bool | None:
    if value is None:
        return None
    return bool(value)


def _resolve_thumbnail(raw: Any) -> str | None:
    if raw is None:
        return None
    if isinstance(raw, str):
        return raw or None
    if isinstance(raw, list) and raw:
        first = raw[0]
        if isinstance(first, dict):
            return _str_or_none(first.get("url"))
        if isinstance(first, str):
            return first or None
    return None


def _build_creator_info(info: dict[str, Any]) -> CreatorInfo | None:
    uid = _str_or_none(info.get("uploader_id") or info.get("channel_id"))
    if not uid:
        return None
    uploader = _str_or_none(info.get("uploader") or info.get("channel"))
    return CreatorInfo(
        platform_user_id=uid,
        handle=uploader,
        display_name=uploader,
        profile_url=_str_or_none(info.get("uploader_url") or info.get("channel_url")),
        avatar_url=_resolve_thumbnail(info.get("uploader_thumbnail")),
        follower_count=_int_or_none(
            info.get("channel_follower_count") or info.get("channel_followers")
        ),
        is_verified=_bool_or_none(
            info.get("channel_verified") or info.get("uploader_verified")
        ),
    )


_IMAGE_EXTENSIONS: Final[frozenset[str]] = frozenset({
    ".jpg", ".jpeg", ".png", ".webp", ".gif", ".bmp", ".avif",
})


def _detect_media_type_and_paths(
    info: dict[str, Any],
    destination_dir: Path,
    platform_id: PlatformId,
) -> tuple[MediaType, list[Path]]:
    """Return the inferred MediaType and all downloaded file paths.

    - Multiple requested_downloads → CAROUSEL (Instagram sidecar / album)
    - Single download with image extension → IMAGE
    - Otherwise → VIDEO
    """
    requested = info.get("requested_downloads")
    if isinstance(requested, list) and len(requested) > 1:
        paths: list[Path] = []
        for entry in requested:
            if not isinstance(entry, dict):
                continue
            fp = entry.get("filepath") or entry.get("_filename")
            if fp:
                candidate = Path(str(fp))
                if candidate.exists():
                    paths.append(candidate)
        if len(paths) > 1:
            return MediaType.CAROUSEL, paths
        if len(paths) == 1:
            if paths[0].suffix.lower() in _IMAGE_EXTENSIONS:
                return MediaType.IMAGE, paths
            return MediaType.VIDEO, paths

    single = _resolve_media_path(info, destination_dir, platform_id)
    if single is None:
        return MediaType.VIDEO, []
    if single.suffix.lower() in _IMAGE_EXTENSIONS:
        return MediaType.IMAGE, [single]
    return MediaType.VIDEO, [single]


_MENTION_RE = re.compile(r"@([\w.]+)")


def _extract_mentions(
    description: str | None, platform: Platform
) -> tuple[Mention, ...]:
    if not description:
        return ()
    seen: set[str] = set()
    result: list[Mention] = []
    for m in _MENTION_RE.finditer(description):
        handle = m.group(1).lower()
        if handle in seen:
            continue
        seen.add(handle)
        result.append(Mention(video_id=VideoId(0), handle=handle, platform=None))
    return tuple(result)


def _extract_hashtags(info: dict[str, Any]) -> tuple[str, ...]:
    tags = info.get("tags")
    if not tags:
        return ()
    return tuple(t for t in tags if t)


def _extract_music_artist(info: dict[str, Any]) -> str | None:
    artists = info.get("artists")
    if artists:
        return _str_or_none(artists[0])
    return _str_or_none(info.get("artist"))
