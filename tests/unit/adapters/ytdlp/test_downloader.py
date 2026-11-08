"""Unit tests for :class:`YtdlpDownloader`.

Every test monkeypatches ``yt_dlp.YoutubeDL`` so there is zero real
network traffic. Live-network coverage lives in
``tests/integration/test_ingest_live.py`` and is skipped by default.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, ClassVar

import pytest
from yt_dlp.utils import DownloadError, ExtractorError

from vidscope.adapters.ytdlp import downloader as downloader_module
from vidscope.adapters.ytdlp.downloader import YtdlpDownloader
from vidscope.domain import IngestError, Platform

# ---------------------------------------------------------------------------
# Fakes
# ---------------------------------------------------------------------------


class FakeYoutubeDL:
    """A yt-dlp YoutubeDL stand-in that returns a pre-seeded info_dict.

    Tests swap the module-level ``yt_dlp.YoutubeDL`` symbol with a
    factory that closes over the info we want to return. ``__enter__``
    returns ``self`` so the downloader's context-manager usage works.
    """

    def __init__(
        self,
        info: dict[str, Any] | None = None,
        *,
        touch_file: Path | None = None,
        raise_on_extract: Exception | None = None,
    ) -> None:
        self._info = info
        self._touch_file = touch_file
        self._raise = raise_on_extract

    def __enter__(self) -> FakeYoutubeDL:
        return self

    def __exit__(self, *_args: object) -> None:
        pass

    def extract_info(
        self, url: str, *, download: bool = True
    ) -> dict[str, Any] | None:
        if self._raise is not None:
            raise self._raise
        if self._touch_file is not None:
            self._touch_file.parent.mkdir(parents=True, exist_ok=True)
            self._touch_file.write_bytes(b"fake media content")
        return self._info


def _install_fake(
    monkeypatch: pytest.MonkeyPatch,
    factory: Any,
) -> None:
    """Replace yt_dlp.YoutubeDL (as seen by the adapter) with ``factory``."""
    monkeypatch.setattr(downloader_module.yt_dlp, "YoutubeDL", factory)


# ---------------------------------------------------------------------------
# Happy path
# ---------------------------------------------------------------------------


class TestHappyPath:
    def test_youtube_returns_ingest_outcome(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        destination = tmp_path / "downloads"
        expected_file = destination / "abc123.mp4"

        info = {
            "id": "abc123",
            "extractor_key": "Youtube",
            "webpage_url": "https://www.youtube.com/watch?v=abc123",
            "title": "Hello world",
            "uploader": "Test Channel",
            "duration": 120.5,
            "upload_date": "20260401",
            "view_count": 1234,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info=info, touch_file=expected_file
            ),
        )

        dl = YtdlpDownloader()
        outcome = dl.download(
            "https://www.youtube.com/watch?v=abc123", str(destination)
        )

        assert outcome.platform is Platform.YOUTUBE
        assert outcome.platform_id == "abc123"
        assert outcome.url == "https://www.youtube.com/watch?v=abc123"
        assert outcome.media_path == str(expected_file)
        assert outcome.title == "Hello world"
        assert outcome.author == "Test Channel"
        assert outcome.duration == 120.5
        assert outcome.upload_date == "20260401"
        assert outcome.view_count == 1234
        assert expected_file.exists()

    def test_tiktok_extractor_mapped(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        destination = tmp_path / "d"
        expected_file = destination / "7000000.mp4"
        info = {
            "id": "7000000",
            "extractor_key": "TikTok",
            "webpage_url": "https://www.tiktok.com/@user/video/7000000",
            "title": "Trending clip",
            "uploader": "@user",
            "duration": 15.0,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info=info, touch_file=expected_file
            ),
        )

        outcome = YtdlpDownloader().download(
            "https://www.tiktok.com/@user/video/7000000", str(destination)
        )
        assert outcome.platform is Platform.TIKTOK

    def test_instagram_extractor_mapped(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        destination = tmp_path / "d"
        expected_file = destination / "Cabc.mp4"
        info = {
            "id": "Cabc",
            "extractor_key": "Instagram",
            "webpage_url": "https://www.instagram.com/reel/Cabc/",
            "title": "Reel",
            "uploader": "someone",
            "duration": 30.0,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info=info, touch_file=expected_file
            ),
        )

        outcome = YtdlpDownloader().download(
            "https://www.instagram.com/reel/Cabc/", str(destination)
        )
        assert outcome.platform is Platform.INSTAGRAM

    def test_extractor_with_colon_still_mapped(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """yt-dlp sometimes reports extractor_key like 'youtube:tab'.
        We should split on ':' and find the base extractor."""
        destination = tmp_path / "d"
        expected_file = destination / "xyz.mp4"
        info = {
            "id": "xyz",
            "extractor_key": "youtube:tab",
            "webpage_url": "https://www.youtube.com/playlist?list=xyz",
            "title": "Playlist entry",
            "uploader": "Channel",
            "duration": 5.0,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info=info, touch_file=expected_file
            ),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=xyz", str(destination)
        )
        assert outcome.platform is Platform.YOUTUBE

    def test_resolves_media_via_legacy_filename_field(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        destination = tmp_path / "d"
        expected_file = destination / "legacy.mp4"
        info = {
            "id": "legacy",
            "extractor_key": "Youtube",
            "_filename": str(expected_file),
            "title": "Old format",
            "uploader": "Old uploader",
            "duration": 60.0,
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info=info, touch_file=expected_file
            ),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=legacy", str(destination)
        )
        assert outcome.media_path == str(expected_file)

    def test_resolves_media_via_directory_glob_fallback(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        destination = tmp_path / "d"
        expected_file = destination / "fallback.webm"
        info = {
            "id": "fallback",
            "extractor_key": "Youtube",
            "title": "No filepath in info",
            "uploader": "Uploader",
            "duration": 10.0,
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info=info, touch_file=expected_file
            ),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=fallback", str(destination)
        )
        assert outcome.media_path == str(expected_file)


# ---------------------------------------------------------------------------
# Error translation
# ---------------------------------------------------------------------------


class TestErrorTranslation:
    def test_download_error_is_translated_and_retryable(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError("network hiccup")
            ),
        )

        dl = YtdlpDownloader()
        with pytest.raises(IngestError) as exc_info:
            dl.download("https://www.youtube.com/watch?v=xyz", str(tmp_path))

        err = exc_info.value
        assert err.retryable is True
        assert "network hiccup" in str(err)
        assert isinstance(err.cause, DownloadError)

    def test_permanent_unsupported_url_is_not_retryable(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError("Unsupported URL: foo")
            ),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://example.com/foo", str(tmp_path)
            )
        assert exc_info.value.retryable is False

    def test_permanent_video_unavailable_is_not_retryable(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError("video unavailable")
            ),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.youtube.com/watch?v=gone", str(tmp_path)
            )
        assert exc_info.value.retryable is False

    def test_extractor_error_is_translated(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=ExtractorError("extractor broke")
            ),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.instagram.com/reel/foo", str(tmp_path)
            )
        err = exc_info.value
        assert err.retryable is False  # default for extractor errors
        assert "extractor broke" in str(err)

    def test_extractor_error_can_be_retryable(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=ExtractorError(
                    "Service is temporarily unavailable, try again later"
                )
            ),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.tiktok.com/@user/video/1",
                str(tmp_path),
            )
        assert exc_info.value.retryable is True

    def test_unexpected_exception_becomes_non_retryable(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=RuntimeError("something weird")
            ),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.youtube.com/watch?v=x", str(tmp_path)
            )
        err = exc_info.value
        assert err.retryable is False
        assert "unexpected yt-dlp failure" in str(err)


class TestValidation:
    def test_empty_url_raises_ingest_error(self, tmp_path: Path) -> None:
        with pytest.raises(IngestError):
            YtdlpDownloader().download("", str(tmp_path))

    def test_whitespace_url_raises_ingest_error(self, tmp_path: Path) -> None:
        with pytest.raises(IngestError):
            YtdlpDownloader().download("   ", str(tmp_path))

    def test_missing_id_in_info_raises_ingest_error(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = {
            "extractor_key": "Youtube",
            "title": "No id",
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.youtube.com/watch?v=x", str(tmp_path)
            )
        assert "no 'id' field" in str(exc_info.value)

    def test_unknown_extractor_raises_ingest_error(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = {
            "id": "foo",
            "extractor_key": "vimeo",
            "title": "Not supported",
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://vimeo.com/foo", str(tmp_path)
            )
        assert "unsupported yt-dlp extractor" in str(exc_info.value)

    def test_none_info_raises_ingest_error(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=None),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.youtube.com/watch?v=none", str(tmp_path)
            )
        assert "no metadata" in str(exc_info.value)

    def test_missing_media_file_raises_ingest_error(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """yt-dlp returned info but the file doesn't exist on disk."""
        info = {
            "id": "ghost",
            "extractor_key": "Youtube",
            "title": "No file on disk",
            "uploader": "Nobody",
            "duration": 10.0,
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download(
                "https://www.youtube.com/watch?v=ghost", str(tmp_path)
            )
        assert "no media file was found" in str(exc_info.value)


# ---------------------------------------------------------------------------
# Cookies support (S07/T02)
# ---------------------------------------------------------------------------


class CapturingFakeYoutubeDL(FakeYoutubeDL):
    """Fake yt-dlp that records the options dict it was constructed with."""

    last_options: dict[str, Any] | None = None

    def __init__(
        self,
        options: dict[str, Any],
        *,
        info: dict[str, Any] | None = None,
        touch_file: Path | None = None,
        raise_on_extract: Exception | None = None,
    ) -> None:
        super().__init__(
            info=info,
            touch_file=touch_file,
            raise_on_extract=raise_on_extract,
        )
        type(self).last_options = options


class TestCookiesSupport:
    """T02: cookies_file parameter on YtdlpDownloader."""

    def test_no_cookies_file_means_no_cookiefile_in_options(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Default constructor (no cookies) must NOT inject cookiefile."""
        destination = tmp_path / "downloads"
        expected_file = destination / "abc.mp4"
        info = {
            "id": "abc",
            "extractor_key": "Youtube",
            "webpage_url": "https://www.youtube.com/watch?v=abc",
            "title": "No cookies needed",
            "uploader": "Test",
            "duration": 5.0,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        CapturingFakeYoutubeDL.last_options = None
        monkeypatch.setattr(
            downloader_module.yt_dlp,
            "YoutubeDL",
            lambda options: CapturingFakeYoutubeDL(
                options, info=info, touch_file=expected_file
            ),
        )

        YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(destination)
        )

        assert CapturingFakeYoutubeDL.last_options is not None
        assert "cookiefile" not in CapturingFakeYoutubeDL.last_options

    def test_cookies_file_added_to_options(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """When cookies_file points at an existing file, the cookiefile
        option is added to every yt-dlp invocation."""
        cookies = tmp_path / "cookies.txt"
        cookies.write_text("# Netscape HTTP Cookie File\n")

        destination = tmp_path / "downloads"
        expected_file = destination / "withcookies.mp4"
        info = {
            "id": "withcookies",
            "extractor_key": "Instagram",
            "webpage_url": "https://www.instagram.com/reel/withcookies/",
            "title": "Cookied Reel",
            "uploader": "test",
            "duration": 30.0,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        CapturingFakeYoutubeDL.last_options = None
        monkeypatch.setattr(
            downloader_module.yt_dlp,
            "YoutubeDL",
            lambda options: CapturingFakeYoutubeDL(
                options, info=info, touch_file=expected_file
            ),
        )

        dl = YtdlpDownloader(cookies_file=cookies)
        dl.download(
            "https://www.instagram.com/reel/withcookies/", str(destination)
        )

        assert CapturingFakeYoutubeDL.last_options is not None
        assert (
            CapturingFakeYoutubeDL.last_options.get("cookiefile")
            == str(cookies.resolve())
        )

    def test_missing_cookies_file_raises_at_init_time(
        self, tmp_path: Path
    ) -> None:
        """Init-time fail-fast: a missing cookies file raises IngestError
        immediately, not at the first download."""
        bad_path = tmp_path / "does-not-exist.txt"
        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader(cookies_file=bad_path)
        assert "cookies file not found" in str(exc_info.value)
        assert exc_info.value.retryable is False

    def test_cookies_path_pointing_at_directory_raises(
        self, tmp_path: Path
    ) -> None:
        """If the cookies path is a directory (typo'd to a folder), we
        catch that distinctly from 'not found' so the error message
        helps the user fix the right thing."""
        bad_dir = tmp_path / "subdir"
        bad_dir.mkdir()
        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader(cookies_file=bad_dir)
        assert "not a file" in str(exc_info.value)
        assert exc_info.value.retryable is False

    def test_cookies_path_with_tilde_is_expanded(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Tilde expansion in the cookies path so users can write
        ~/cookies.txt without resolving manually."""
        fake_home = tmp_path / "home"
        fake_home.mkdir()
        cookies = fake_home / "cookies.txt"
        cookies.write_text("# Netscape HTTP Cookie File\n")
        monkeypatch.setenv("HOME", str(fake_home))
        monkeypatch.setenv("USERPROFILE", str(fake_home))

        # The path uses ~/cookies.txt — must resolve to fake_home/cookies.txt
        dl = YtdlpDownloader(cookies_file=Path("~/cookies.txt"))
        # Read the resolved path back via _build_options
        opts = dl._build_options(tmp_path)
        assert opts.get("cookiefile") == str(cookies.resolve())


# ---------------------------------------------------------------------------
# Format spec
# ---------------------------------------------------------------------------


class TestFormatSpec:
    def test_default_includes_mp4(self, tmp_path: Path) -> None:
        opts = YtdlpDownloader()._build_options(tmp_path)
        assert "ext=mp4" in opts["format"]

    def test_default_includes_image_extensions(self, tmp_path: Path) -> None:
        opts = YtdlpDownloader()._build_options(tmp_path)
        fmt = opts["format"]
        assert "ext=jpg" in fmt
        assert "ext=png" in fmt
        assert "ext=webp" in fmt

    def test_custom_format_spec_is_used(self, tmp_path: Path) -> None:
        opts = YtdlpDownloader(format_spec="bestvideo+bestaudio/best")._build_options(tmp_path)
        assert opts["format"] == "bestvideo+bestaudio/best"

    def test_mp4_preferred_over_images(self, tmp_path: Path) -> None:
        fmt = YtdlpDownloader()._build_options(tmp_path)["format"]
        assert fmt.index("ext=mp4") < fmt.index("ext=jpg")


# ---------------------------------------------------------------------------
# M003: list_channel_videos
# ---------------------------------------------------------------------------


class _ListCapturingFake(FakeYoutubeDL):
    """Fake that captures the options dict and returns a preset flat info."""

    captured_options: ClassVar[dict[str, Any]] = {}

    def __init__(
        self,
        options: dict[str, Any],
        *,
        info: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(info=info)
        type(self).captured_options = options


class TestListChannelVideos:
    def test_returns_channel_entries(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = {
            "entries": [
                {"id": "v1", "webpage_url": "https://www.youtube.com/watch?v=v1"},
                {"id": "v2", "webpage_url": "https://www.youtube.com/watch?v=v2"},
                {"id": "v3", "webpage_url": "https://www.youtube.com/watch?v=v3"},
            ]
        }
        _install_fake(
            monkeypatch,
            lambda options: _ListCapturingFake(options, info=info),
        )

        entries = YtdlpDownloader().list_channel_videos(
            "https://www.youtube.com/@YouTube", limit=5
        )
        assert len(entries) == 3
        assert entries[0].platform_id == "v1"
        assert entries[0].url == "https://www.youtube.com/watch?v=v1"

    def test_passes_extract_flat_in_options(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda options: _ListCapturingFake(
                options, info={"entries": []}
            ),
        )
        YtdlpDownloader().list_channel_videos(
            "https://www.youtube.com/@YouTube", limit=3
        )
        assert _ListCapturingFake.captured_options.get("extract_flat") is True
        assert _ListCapturingFake.captured_options.get("playlist_items") == "1-3"

    def test_limit_caps_returned_entries(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = {
            "entries": [{"id": f"v{i}"} for i in range(10)]
        }
        _install_fake(
            monkeypatch,
            lambda options: _ListCapturingFake(options, info=info),
        )

        entries = YtdlpDownloader().list_channel_videos(
            "https://www.youtube.com/@YouTube", limit=5
        )
        assert len(entries) == 5

    def test_empty_url_raises(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        with pytest.raises(IngestError, match="empty"):
            YtdlpDownloader().list_channel_videos("", limit=5)

    def test_none_info_raises(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        _install_fake(
            monkeypatch,
            lambda options: _ListCapturingFake(options, info=None),
        )
        with pytest.raises(IngestError, match="no metadata"):
            YtdlpDownloader().list_channel_videos(
                "https://www.youtube.com/@YouTube", limit=5
            )

    def test_download_error_is_translated(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        class FailingFake(FakeYoutubeDL):
            def __init__(self, options: dict[str, Any]) -> None:
                super().__init__(
                    raise_on_extract=DownloadError("channel unavailable")
                )

        _install_fake(monkeypatch, FailingFake)

        with pytest.raises(IngestError, match="channel unavailable"):
            YtdlpDownloader().list_channel_videos(
                "https://www.youtube.com/@YouTube", limit=5
            )

    def test_skips_entries_without_id(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = {
            "entries": [
                {"id": "valid", "webpage_url": "https://www.youtube.com/watch?v=valid"},
                {},  # no id — skipped
                {"title": "no id either"},  # no id — skipped
                {"id": "valid2"},
            ]
        }
        _install_fake(
            monkeypatch,
            lambda options: _ListCapturingFake(options, info=info),
        )

        entries = YtdlpDownloader().list_channel_videos(
            "https://www.youtube.com/@YouTube", limit=10
        )
        assert len(entries) == 2
        assert [e.platform_id for e in entries] == ["valid", "valid2"]


# ---------------------------------------------------------------------------
# CookieAuthError detection (M005/S02)
# ---------------------------------------------------------------------------


class TestCookieAuthDetection:
    """yt-dlp errors mentioning auth markers should raise CookieAuthError."""

    def test_login_required_in_download_error_raises_cookie_auth(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        from vidscope.domain import CookieAuthError

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError(
                    "ERROR: [instagram] foo: login required to view this content"
                )
            ),
        )

        with pytest.raises(CookieAuthError, match="cookies missing or expired"):
            YtdlpDownloader().download(
                "https://www.instagram.com/reel/abc/", str(tmp_path)
            )

    def test_sign_in_to_confirm_in_extractor_error_raises_cookie_auth(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        from vidscope.domain import CookieAuthError

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=ExtractorError(
                    "Sign in to confirm you're not a bot"
                )
            ),
        )

        with pytest.raises(CookieAuthError, match="vidscope cookies test"):
            YtdlpDownloader().download(
                "https://www.youtube.com/shorts/xyz", str(tmp_path)
            )

    def test_non_auth_error_still_raises_plain_ingest_error(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        from vidscope.domain import CookieAuthError, IngestError

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError(
                    "ERROR: [generic] http error: connection refused"
                )
            ),
        )

        # Should be IngestError, NOT CookieAuthError
        with pytest.raises(IngestError) as exc_info:
            YtdlpDownloader().download("https://example.com/x", str(tmp_path))

        assert not isinstance(exc_info.value, CookieAuthError)


# ---------------------------------------------------------------------------
# probe() (M005/S02)
# ---------------------------------------------------------------------------


class TestProbe:
    def test_ok_returns_probe_status_ok_with_title(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from vidscope.ports import ProbeStatus

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                info={"id": "abc", "title": "My Test Reel"}
            ),
        )

        result = YtdlpDownloader().probe(
            "https://www.instagram.com/reel/abc/"
        )
        assert result.status == ProbeStatus.OK
        assert result.title == "My Test Reel"
        assert "My Test Reel" in result.detail

    def test_empty_url_returns_error(self) -> None:
        from vidscope.ports import ProbeStatus

        result = YtdlpDownloader().probe("")
        assert result.status == ProbeStatus.ERROR
        assert "empty" in result.detail

    def test_auth_required_when_login_required(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from vidscope.ports import ProbeStatus

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError(
                    "ERROR: login required to view this content"
                )
            ),
        )

        result = YtdlpDownloader().probe(
            "https://www.instagram.com/reel/private/"
        )
        assert result.status == ProbeStatus.AUTH_REQUIRED
        assert "authentication required" in result.detail

    def test_unsupported_url(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from vidscope.ports import ProbeStatus

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError(
                    "ERROR: Unsupported URL: https://example.com/foo"
                )
            ),
        )

        result = YtdlpDownloader().probe("https://example.com/foo")
        assert result.status == ProbeStatus.UNSUPPORTED

    def test_video_unavailable_returns_not_found(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from vidscope.ports import ProbeStatus

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=DownloadError("Video unavailable")
            ),
        )

        result = YtdlpDownloader().probe("https://youtube.com/shorts/dead")
        assert result.status == ProbeStatus.NOT_FOUND

    def test_unexpected_exception_returns_error(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        from vidscope.ports import ProbeStatus

        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(
                raise_on_extract=RuntimeError("boom")
            ),
        )

        result = YtdlpDownloader().probe("https://example.com/x")
        assert result.status == ProbeStatus.ERROR
        assert "boom" in result.detail


# ---------------------------------------------------------------------------
# M006/S01 — ProbeResult creator fields (T12)
# ---------------------------------------------------------------------------


class TestProbeCreatorExtraction:
    """Verify that YtdlpDownloader.probe populates the 6 new creator
    fields added to ProbeResult in S01-P01."""

    def test_uploader_fields_populated_from_info_dict(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Core creator fields are extracted from a full info_dict."""
        from vidscope.ports import ProbeStatus

        info: dict[str, Any] = {
            "id": "UC_abc",
            "title": "My video",
            "uploader": "AliceChannel",
            "uploader_id": "UC_aliceid",
            "uploader_url": "https://www.youtube.com/@Alice",
            "channel_follower_count": 42000,
            "uploader_thumbnail": "https://yt3.ggpht.com/alice.jpg",
            "channel_verified": True,
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        result = YtdlpDownloader().probe("https://www.youtube.com/watch?v=UC_abc")

        assert result.status == ProbeStatus.OK
        assert result.uploader == "AliceChannel"
        assert result.uploader_id == "UC_aliceid"
        assert result.uploader_url == "https://www.youtube.com/@Alice"
        assert result.channel_follower_count == 42000
        assert result.uploader_thumbnail == "https://yt3.ggpht.com/alice.jpg"
        assert result.uploader_verified is True

    def test_uploader_thumbnail_as_list_of_dicts(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """When uploader_thumbnail is a list of dicts, the first url is used."""
        from vidscope.ports import ProbeStatus

        info: dict[str, Any] = {
            "id": "v2",
            "title": "Bob video",
            "uploader": "BobCreator",
            "uploader_id": "bob_id",
            "uploader_thumbnail": [
                {"url": "https://yt3.ggpht.com/bob_small.jpg", "width": 48},
                {"url": "https://yt3.ggpht.com/bob_large.jpg", "width": 240},
            ],
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        result = YtdlpDownloader().probe("https://www.youtube.com/watch?v=v2")

        assert result.status == ProbeStatus.OK
        assert result.uploader_thumbnail == "https://yt3.ggpht.com/bob_small.jpg"

    def test_channel_follower_count_fallback_and_none_verified(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """channel_followers is used as fallback; uploader_verified=None
        when neither channel_verified nor uploader_verified is in info."""
        from vidscope.ports import ProbeStatus

        info: dict[str, Any] = {
            "id": "v3",
            "title": "TikTok video",
            "uploader": "TikToker",
            "uploader_id": "tt_123",
            "channel_followers": 9999,
            # No channel_verified / uploader_verified key → None
        }
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        result = YtdlpDownloader().probe("https://www.tiktok.com/@TikToker/video/v3")

        assert result.status == ProbeStatus.OK
        assert result.channel_follower_count == 9999
        assert result.uploader_verified is None

    def test_all_creator_fields_none_when_info_lacks_them(
        self, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Minimal info_dict (only id + title) leaves all creator fields None —
        backward-compatible with existing probe callers."""
        from vidscope.ports import ProbeStatus

        info: dict[str, Any] = {"id": "minimal", "title": "Minimal"}
        _install_fake(
            monkeypatch,
            lambda *_args, **_kwargs: FakeYoutubeDL(info=info),
        )

        result = YtdlpDownloader().probe("https://www.instagram.com/reel/minimal/")

        assert result.status == ProbeStatus.OK
        assert result.uploader is None
        assert result.uploader_id is None
        assert result.uploader_url is None
        assert result.channel_follower_count is None
        assert result.uploader_thumbnail is None
        assert result.uploader_verified is None


# ---------------------------------------------------------------------------
# M006/S02-P02 — Creator info extraction (D-01 / D-02)
# ---------------------------------------------------------------------------


class TestCreatorInfoExtraction:
    """Creator metadata extraction from yt-dlp info_dict.

    S02-P02 (D-01): ``YtdlpDownloader.download()`` populates
    ``IngestOutcome.creator_info`` when ``uploader_id`` is available.

    S02-P02 (D-02): When ``uploader_id`` is absent or empty, ingest
    still succeeds and ``outcome.creator_info is None`` (the downstream
    IngestStage will log a WARNING and save the video with
    ``creator_id=NULL``).
    """

    def test_populates_creator_info_when_uploader_id_present(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        destination = tmp_path / "d"
        expected_file = destination / "v1.mp4"
        info = {
            "id": "v1",
            "extractor_key": "Youtube",
            "title": "hi",
            "uploader": "Alice Channel",
            "uploader_id": "UC_alice",
            "uploader_url": "https://youtube.com/c/alice",
            "channel_follower_count": 1234,
            "uploader_thumbnail": "https://yt3.ggpht.com/alice.jpg",
            "channel_verified": True,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=v1", str(destination)
        )

        assert outcome.creator_info is not None
        assert outcome.creator_info["platform_user_id"] == "UC_alice"
        assert outcome.creator_info["handle"] == "Alice Channel"
        assert outcome.creator_info["display_name"] == "Alice Channel"
        assert (
            outcome.creator_info["profile_url"]
            == "https://youtube.com/c/alice"
        )
        assert (
            outcome.creator_info["avatar_url"]
            == "https://yt3.ggpht.com/alice.jpg"
        )
        assert outcome.creator_info["follower_count"] == 1234
        assert outcome.creator_info["is_verified"] is True

    def test_creator_info_none_when_uploader_id_absent(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """D-02 canonical case: yt-dlp extractor did not expose
        uploader_id. Ingest must still succeed; creator_info is None."""
        destination = tmp_path / "d"
        expected_file = destination / "v2.mp4"
        info = {
            "id": "v2",
            "extractor_key": "Youtube",
            "title": "compilation",
            "uploader": "Some Compilation",
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=v2", str(destination)
        )

        assert outcome.platform is Platform.YOUTUBE
        assert outcome.title == "compilation"
        assert outcome.creator_info is None

    def test_creator_info_none_when_uploader_id_empty_string(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Empty string uploader_id is treated as absent (D-02)."""
        destination = tmp_path / "d"
        expected_file = destination / "v3.mp4"
        info = {
            "id": "v3",
            "extractor_key": "Youtube",
            "uploader_id": "",
            "uploader": "x",
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=v3", str(destination)
        )
        assert outcome.creator_info is None

    def test_creator_info_only_platform_user_id_when_others_absent(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Minimal happy path — uploader_id alone is enough to build
        CreatorInfo; all other fields degrade to None."""
        destination = tmp_path / "d"
        expected_file = destination / "v4.mp4"
        info = {
            "id": "v4",
            "extractor_key": "Youtube",
            "uploader_id": "UC_minimal",
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=v4", str(destination)
        )

        assert outcome.creator_info is not None
        assert outcome.creator_info["platform_user_id"] == "UC_minimal"
        assert outcome.creator_info["handle"] is None
        assert outcome.creator_info["display_name"] is None
        assert outcome.creator_info["profile_url"] is None
        assert outcome.creator_info["avatar_url"] is None
        assert outcome.creator_info["follower_count"] is None
        assert outcome.creator_info["is_verified"] is None

    def test_creator_info_falls_back_to_channel_id(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """When ``uploader_id`` is absent, ``channel_id`` is used
        (YouTube extractor variant)."""
        destination = tmp_path / "d"
        expected_file = destination / "v5.mp4"
        info = {
            "id": "v5",
            "extractor_key": "Youtube",
            "channel_id": "UC_channel_fallback",
            "channel": "Fallback Channel",
            "channel_url": "https://youtube.com/channel/UC_channel_fallback",
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=v5", str(destination)
        )

        assert outcome.creator_info is not None
        assert outcome.creator_info["platform_user_id"] == "UC_channel_fallback"
        assert outcome.creator_info["display_name"] == "Fallback Channel"
        assert (
            outcome.creator_info["profile_url"]
            == "https://youtube.com/channel/UC_channel_fallback"
        )

    def test_creator_info_avatar_from_list_shape(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """yt-dlp sometimes returns uploader_thumbnail as a list of dicts."""
        destination = tmp_path / "d"
        expected_file = destination / "v6.mp4"
        info = {
            "id": "v6",
            "extractor_key": "Tiktok",
            "uploader_id": "123456",
            "uploader": "tokker",
            "uploader_thumbnail": [
                {"url": "https://tiktokcdn/avatar1.jpg", "width": 480},
                {"url": "https://tiktokcdn/avatar2.jpg", "width": 100},
            ],
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.tiktok.com/@tokker/video/v6", str(destination)
        )

        assert outcome.creator_info is not None
        assert (
            outcome.creator_info["avatar_url"]
            == "https://tiktokcdn/avatar1.jpg"
        )

    def test_creator_info_follower_count_non_int_degrades_to_none(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """_int_or_none delegation — bad follower count doesn't crash."""
        destination = tmp_path / "d"
        expected_file = destination / "v7.mp4"
        info = {
            "id": "v7",
            "extractor_key": "Youtube",
            "uploader_id": "UC_noint",
            "uploader": "x",
            "channel_follower_count": "not_an_int",
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=v7", str(destination)
        )

        assert outcome.creator_info is not None
        assert outcome.creator_info["follower_count"] is None

    def test_creator_info_follower_count_fallback_channel_followers(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Some extractors use ``channel_followers`` instead of
        ``channel_follower_count`` — fallback must work."""
        destination = tmp_path / "d"
        expected_file = destination / "v8.mp4"
        info = {
            "id": "v8",
            "extractor_key": "Tiktok",
            "uploader_id": "999",
            "uploader": "t",
            "channel_followers": 50000,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.tiktok.com/@t/video/v8", str(destination)
        )

        assert outcome.creator_info is not None
        assert outcome.creator_info["follower_count"] == 50000

    def test_existing_happy_path_test_still_passes_with_creator_info(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        """Regression: original TestHappyPath fixture (no uploader_id)
        must still produce a valid outcome; creator_info is None because
        uploader_id was absent from that fixture."""
        destination = tmp_path / "d"
        expected_file = destination / "abc123.mp4"
        info = {
            "id": "abc123",
            "extractor_key": "Youtube",
            "webpage_url": "https://www.youtube.com/watch?v=abc123",
            "title": "Hello world",
            "uploader": "Test Channel",
            "duration": 120.5,
            "upload_date": "20260401",
            "view_count": 1234,
            "requested_downloads": [{"filepath": str(expected_file)}],
        }
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(info=info, touch_file=expected_file),
        )

        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc123", str(destination)
        )

        assert outcome.platform is Platform.YOUTUBE
        assert outcome.title == "Hello world"
        assert outcome.author == "Test Channel"
        assert outcome.view_count == 1234
        assert outcome.creator_info is None


# ---------------------------------------------------------------------------
# M007/S03-P01 T02 — _extract_mentions / _extract_hashtags / _extract_music_artist
# ---------------------------------------------------------------------------


class TestExtractMentions:
    """Unit tests for the private helper _extract_mentions.

    Each test calls _extract_mentions directly with a description string
    and verifies the returned tuple of Mention objects.
    """

    def test_description_with_mentions_returns_correct_handles(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        ms = _extract_mentions(
            "Check #Cooking @alice https://shop.com", Platform.TIKTOK
        )
        handles = {m.handle.lower() for m in ms}
        assert "alice" in handles

    def test_multiple_mentions_all_captured(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        ms = _extract_mentions(
            "@alice @bob @charlie_xyz and @d.e", Platform.YOUTUBE
        )
        assert len(ms) == 4
        handles = {m.handle.lower() for m in ms}
        assert handles == {"alice", "bob", "charlie_xyz", "d.e"}

    def test_dedup_same_handle_returns_one_mention(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        ms = _extract_mentions("@alice @alice", Platform.YOUTUBE)
        assert len(ms) == 1
        assert ms[0].handle.lower() == "alice"

    def test_empty_description_returns_empty_tuple(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        assert _extract_mentions("", Platform.YOUTUBE) == ()

    def test_none_description_returns_empty_tuple(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        assert _extract_mentions(None, Platform.YOUTUBE) == ()

    def test_mentions_have_video_id_placeholder_zero(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform, VideoId

        ms = _extract_mentions("@bob", Platform.YOUTUBE)
        assert len(ms) == 1
        assert ms[0].video_id == VideoId(0)

    def test_mentions_have_platform_none(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        ms = _extract_mentions("@alice", Platform.TIKTOK)
        assert len(ms) == 1
        assert ms[0].platform is None

    def test_two_mentions_two_bots(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_mentions
        from vidscope.domain import Platform

        ms = _extract_mentions("@alice and @bob_x @alice", Platform.TIKTOK)
        assert len(ms) == 2
        assert {m.handle.lower() for m in ms} == {"alice", "bob_x"}


class TestExtractHashtags:
    """Unit tests for the private helper _extract_hashtags."""

    def test_tags_list_returned_as_tuple(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_hashtags

        t = _extract_hashtags({"tags": ["a", "b", "#c"]})
        assert t == ("a", "b", "#c")

    def test_missing_tags_key_returns_empty(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_hashtags

        assert _extract_hashtags({}) == ()

    def test_none_tags_returns_empty(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_hashtags

        assert _extract_hashtags({"tags": None}) == ()

    def test_empty_tags_list_returns_empty(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_hashtags

        assert _extract_hashtags({"tags": []}) == ()

    def test_falsy_entries_stripped(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_hashtags

        t = _extract_hashtags({"tags": ["cooking", "", "recipe"]})
        assert t == ("cooking", "recipe")


class TestExtractMusicArtist:
    """Unit tests for the private helper _extract_music_artist."""

    def test_artists_list_returns_first(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_music_artist

        assert (
            _extract_music_artist({"artists": ["First", "Second"]}) == "First"
        )

    def test_artist_singular_fallback(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_music_artist

        assert _extract_music_artist({"artist": "Fallback"}) == "Fallback"

    def test_no_music_keys_returns_none(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_music_artist

        assert _extract_music_artist({}) is None

    def test_empty_artists_list_falls_back_to_artist(self) -> None:
        from vidscope.adapters.ytdlp.downloader import _extract_music_artist

        assert (
            _extract_music_artist({"artists": [], "artist": "Fallback"})
            == "Fallback"
        )


class TestInfoToOutcomeM007:
    """Integration tests: _info_to_outcome carries M007 fields through."""

    def _make_info(self, tmp_path: Path, **extra: object) -> dict[str, Any]:
        """Build a minimal valid info dict with an actual file on disk."""
        dest = tmp_path / "abc.mp4"
        dest.write_bytes(b"fake")
        base: dict[str, Any] = {
            "id": "abc",
            "extractor_key": "Youtube",
            "webpage_url": "https://www.youtube.com/watch?v=abc",
            "title": "Test",
            "uploader": "Channel",
            "duration": 10.0,
            "requested_downloads": [{"filepath": str(dest)}],
        }
        base.update(extra)
        return base

    def test_description_propagated(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(
            tmp_path,
            description="Check #Cooking @alice https://shop.com",
        )
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.description == "Check #Cooking @alice https://shop.com"

    def test_hashtags_from_tags(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(
            tmp_path,
            tags=["cooking", "recipe", "#Dessert"],
        )
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.hashtags == ("cooking", "recipe", "#Dessert")

    def test_mentions_extracted_from_description(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(
            tmp_path,
            description="@alice @bob @charlie_xyz and @d.e",
        )
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert len(outcome.mentions) == 4
        handles = {m.handle.lower() for m in outcome.mentions}
        assert handles == {"alice", "bob", "charlie_xyz", "d.e"}

    def test_music_track_and_artist_extracted(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(
            tmp_path,
            track="Original sound",
            artists=["@creator123"],
        )
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.music_track == "Original sound"
        assert outcome.music_artist == "@creator123"

    def test_artist_singular_fallback_in_outcome(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(tmp_path, artist="Fallback")
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.music_artist == "Fallback"

    def test_artists_list_returns_first_artist_only(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(tmp_path, artists=["A", "B"])
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.music_artist == "A"

    def test_no_m007_keys_means_all_none_or_empty(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(tmp_path)
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.description is None
        assert outcome.hashtags == ()
        assert outcome.mentions == ()
        assert outcome.music_track is None
        assert outcome.music_artist is None


class TestInfoToOutcomeEngagement:
    """R061 — yt-dlp info_dict engagement counters flow into IngestOutcome."""

    def _make_info(self, tmp_path: Path, **extra: object) -> dict[str, Any]:
        """Build a minimal valid info dict with an actual file on disk."""
        dest = tmp_path / "abc.mp4"
        dest.write_bytes(b"fake")
        base: dict[str, Any] = {
            "id": "abc",
            "extractor_key": "Youtube",
            "webpage_url": "https://www.youtube.com/watch?v=abc",
            "title": "Test",
            "uploader": "Channel",
            "duration": 10.0,
            "requested_downloads": [{"filepath": str(dest)}],
        }
        base.update(extra)
        return base

    def test_like_count_extracted_from_info(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(tmp_path, like_count=500, comment_count=30)
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.like_count == 500
        assert outcome.comment_count == 30

    def test_missing_engagement_gives_none(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(tmp_path)  # pas de like_count ni comment_count
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.like_count is None
        assert outcome.comment_count is None

    def test_null_engagement_gives_none(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        info = self._make_info(tmp_path, like_count=None, comment_count=None)
        _install_fake(
            monkeypatch,
            lambda *_a, **_k: FakeYoutubeDL(
                info=info, touch_file=Path(str(tmp_path / "abc.mp4"))
            ),
        )
        outcome = YtdlpDownloader().download(
            "https://www.youtube.com/watch?v=abc", str(tmp_path)
        )
        assert outcome.like_count is None
        assert outcome.comment_count is None


# ---------------------------------------------------------------------------
# Instagram image-only posts: yt-dlp refuses ("No video formats found")
# but lists the slides, so the adapter downloads them itself.
# ---------------------------------------------------------------------------


class _FakeResponse:
    def __init__(self, data: bytes, content_type: str = "image/jpeg") -> None:
        self._data = data
        self.headers = {"Content-Type": content_type}

    def read(self) -> bytes:
        return self._data

    def close(self) -> None:
        pass


class FakeImageYoutubeDL:
    """First call (download=True) refuses; the metadata call lists the slides."""

    def __init__(
        self,
        info: dict[str, Any],
        *,
        responses: dict[str, _FakeResponse] | None = None,
        refusal: str = "ERROR: [Instagram] X: No video formats found!",
    ) -> None:
        self._info = info
        self._responses = responses or {}
        self._refusal = refusal
        self.options_seen: list[dict[str, Any]] = []

    def factory(self, options: dict[str, Any]) -> FakeImageYoutubeDL:
        self.options_seen.append(dict(options))
        return self

    def __enter__(self) -> FakeImageYoutubeDL:
        return self

    def __exit__(self, *_args: object) -> None:
        pass

    def extract_info(self, url: str, *, download: bool = True) -> dict[str, Any]:
        if download:
            raise DownloadError(self._refusal)
        return self._info

    def urlopen(self, url: str) -> _FakeResponse:
        return self._responses.get(url, _FakeResponse(b"", "image/jpeg"))


def _carousel_info(urls: list[str]) -> dict[str, Any]:
    return {
        "_type": "playlist",
        "id": "DfeYz3ZlYPk",
        "title": "Post by someone",
        "description": "Caption with #claude and @someone",
        "uploader": "someone",
        "upload_date": "20261101",
        "like_count": 12,
        "entries": [
            {
                "id": f"DfeYz3ZlYPk_{i}",
                "thumbnails": [
                    {"url": f"{u}?small", "width": 150, "height": 150},
                    {"url": u, "width": 1080, "height": 1350},
                ],
            }
            for i, u in enumerate(urls)
        ],
    }


class TestInstagramImageOnlyPost:
    _URL = "https://www.instagram.com/p/DfeYz3ZlYPk/"

    def _download(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path, fake: FakeImageYoutubeDL
    ):
        _install_fake(monkeypatch, fake.factory)
        return YtdlpDownloader().download(self._URL, str(tmp_path))

    def test_downloads_every_slide_as_a_carousel(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        urls = ["https://cdn/a.jpg", "https://cdn/b.jpg", "https://cdn/c.jpg"]
        fake = FakeImageYoutubeDL(
            _carousel_info(urls),
            responses={u: _FakeResponse(f"img-{i}".encode()) for i, u in enumerate(urls)},
        )

        outcome = self._download(monkeypatch, tmp_path, fake)

        assert outcome.media_type.value == "carousel"
        assert [Path(p).name for p in outcome.carousel_items] == [
            "slide_0000.jpg",
            "slide_0001.jpg",
            "slide_0002.jpg",
        ]
        assert Path(outcome.carousel_items[1]).read_bytes() == b"img-1"
        assert outcome.platform is Platform.INSTAGRAM
        assert outcome.platform_id == "DfeYz3ZlYPk"
        assert outcome.author == "someone"
        assert outcome.description == "Caption with #claude and @someone"
        assert outcome.like_count == 12

    def test_picks_the_largest_thumbnail(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        big = "https://cdn/big.jpg"
        fake = FakeImageYoutubeDL(
            _carousel_info([big]),
            responses={big: _FakeResponse(b"big-image")},
        )

        outcome = self._download(monkeypatch, tmp_path, fake)

        assert outcome.media_type.value == "image"
        assert Path(outcome.media_path).read_bytes() == b"big-image"

    def test_metadata_call_tolerates_missing_formats(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        url = "https://cdn/a.jpg"
        fake = FakeImageYoutubeDL(
            _carousel_info([url]), responses={url: _FakeResponse(b"x")}
        )

        self._download(monkeypatch, tmp_path, fake)

        metadata_options = fake.options_seen[-1]
        assert metadata_options["ignore_no_formats_error"] is True
        assert metadata_options["skip_download"] is True
        assert "format" not in metadata_options

    def test_non_image_responses_are_skipped(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        good, bad = "https://cdn/good.jpg", "https://cdn/bad.jpg"
        fake = FakeImageYoutubeDL(
            _carousel_info([bad, good]),
            responses={
                bad: _FakeResponse(b"<html>", "text/html"),
                good: _FakeResponse(b"ok", "image/webp"),
            },
        )

        outcome = self._download(monkeypatch, tmp_path, fake)

        assert Path(outcome.media_path).name == "slide_0000.webp"

    def test_no_downloadable_image_reraises_the_original_error(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        fake = FakeImageYoutubeDL(_carousel_info(["https://cdn/a.jpg"]))  # empty bodies

        with pytest.raises(IngestError, match="No video formats found"):
            self._download(monkeypatch, tmp_path, fake)

    def test_other_platforms_do_not_use_the_image_fallback(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        fake = FakeImageYoutubeDL(_carousel_info(["https://cdn/a.jpg"]))
        _install_fake(monkeypatch, fake.factory)

        with pytest.raises(IngestError):
            YtdlpDownloader().download("https://www.tiktok.com/@u/video/1", str(tmp_path))

        assert len(fake.options_seen) == 1  # no second, metadata-only call


def _embed_page(slides: list[dict[str, Any]], caption: str = "Hi #ux @tool") -> bytes:
    import json as _json

    media = {
        "shortcode": "DfeYz3ZlYPk",
        "owner": {"username": "uxbrainy"},
        "taken_at_timestamp": 1_793_000_000,
        "edge_liked_by": {"count": 293},
        "edge_media_to_comment": {"count": 4},
        "edge_media_to_caption": {"edges": [{"node": {"text": caption}}]},
        "edge_sidecar_to_children": {"edges": [{"node": s} for s in slides]},
    }
    context = _json.dumps({"context": {}, "gql_data": {"shortcode_media": media}})
    page = f'<script>x({{"isSidecar":true,"contextJSON":{_json.dumps(context)}}});</script>'
    return page.encode()


class TestInstagramEmbedFallback:
    _URL = "https://www.instagram.com/p/DfeYz3ZlYPk/"
    _EMBED = "https://www.instagram.com/p/DfeYz3ZlYPk/embed/captioned/"

    def _info_without_images(self) -> dict[str, Any]:
        return {
            "_type": "playlist",
            "id": "DfeYz3ZlYPk",
            "entries": [{"id": "a", "formats": []}, {"id": "b", "formats": []}],
        }

    def test_reads_slides_from_the_embed_page(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        slides = [
            {"is_video": False, "display_url": "https://cdn/1.jpg"},
            {"is_video": True, "display_url": "https://cdn/video-cover.jpg"},
            {"is_video": False, "display_url": "https://cdn/2.jpg"},
        ]
        fake = FakeImageYoutubeDL(
            self._info_without_images(),
            responses={
                self._EMBED: _FakeResponse(_embed_page(slides), "text/html"),
                "https://cdn/1.jpg": _FakeResponse(b"one"),
                "https://cdn/2.jpg": _FakeResponse(b"two"),
            },
        )
        _install_fake(monkeypatch, fake.factory)

        outcome = YtdlpDownloader().download(self._URL, str(tmp_path))

        assert outcome.media_type.value == "carousel"
        assert [Path(p).read_bytes() for p in outcome.carousel_items] == [b"one", b"two"]
        assert outcome.platform_id == "DfeYz3ZlYPk"
        assert outcome.author == "uxbrainy"
        assert outcome.description == "Hi #ux @tool"
        assert outcome.like_count == 293
        assert outcome.comment_count == 4

    def test_error_explains_why_the_embed_page_failed(
        self, monkeypatch: pytest.MonkeyPatch, tmp_path: Path
    ) -> None:
        fake = FakeImageYoutubeDL(
            self._info_without_images(),
            responses={self._EMBED: _FakeResponse(b"<html>login</html>", "text/html")},
        )
        _install_fake(monkeypatch, fake.factory)

        with pytest.raises(IngestError) as excinfo:
            YtdlpDownloader().download(self._URL, str(tmp_path))

        assert "embed page has no media data" in str(excinfo.value)
