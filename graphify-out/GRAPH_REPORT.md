# Graph Report - vidscope  (2026-12-02)

## Corpus Check
- 303 files · ~168,595 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7098 nodes · 16273 edges · 103 communities detected
- Extraction: 57% EXTRACTED · 43% INFERRED · 0% AMBIGUOUS · INFERRED: 7046 edges (avg confidence: 0.59)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]
- [[_COMMUNITY_Community 15|Community 15]]
- [[_COMMUNITY_Community 16|Community 16]]
- [[_COMMUNITY_Community 17|Community 17]]
- [[_COMMUNITY_Community 18|Community 18]]
- [[_COMMUNITY_Community 19|Community 19]]
- [[_COMMUNITY_Community 20|Community 20]]
- [[_COMMUNITY_Community 21|Community 21]]
- [[_COMMUNITY_Community 22|Community 22]]
- [[_COMMUNITY_Community 23|Community 23]]
- [[_COMMUNITY_Community 24|Community 24]]
- [[_COMMUNITY_Community 25|Community 25]]
- [[_COMMUNITY_Community 26|Community 26]]
- [[_COMMUNITY_Community 27|Community 27]]
- [[_COMMUNITY_Community 28|Community 28]]
- [[_COMMUNITY_Community 29|Community 29]]
- [[_COMMUNITY_Community 30|Community 30]]
- [[_COMMUNITY_Community 31|Community 31]]
- [[_COMMUNITY_Community 32|Community 32]]
- [[_COMMUNITY_Community 33|Community 33]]
- [[_COMMUNITY_Community 34|Community 34]]
- [[_COMMUNITY_Community 35|Community 35]]
- [[_COMMUNITY_Community 36|Community 36]]
- [[_COMMUNITY_Community 37|Community 37]]
- [[_COMMUNITY_Community 38|Community 38]]
- [[_COMMUNITY_Community 39|Community 39]]
- [[_COMMUNITY_Community 40|Community 40]]
- [[_COMMUNITY_Community 41|Community 41]]
- [[_COMMUNITY_Community 42|Community 42]]
- [[_COMMUNITY_Community 43|Community 43]]
- [[_COMMUNITY_Community 44|Community 44]]
- [[_COMMUNITY_Community 45|Community 45]]
- [[_COMMUNITY_Community 46|Community 46]]
- [[_COMMUNITY_Community 47|Community 47]]
- [[_COMMUNITY_Community 48|Community 48]]
- [[_COMMUNITY_Community 49|Community 49]]
- [[_COMMUNITY_Community 50|Community 50]]
- [[_COMMUNITY_Community 51|Community 51]]
- [[_COMMUNITY_Community 52|Community 52]]
- [[_COMMUNITY_Community 53|Community 53]]
- [[_COMMUNITY_Community 54|Community 54]]
- [[_COMMUNITY_Community 55|Community 55]]
- [[_COMMUNITY_Community 56|Community 56]]
- [[_COMMUNITY_Community 57|Community 57]]
- [[_COMMUNITY_Community 58|Community 58]]
- [[_COMMUNITY_Community 59|Community 59]]
- [[_COMMUNITY_Community 60|Community 60]]
- [[_COMMUNITY_Community 61|Community 61]]
- [[_COMMUNITY_Community 62|Community 62]]
- [[_COMMUNITY_Community 63|Community 63]]
- [[_COMMUNITY_Community 64|Community 64]]
- [[_COMMUNITY_Community 65|Community 65]]
- [[_COMMUNITY_Community 66|Community 66]]
- [[_COMMUNITY_Community 67|Community 67]]
- [[_COMMUNITY_Community 68|Community 68]]
- [[_COMMUNITY_Community 69|Community 69]]
- [[_COMMUNITY_Community 70|Community 70]]
- [[_COMMUNITY_Community 71|Community 71]]
- [[_COMMUNITY_Community 72|Community 72]]
- [[_COMMUNITY_Community 73|Community 73]]
- [[_COMMUNITY_Community 74|Community 74]]
- [[_COMMUNITY_Community 75|Community 75]]
- [[_COMMUNITY_Community 76|Community 76]]
- [[_COMMUNITY_Community 77|Community 77]]
- [[_COMMUNITY_Community 78|Community 78]]
- [[_COMMUNITY_Community 79|Community 79]]
- [[_COMMUNITY_Community 80|Community 80]]
- [[_COMMUNITY_Community 81|Community 81]]
- [[_COMMUNITY_Community 82|Community 82]]
- [[_COMMUNITY_Community 83|Community 83]]
- [[_COMMUNITY_Community 84|Community 84]]
- [[_COMMUNITY_Community 85|Community 85]]
- [[_COMMUNITY_Community 86|Community 86]]
- [[_COMMUNITY_Community 87|Community 87]]
- [[_COMMUNITY_Community 88|Community 88]]
- [[_COMMUNITY_Community 89|Community 89]]
- [[_COMMUNITY_Community 90|Community 90]]
- [[_COMMUNITY_Community 91|Community 91]]
- [[_COMMUNITY_Community 92|Community 92]]
- [[_COMMUNITY_Community 93|Community 93]]
- [[_COMMUNITY_Community 94|Community 94]]
- [[_COMMUNITY_Community 95|Community 95]]
- [[_COMMUNITY_Community 98|Community 98]]
- [[_COMMUNITY_Community 126|Community 126]]
- [[_COMMUNITY_Community 127|Community 127]]
- [[_COMMUNITY_Community 128|Community 128]]
- [[_COMMUNITY_Community 129|Community 129]]
- [[_COMMUNITY_Community 130|Community 130]]
- [[_COMMUNITY_Community 131|Community 131]]

## God Nodes (most connected - your core abstractions)
1. `SqliteUnitOfWork` - 332 edges
2. `StorageError` - 163 edges
3. `YtdlpDownloader` - 161 edges
4. `VidScope ports layer.  Protocol-only interfaces describing everything the appl` - 154 edges
5. `Container` - 109 edges
6. `StageName` - 105 edges
7. `ShowVideoResult` - 102 edges
8. `Video` - 96 edges
9. `UnitOfWork` - 91 edges
10. `StorageError` - 90 edges

## Surprising Connections (you probably didn't know these)
- `YAML-backed :class:`TaxonomyCatalog` implementation.  Loads ``config/taxonomy.` --uses--> `TaxonomyCatalog`  [INFERRED]
  src\vidscope\adapters\config\yaml_taxonomy.py → src\vidscope\ports\taxonomy_catalog.py
- `Concrete :class:`TaxonomyCatalog` reading a YAML file.      The file must be a` --uses--> `TaxonomyCatalog`  [INFERRED]
  src\vidscope\adapters\config\yaml_taxonomy.py → src\vidscope\ports\taxonomy_catalog.py
- `Filesystem implementation of :class:`MediaStorage`.      Parameters     --------` --uses--> `StorageError`  [INFERRED]
  src\vidscope\adapters\fs\local_media_storage.py → src\vidscope\domain\errors.py
- `AnthropicAnalyzer — concrete LLM analyzer using Anthropic's native API.  Anthrop` --uses--> `LlmCallContext`  [INFERRED]
  src\vidscope\adapters\llm\anthropic.py → src\vidscope\adapters\llm\_base.py
- `LLM analyzer backed by Anthropic's native messages API.` --uses--> `LlmCallContext`  [INFERRED]
  src\vidscope\adapters\llm\anthropic.py → src\vidscope\adapters\llm\_base.py

## Communities

### Community 0 - "Community 0"
Cohesion: 0.01
Nodes (377): Clock, Clock port.  Every place in the codebase that needs the current time goes throug, Abstracts "what time is it now" so tests can inject a fixed clock.      Implemen, Return the current time as a timezone-aware ``datetime`` in UTC., FallbackDownloader, Composite Downloader adapters.  :class:`FallbackDownloader` wraps a primary and, Tries *primary*; falls back to *fallback* on specific error messages.      Param, Config (+369 more)

### Community 1 - "Community 1"
Cohesion: 0.01
Nodes (319): ListTrendingUseCase — rank videos by views_velocity_24h on a time window.  Sca, One row in the vidscope trending output., TrendingEntry, _make_entries(), _patch_container(), CLI tests for `vidscope trending` command (M009/S04).  Pattern: CliRunner + monk, --limit 0 must exit with non-zero code (T-INPUT-01)., --since 1week must exit with non-zero code (strict N(h|d) parser). (+311 more)

### Community 2 - "Community 2"
Cohesion: 0.01
Nodes (205): FrameText, Raised by the :class:`MediaStorage` port when a filesystem/object-store     oper, StorageError, _normalize_key(), Filesystem-backed :class:`MediaStorage`.  Keys are slash-separated strings (e.g., Remove the file at ``key``. Idempotent: no-op if missing., Return a readable binary file handle for ``key``., Translate a slash-separated key to an absolute path under root.          _normal (+197 more)

### Community 3 - "Community 3"
Cohesion: 0.01
Nodes (163): Filesystem adapter package.  Provides :class:`LocalMediaStorage`, the default :c, LocalMediaStorage, Filesystem implementation of :class:`MediaStorage`.      Parameters     --------, Tests for :class:`LocalMediaStorage`., storage(), TestConstructor, TestDelete, TestOpen (+155 more)

### Community 4 - "Community 4"
Cohesion: 0.03
Nodes (160): _seeded_db(), Pipeline neutrality regression guard (M011/S01/R056).  Re-ingesting a video vi, TestPipelineNeutrality, Analysis, Collection, Creator, Frame, Hashtag (+152 more)

### Community 5 - "Community 5"
Cohesion: 0.02
Nodes (123): doctor_command(), `vidscope doctor` — run startup checks and print a report., Run every startup check and print a rich table.      Exit codes     ----------, ConfigError, Raised when configuration is invalid or the environment is unusable.      Never, build_analyzer(), _build_anthropic(), _build_groq() (+115 more)

### Community 6 - "Community 6"
Cohesion: 0.02
Nodes (132): CLI smoke tests using Typer's CliRunner.  Every test runs against a fresh tmp, The pipeline has SEVEN stages (ingest, transcribe, frames,         visual_intel, A non-supported platform URL should be rejected before any         network call, End-to-end CLI refresh: add an account, then refresh.          We patch list_c, Stub every external dependency the pipeline calls during a CLI     `vidscope ad, _sandbox(), stub_pipeline(), TestAdd (+124 more)

### Community 7 - "Community 7"
Cohesion: 0.02
Nodes (156): ClearCookiesResult, ClearCookiesUseCase, CookiesProbeResult, CookiesProbeUseCase, CookiesStatus, _default_cookies_path(), GetCookiesStatusUseCase, Cookies management use cases.  Three small use cases that operate on the cookies (+148 more)

### Community 8 - "Community 8"
Cohesion: 0.01
Nodes (130): _analysis_to_row(), AnalysisRepositorySQLite, _ensure_utc(), SQLite implementation of :class:`AnalysisRepository`., Repository for :class:`Analysis` backed by SQLite., Return video ids whose most-recent analysis matches the given filters., _row_to_analysis(), CollectionRepositorySQLite (+122 more)

### Community 9 - "Community 9"
Cohesion: 0.02
Nodes (103): FallbackDownloader, _is_instagram_url(), PlatformRoutingDownloader, Composite Downloader adapters.  :class:`FallbackDownloader` wraps a primary and, Try yt-dlp once after instaloader was blocked, keep both reasons., Tries *primary*; falls back to *fallback* on specific error messages.      Param, Routes Instagram URLs to InstaLoaderDownloader first, yt-dlp second.      Instag, AddToCollectionUseCase (+95 more)

### Community 10 - "Community 10"
Cohesion: 0.02
Nodes (158): clock(), FrozenClock, Fixtures for application-layer tests.  Each test gets a fresh SQLite engine boun, IngestResult, IngestVideoUseCase, Ingest a video from a URL.  The primary user-facing operation. In S02 this is a, Outcome of an ingest invocation.      ``status`` is the terminal :class:`RunStat, Ingest a single video URL through the pipeline runner.      Parameters     ----- (+150 more)

### Community 11 - "Community 11"
Cohesion: 0.02
Nodes (110): Return the full record of one video — powers ``vidscope show <id>``., Everything known about a single video., Return the full domain record for a video id., Fetch the full domain record for ``video_id`` in one transaction., ShowVideoResult, ShowVideoUseCase, _make_fake_uow(), _make_stats() (+102 more)

### Community 12 - "Community 12"
Cohesion: 0.04
Nodes (151): AddToCollectionUseCase, CollectionSummary, CreateCollectionUseCase, ListCollectionsUseCase, Collection use cases (M011/S02/R057).  4 use cases operating on the collection, Row used by `vidscope collection list`.      ``video_count`` is the exact coun, Create a new named collection. Raises on duplicate name., Add a video to a collection (by collection name). (+143 more)

### Community 13 - "Community 13"
Cohesion: 0.02
Nodes (86): ExportLibraryUseCase, ExportRecord, ExportLibraryUseCase + ExportRecord DTO (M011/S04/R059).  ExportRecord is an a, Same AND intersection logic as SearchVideosUseCase (S03)., One exported video + all associated data. V1 frozen schema (D6).      Field ty, Assemble ExportRecord list and delegate to the Exporter.      Selection:, Export records and return the number written., SearchVideosUseCase — M010+M011 facetted search across the library.  M010 face (+78 more)

### Community 14 - "Community 14"
Cohesion: 0.02
Nodes (90): _build_summary(), _compute_score(), HeuristicAnalyzer, _is_meaningful_word(), HeuristicAnalyzer — pure-Python zero-cost default analyzer.  Implements the :cla, Split ``text`` into lowercase word tokens., Return True for tokens worth counting as keyword candidates.      Excludes stopw, Return the ``n`` most frequent tokens, ties broken by first     appearance order (+82 more)

### Community 15 - "Community 15"
Cohesion: 0.03
Nodes (52): OcrEngine, OcrLine, OCR + face-count ports (M008/R047, R049).  Both Protocols are pure — implement, One line of OCR-extracted text.      ``text`` is the raw string as reported by, OCR engine port. Default implementation:     :class:`~vidscope.adapters.vision., Return OCR lines above ``min_confidence`` found in         the image at ``image, Unit tests for the OCR + face-count ports and FrameTextRepository., _StubFaceCounter (+44 more)

### Community 16 - "Community 16"
Cohesion: 0.02
Nodes (82): engine(), _jaccard(), SuggestRelatedUseCase — keyword-overlap-based related-video suggestion.  Given a, Return (Jaccard score, sorted matched keywords) for two sets.      Jaccard = |a, One related-video entry returned by SuggestRelatedUseCase., Result of a suggest_related call.      ``source_video_id`` is the requested vide, Return the top N videos related to a source video by keyword overlap., Return up to ``limit`` related videos, ranked by Jaccard overlap.          Param (+74 more)

### Community 17 - "Community 17"
Cohesion: 0.03
Nodes (53): Send the transcript to Anthropic and return a domain Analysis., _backoff_seconds(), build_messages(), call_with_retry(), LlmCallContext, make_analysis(), _parse_bool_flag(), _parse_content_type() (+45 more)

### Community 18 - "Community 18"
Cohesion: 0.03
Nodes (98): build_analyzer(), _build_anthropic(), _build_groq(), _build_heuristic_v2(), _build_nvidia(), _build_openai(), _build_openrouter(), Analyzer registry — picks an Analyzer implementation by name.  Implements R010 (+90 more)

### Community 19 - "Community 19"
Cohesion: 0.03
Nodes (38): _make_ydl_mock(), CLI tests for the `vidscope cookies` sub-application., Return a mock YoutubeDL context manager that optionally writes a cookies file., _sandbox(), TestCookiesClear, TestCookiesHelp, TestCookiesProbe, TestCookiesSet (+30 more)

### Community 20 - "Community 20"
Cohesion: 0.06
Nodes (53): Full-text search over transcripts and analyses — ``vidscope search``., Result of :meth:`SearchLibraryUseCase.execute`.      ``query`` is echoed back so, Run a FTS5 query with optional facet filters through the :class:`SearchIndex` po, Search with optional facets.          Facets are combined with AND (intersection, SearchLibraryResult, SearchLibraryUseCase, FakeFrameTextRepo, FakeHashtagRepo (+45 more)

### Community 21 - "Community 21"
Cohesion: 0.04
Nodes (67): creator_videos(), list_creators(), _parse_platform(), `vidscope creator` sub-commands — show, list, videos., List creators in the library., List videos ingested from a specific creator., Show the full profile for a creator identified by handle., show_creator() (+59 more)

### Community 22 - "Community 22"
Cohesion: 0.06
Nodes (43): FakeLinkExtractor, FakeLinkRepo, FakeTranscript, FakeTranscriptRepo, FakeUoW, FakeVideo, FakeVideoRepo, _make_link() (+35 more)

### Community 23 - "Community 23"
Cohesion: 0.04
Nodes (83): Analysis Entity, Collection Entity, Creator Entity, Frame Entity, FrameText Entity, Hashtag Entity, Link Entity, Mention Entity (+75 more)

### Community 24 - "Community 24"
Cohesion: 0.05
Nodes (61): ListTrendingUseCase, Rank videos by views_velocity_24h on the given time window.      Scalability (, Return up to ``limit`` trending videos ranked by views_velocity_24h., _FrozenClock, _hist(), _make_uow_factory(), _make_video(), Unit tests for ListTrendingUseCase — ranking correctness + D-04 scalability. (+53 more)

### Community 25 - "Community 25"
Cohesion: 0.04
Nodes (63): Analysis domain entity, AnalyzeStage, Analyzer port, Frame domain entity, FrameExtractor port, FramesStage, IndexStage, Downloader port (+55 more)

### Community 26 - "Community 26"
Cohesion: 0.04
Nodes (71): AnalysisRepositorySQLite, Gap: frames.video_id FK would need carousel_item_id extension for per-slide frames, Gap: videos table lacks media_type/is_carousel/parent_id for carousel support, CollectionRepositorySQLite, CreatorRepositorySQLite, FrameRepositorySQLite, FrameTextRepositorySQLite, HashtagRepositorySQLite (+63 more)

### Community 27 - "Community 27"
Cohesion: 0.05
Nodes (26): Config adapter tests., Unit tests for YamlTaxonomy — loader + validation + match()., Sanity checks on the committed config/taxonomy.yaml., TestRealTaxonomyFile, TestYamlTaxonomyLoader, TestYamlTaxonomyMatch, TestYamlTaxonomyProtocolConformance, _write() (+18 more)

### Community 28 - "Community 28"
Cohesion: 0.07
Nodes (30): _download_images(), _extract_shortcode(), _fetch(), InstaLoaderDownloader, _is_blocked(), _load_netscape_cookies(), _normalize_post_typename(), InstaLoaderDownloader — fallback downloader for Instagram image content.  yt-dlp (+22 more)

### Community 29 - "Community 29"
Cohesion: 0.03
Nodes (26): IngestOutcome, Result of a successful ingest operation.      ``media_path`` is a real on-disk, Unit tests for the IngestOutcome M007 extension.  IngestOutcome gains 5 option, M006 callers can still construct IngestOutcome with only the 4         required, Each new M007 field must have its documented default value., All 5 new fields round-trip correctly when supplied., IngestOutcome must stay frozen — direct mutation must raise., R061 — IngestOutcome carries initial engagement counters. (+18 more)

### Community 30 - "Community 30"
Cohesion: 0.05
Nodes (56): CookieAuthError domain error, IngestError domain error, Platform enum, YtdlpDownloader, _bool_or_none(), _build_creator_info(), _detect_media_type_and_paths(), _download_images() (+48 more)

### Community 31 - "Community 31"
Cohesion: 0.04
Nodes (24): extractor(), Unit tests for :class:`RegexLinkExtractor`.  The non-negotiable corpus-driven, Email addresses must not be captured as bare-domain URLs., Gate qualite non-negotiable (M007 ROADMAP).      Itere le corpus complet ; fai, TestLinkCorpus, TestRegexLinkExtractorBasics, Unit tests for :func:`vidscope.adapters.text.url_normalizer.normalize_url`.  C, Core normalization rules (Tests 1-10 from the plan). (+16 more)

### Community 32 - "Community 32"
Cohesion: 0.07
Nodes (30): ListLinksResult, ListLinksUseCase, List extracted links for a video — powers ``vidscope links <id>``., Outcome of :meth:`ListLinksUseCase.execute`.      ``found`` is ``False`` when, Return every :class:`Link` for a video, optionally filtered by source., Fetch links for ``video_id``, optionally filtered by source         (``"descrip, FakeLinkRepo, FakeUoW (+22 more)

### Community 33 - "Community 33"
Cohesion: 0.1
Nodes (44): clear(), ClearCookiesResult, ClearCookiesUseCase, CookiesProbeResult, CookiesProbeUseCase, CookiesStatus, _default_cookies_path(), from_browser() (+36 more)

### Community 34 - "Community 34"
Cohesion: 0.07
Nodes (21): yt-dlp adapter package.  Implements the :class:`~vidscope.ports.pipeline.Downl, _make_probe(), Unit tests for YtdlpStatsProbe.  All tests mock yt_dlp.YoutubeDL so no network, D-01: captured_at is truncated to second precision., D-03: None counters in yt-dlp info stay None (no coercion to 0)., T-DATA-01: non-int values from platform become None., T-PROBE-01: any yt-dlp exception returns None, never raises., yt-dlp can return None for unavailable videos. (+13 more)

### Community 35 - "Community 35"
Cohesion: 0.11
Nodes (16): faster-whisper adapter package.  Implements the :class:`~vidscope.ports.pipeline, fake_model_class(), FakeInfo, FakeSegment, FakeWhisperModel, _make_fake_with_segments(), Unit tests for FasterWhisperTranscriber.  faster-whisper's WhisperModel is repla, Stand-in for faster_whisper.WhisperModel.      Records constructor arguments and (+8 more)

### Community 36 - "Community 36"
Cohesion: 0.12
Nodes (16): _analysis_to_row(), AnalysisRepositorySQLite, _ensure_utc(), SQLite implementation of :class:`AnalysisRepository`., Repository for :class:`Analysis` backed by SQLite., Return video ids whose most-recent analysis matches the given filters., _insert_video(), Unit tests for AnalysisRepositorySQLite — M010 extended fields. (+8 more)

### Community 37 - "Community 37"
Cohesion: 0.11
Nodes (12): capture_platform_cookies(), Playwright-based cookie capture for gated platforms (M012/auth extra).  Opens a, Open a browser, wait for the user to log in, capture and save cookies.      Para, _write_netscape(), _inject_playwright(), _make_playwright_mock(), Tests for playwright_login adapter (auth extra).  capture_platform_cookies is te, Build a sync_playwright mock that returns *cookies* on first poll. (+4 more)

### Community 38 - "Community 38"
Cohesion: 0.13
Nodes (13): SetVideoTrackingUseCase — M011/S01/R056.  Writes a user workflow overlay for a, Outcome of :class:`SetVideoTrackingUseCase.execute`., Upsert the workflow overlay for a single video., Set or update the tracking row for ``video_id``.          Parameters, SetVideoTrackingResult, SetVideoTrackingUseCase, _FakeTrackingRepo, _FakeUoW (+5 more)

### Community 39 - "Community 39"
Cohesion: 0.1
Nodes (11): HaarcascadeFaceCounter, OpenCV Haarcascade-based FaceCounter adapter (M008/R049).  Wraps ``cv2.Cascade, FaceCounter implementation backed by OpenCV haarcascade., Return (cv2 module, cascade instance) or ``None``., Return the number of frontal faces in the image, or         ``0`` when any step, Unit tests for HaarcascadeFaceCounter., Minimal cv2 mock exposing imread + cvtColor + COLOR_BGR2GRAY., _StubCascade (+3 more)

### Community 40 - "Community 40"
Cohesion: 0.11
Nodes (13): detect_platform(), URL → :class:`Platform` detection.  Pure-Python helper that inspects a URL and r, Return the :class:`Platform` matching ``url``.      Parameters     ----------, Unit tests for :func:`vidscope.domain.detect_platform`.  Pure-Python assertions., A host that ends in 'youtube.com' but is actually a different         domain (e., test_resolves_to_instagram(), test_resolves_to_tiktok(), test_resolves_to_youtube() (+5 more)

### Community 41 - "Community 41"
Cohesion: 0.12
Nodes (13): FfmpegFrameExtractor, FfmpegFrameExtractor — ffmpeg implementation of FrameExtractor.  Wraps the ``ffm, FrameExtractor port implementation backed by the ffmpeg CLI.      Parameters, Extract up to ``max_frames`` frames from ``media_path`` and         return Frame, ffmpeg adapter package.  Implements the :class:`~vidscope.ports.pipeline.FrameEx, _FakeCompleted, _install_fake_ffmpeg(), Unit tests for FfmpegFrameExtractor.  shutil.which and subprocess.run are monkey (+5 more)

### Community 42 - "Community 42"
Cohesion: 0.1
Nodes (27): _fake_stats(), _fake_video(), _make_container(), CLI tests for vidscope refresh-stats via Typer CliRunner., Unknown video id -> exit code != 0 with 'not found' message., --all with empty library exits 0 and prints zero counts., --all with one video exits 0 and reports refreshed=1., T-INPUT-01: Typer's min=1 refuses --limit 0. (+19 more)

### Community 43 - "Community 43"
Cohesion: 0.1
Nodes (18): _actionability_score(), _build_reasoning(), _detect_content_type(), _estimate_duration(), HeuristicAnalyzerV2, _information_density(), _novelty_score(), _production_quality() (+10 more)

### Community 44 - "Community 44"
Cohesion: 0.08
Nodes (27): Frame domain entity, FrameExtractionError domain error, Transcript domain entity, TranscriptionError domain error, FfmpegFrameExtractor, FfmpegFrameExtractor.extract_frames(), Default FPS=0.2 (1 frame per 5s), Output template frame_%04d.jpg (+19 more)

### Community 45 - "Community 45"
Cohesion: 0.14
Nodes (17): ExplainAnalysisResult, ExplainAnalysisUseCase, ExplainAnalysisUseCase -- returns video + latest analysis for `vidscope explain`, Result of :meth:`ExplainAnalysisUseCase.execute`.      ``found`` is ``False``, Return the latest analysis for ``video_id`` -- powers `vidscope explain`., _make_analysis(), _make_uow_factory(), _make_video() (+9 more)

### Community 46 - "Community 46"
Cohesion: 0.11
Nodes (14): _entity_to_row(), SQLite implementation of :class:`VideoStatsRepository`.  Append-only: rows are, Return ``True`` if at least one snapshot exists for ``video_id``., Return ids of videos that have at least ``min_snapshots`` rows.          Used, Return video_ids sorted by SQL-approximated view-delta descending.          Sc, Return all raw rows for ``video_id`` ordered by captured_at asc., Translate a :class:`VideoStats` entity to a DB row dict., Translate a raw DB row dict to a :class:`VideoStats` entity.      ``None`` cou (+6 more)

### Community 47 - "Community 47"
Cohesion: 0.11
Nodes (15): LinkExtractor, LinkExtractor port.  Extracts URLs from arbitrary text (video description, tra, One URL extracted from text.      ``url`` is the raw string as captured (case, Pure URL extractor — no I/O.      The default implementation in :mod:`vidscope, Extract URLs from ``text``. Returns empty list when none.          ``source``, RawLink, MetadataExtractStage, MetadataExtractStage — fifth stage of the pipeline (M007/S03).  Extracts URLs (+7 more)

### Community 48 - "Community 48"
Cohesion: 0.09
Nodes (16): CreatorRepository, Persistence for :class:`Creator` rows (M006)., Insert or update the row matching ``(platform, platform_user_id)``., Return the creator by primary key, or None., Return the creator matching ``(platform, platform_user_id)``, or None., Persistence for :class:`Creator` rows (M006)., Insert or update the row matching ``(platform, platform_user_id)``., Return the creator by primary key, or None. (+8 more)

### Community 49 - "Community 49"
Cohesion: 0.15
Nodes (7): _make_m010_container(), Tests for `vidscope search` command — M010 facets.  Pattern: CliRunner + monke, vidscope search cooking → exit 0., Quand hits est vide → message 'No matches'., M010: --content-type, --min-actionability, --sponsored flags., TestSearchCommandBaseline, TestSearchM010Facets

### Community 50 - "Community 50"
Cohesion: 0.14
Nodes (12): _deduplicate(), _pack_into_budget(), YamlVocabularySource — construit l'initial_prompt Whisper depuis vocabulary.yaml, Lit et parse vocabulary.yaml. Retourne None si absent ou invalide., Requêtes légères en lecture seule sur la bibliothèque DB., Déduplique en préservant l'ordre (clé = lowercase)., Assemble les termes séparés par ', ' jusqu'à ``max_chars``., Construit un initial_prompt Whisper depuis YAML + DB.      Parameters     ------ (+4 more)

### Community 51 - "Community 51"
Cohesion: 0.19
Nodes (15): `vidscope show <id>` — show the full record for a video id., Render on-screen text section (M008)., Render on-screen text section (M008)., D-05: display latest stats snapshot + computed velocity., D-05: display latest stats snapshot + computed velocity., Show the full domain record for one video id., _render_frame_texts(), _render_stats() (+7 more)

### Community 52 - "Community 52"
Cohesion: 0.15
Nodes (11): PipelineRunner, Generic pipeline runner.  Takes a list of :class:`Stage` implementations and run, Execute every stage in order against ``ctx``.          Returns a :class:`RunResu, Execute a single stage inside its own transactional UoW., Translate a stage's string name to a :class:`StageName` enum.      Stages declar, Outcome of one stage execution as seen by the runner., Aggregate result of running a pipeline over a context.      ``success`` is ``Tru, Runs a sequence of stages against a shared pipeline context.      Construction t (+3 more)

### Community 53 - "Community 53"
Cohesion: 0.12
Nodes (14): _build_media_key(), _correct(), IngestStage, IngestStage — first stage of the pipeline.  Orchestrates three ports to turn a, Download the video, store the media file, and upsert the         videos row. Mu, Download the video, store the media file, and upsert the         videos row. Mu, Return the stable :class:`MediaStorage` key for a downloaded file.      Layout, Return the stable :class:`MediaStorage` key for a downloaded file.      Layout (+6 more)

### Community 54 - "Community 54"
Cohesion: 0.15
Nodes (14): _build_summary(), _compute_score(), HeuristicAnalyzer, _is_meaningful_word(), HeuristicAnalyzer — pure-Python zero-cost default analyzer.  Implements the :cla, Split ``text`` into lowercase word tokens., Return True for tokens worth counting as keyword candidates.      Excludes stopw, Return the ``n`` most frequent tokens, ties broken by first     appearance order (+6 more)

### Community 55 - "Community 55"
Cohesion: 0.15
Nodes (13): `vidscope suggest <id>` — propose related videos by keyword overlap., Suggest related videos from the library using keyword overlap.      Ranks candid, _jaccard(), SuggestRelatedUseCase — keyword-overlap-based related-video suggestion.  Given a, Return (Jaccard score, sorted matched keywords) for two sets.      Jaccard = |a, One related-video entry returned by SuggestRelatedUseCase., Result of a suggest_related call.      ``source_video_id`` is the requested vide, Return the top N videos related to a source video by keyword overlap. (+5 more)

### Community 56 - "Community 56"
Cohesion: 0.17
Nodes (13): add_command(), `vidscope add <url>` — ingest a video from a public URL., Run the full ingest pipeline for a single URL.      In S02 this downloads the me, Pretty-print an :class:`IngestResult` as a rich :class:`Panel`.      Shared betw, _render_result_panel(), IngestResult, IngestVideoUseCase, Ingest a video from a URL.  The primary user-facing operation. In S02 this is a (+5 more)

### Community 57 - "Community 57"
Cohesion: 0.12
Nodes (9): Tests for stopword set coverage (R063).  R063 requires FRENCH_STOPWORDS and EN, R063 — FRENCH_STOPWORDS must have at least 100 entries., R063 — ENGLISH_STOPWORDS must have at least 100 entries., R063 — canonical contracted forms must be part of FRENCH_STOPWORDS., R063 — common conjugated verb forms must be part of FRENCH_STOPWORDS., The two new private frozensets must exist as module attributes., TestFrenchConjugatedVerbs, TestFrenchContractions (+1 more)

### Community 58 - "Community 58"
Cohesion: 0.17
Nodes (12): ExplainAnalysisResult, ExplainAnalysisUseCase, ExplainAnalysisUseCase -- returns video + latest analysis for `vidscope explain`, Result of :meth:`ExplainAnalysisUseCase.execute`.      ``found`` is ``False``, Return the latest analysis for ``video_id`` -- powers `vidscope explain`., explain_command(), _fmt_bool(), _fmt_enum() (+4 more)

### Community 59 - "Community 59"
Cohesion: 0.18
Nodes (10): _parse_status(), `vidscope review <video_id> --status X [--star/--unstar] [--note TEXT] [--clear-, Set workflow overlay (status, starred, notes) on a video., review_command(), SetVideoTrackingUseCase — M011/S01/R056.  Writes a user workflow overlay for a, Outcome of :class:`SetVideoTrackingUseCase.execute`., Upsert the workflow overlay for a single video., Set or update the tracking row for ``video_id``.          Parameters (+2 more)

### Community 60 - "Community 60"
Cohesion: 0.23
Nodes (7): _make_analysis(), _make_container(), _make_video(), CLI tests for vidscope explain <id>., KNOWLEDGE.md: no unicode glyphs in CLI source (Windows cp1252)., TestExplainAppHelp, TestExplainCommand

### Community 61 - "Community 61"
Cohesion: 0.23
Nodes (5): _make_m011_container(), Tests for `vidscope search` command — M011/S03 new facets (R058).  Uses CliRun, All 6 TrackingStatus values should parse without error., Container with all M011 repos (video_tracking, tags, collections)., TestSearchCmdM011

### Community 62 - "Community 62"
Cohesion: 0.19
Nodes (8): _apply_corrections(), FasterWhisperTranscriber, _map_language(), FasterWhisperTranscriber — faster-whisper implementation of Transcriber.  Wraps, Transcribe ``media_path`` and return a domain Transcript.          The model is, Load the WhisperModel on first call, return the cached         instance on subse, Map a faster-whisper language code to our :class:`Language` enum.      Anything, Transcriber port implementation backed by faster-whisper.      Parameters     --

### Community 63 - "Community 63"
Cohesion: 0.17
Nodes (10): VideoStats domain entity, YtdlpStatsProbe, _int_or_none(), probe-never-raises contract (T-PROBE-01), YtdlpStatsProbe.probe_stats(), YtdlpStatsProbe — yt-dlp implementation of the StatsProbe port.  Wraps ``yt_dl, Return ``value`` cast to ``int``, or ``None`` if not safely castable.      Acc, StatsProbe port implementation backed by yt-dlp.      Parameters     -------- (+2 more)

### Community 64 - "Community 64"
Cohesion: 0.18
Nodes (9): GetStatusResult, GetStatusUseCase, Return the last N pipeline runs — powers ``vidscope status``.  The status comman, List of the most recent pipeline runs.      ``runs`` is ordered newest-first. An, Return the most recent pipeline runs and quick aggregate counts., Return the ``limit`` most recent pipeline runs newest-first.          ``limit``, `vidscope status` — show the last N pipeline runs., Show the last N pipeline runs and quick aggregate counts. (+1 more)

### Community 65 - "Community 65"
Cohesion: 0.18
Nodes (9): links_command(), `vidscope links <id>` — list extracted URLs for a video., List every URL extracted from a video's description + transcript., ListLinksResult, ListLinksUseCase, List extracted links for a video — powers ``vidscope links <id>``., Outcome of :meth:`ListLinksUseCase.execute`.      ``found`` is ``False`` when, Return every :class:`Link` for a video, optionally filtered by source. (+1 more)

### Community 66 - "Community 66"
Cohesion: 0.18
Nodes (9): list_command(), `vidscope list` — list recently ingested videos., List the most recently ingested videos., ListVideosResult, ListVideosUseCase, List recently ingested videos — powers ``vidscope list``., Result of :meth:`ListVideosUseCase.execute`.      ``videos`` is ordered newest-f, Return the most recently ingested videos and the total count. (+1 more)

### Community 67 - "Community 67"
Cohesion: 0.17
Nodes (8): AnalyzeStage, AnalyzeStage — fourth stage of the pipeline.  Reads the transcript produced by t, Fourth stage of the pipeline — produce a structured analysis., Fourth stage of the pipeline — produce a structured analysis., Return True if any analysis already exists for the video., Return True if analysis can be skipped.          IMAGE and CAROUSEL have no tran, Read the transcript, analyze it, persist the result.          Mutates ``ctx.anal, Read the transcript, analyze it, persist the result.          Mutates ``ctx.anal

### Community 68 - "Community 68"
Cohesion: 0.17
Nodes (8): FramesStage, FramesStage — third stage of the pipeline.  Reads ``videos.media_key`` from the, Third stage of the pipeline — extract frames from media., Third stage of the pipeline — extract frames from media., Return True if frames already exist for the video., Return True if frames already exist for the video., Extract frames and persist them with stable storage keys.          Mutates ``ctx, Extract frames and persist them with stable storage keys.          Mutates ``ctx

### Community 69 - "Community 69"
Cohesion: 0.17
Nodes (8): TranscribeStage — second stage of the pipeline.  Reads ``videos.media_key`` from, Second stage of the pipeline — produce a transcript from media., Second stage of the pipeline — produce a transcript from media., Return True if a transcript already exists for the video.          Cheap DB quer, Return True if transcription is not needed or already done.          Images and, Transcribe the video's media file and persist the transcript.          Mutates `, Transcribe the video's media file and persist the transcript.          Mutates `, TranscribeStage

### Community 70 - "Community 70"
Cohesion: 0.25
Nodes (3): _insert_video(), CliRunner tests for `vidscope collection` (M011/S02/R057)., TestCollectionCmd

### Community 71 - "Community 71"
Cohesion: 0.27
Nodes (4): _make_container(), CliRunner tests for `vidscope review` (M011/S01/R056)., Return a fake container whose UoW exposes a fake video_tracking repo., TestReviewCmd

### Community 72 - "Community 72"
Cohesion: 0.2
Nodes (9): RawLink port type, RegexLinkExtractor, Pass 2: bare-domain regex (restricted TLD list), RegexLinkExtractor.extract() two-pass, Pass 1: scheme-explicit URL regex, normalize_url(), Pure-Python URL normalization — stdlib only.  Used by :class:`RegexLinkExtract, Return the canonical normalized form of ``url``.      See module docstring for (+1 more)

### Community 73 - "Community 73"
Cohesion: 0.31
Nodes (3): _insert_video(), CliRunner tests for `vidscope tag` (M011/S02/R057)., TestTagCmd

### Community 74 - "Community 74"
Cohesion: 0.25
Nodes (5): HaarcascadeFaceCounter, OpenCV Haarcascade-based FaceCounter adapter (M008/R049).  Wraps ``cv2.Cascade, FaceCounter implementation backed by OpenCV haarcascade., Return (cv2 module, cascade instance) or ``None``., Return the number of frontal faces in the image, or         ``0`` when any step

### Community 75 - "Community 75"
Cohesion: 0.25
Nodes (4): Architecture tests — import-linter layering contracts.  This test runs the ful, Run the ``lint-imports`` command and expect exit code 0.          Uses ``shuti, Parse the lint-imports output and assert every expected         contract name a, TestLayering

### Community 76 - "Community 76"
Cohesion: 0.29
Nodes (7): _list_tools_via_subprocess(), Subprocess integration test for the MCP server.  Spawns ``python -m vidscope.mcp, Spawn the MCP server as a subprocess, list tools, return names., Spawn the MCP server subprocess and verify 5 tools are exposed     via real JSON, Spawn the server + call vidscope_get_status on an empty DB +     verify the stru, test_mcp_server_can_call_get_status_over_stdio(), test_mcp_server_responds_to_list_tools_over_stdio()

### Community 77 - "Community 77"
Cohesion: 0.53
Nodes (5): generate_blank_jpg(), generate_text_jpg(), main(), Generate synthetic JPG fixtures for M008 vision adapter tests.  Run once from, _require_pil()

### Community 78 - "Community 78"
Cohesion: 0.4
Nodes (3): main(), Typer entry point for ``vidscope``.  Builds the root :class:`typer.Typer` app,, Root callback — accepts global options like ``--version``.

### Community 79 - "Community 79"
Cohesion: 0.4
Nodes (3): main(), Typer entry point for ``vidscope``.  Builds the root :class:`typer.Typer` app,, Root callback — accepts global options like ``--version``.

### Community 80 - "Community 80"
Cohesion: 0.5
Nodes (4): capture_platform_cookies(), Playwright-based cookie capture for gated platforms (M012/auth extra).  Opens a, Open a browser, wait for the user to log in, capture and save cookies.      Para, _write_netscape()

### Community 81 - "Community 81"
Cohesion: 0.5
Nodes (3): `vidscope mcp ...` subcommands.  Currently exposes only ``vidscope mcp serve`` w, Start the vidscope MCP server on stdio.      Exposes every vidscope use case as, serve()

### Community 82 - "Community 82"
Cohesion: 0.5
Nodes (3): doctor_command(), `vidscope doctor` — run startup checks and print a report., Run every startup check and print a rich table.      Exit codes     ----------

### Community 83 - "Community 83"
Cohesion: 0.5
Nodes (3): `vidscope mcp ...` subcommands.  Currently exposes only ``vidscope mcp serve`` w, Start the vidscope MCP server on stdio.      Exposes every vidscope use case as, serve()

### Community 84 - "Community 84"
Cohesion: 0.5
Nodes (3): build_engine(), SQLAlchemy Engine factory for SQLite.  This module is the single place in the co, Return a SQLAlchemy Engine bound to ``db_path``.      The engine attaches a ``co

### Community 85 - "Community 85"
Cohesion: 0.5
Nodes (4): StorageError domain error, LocalMediaStorage, LocalMediaStorage.store() atomic copy, Path traversal guard (_resolve_safe)

### Community 86 - "Community 86"
Cohesion: 1.0
Nodes (1): VidScope — local video intelligence for Instagram, TikTok, and YouTube.  A singl

### Community 87 - "Community 87"
Cohesion: 1.0
Nodes (1): Concrete adapter implementations.  Each sub-package under :mod:`vidscope.adapter

### Community 88 - "Community 88"
Cohesion: 1.0
Nodes (1): Stopword lists for the heuristic analyzer.  French + English stopword sets. St

### Community 89 - "Community 89"
Cohesion: 1.0
Nodes (1): LLM-backed analyzer adapters.  Each provider lives in its own file (one external

### Community 90 - "Community 90"
Cohesion: 1.0
Nodes (1): VidScope command-line interface.  Thin Typer-based dispatch layer. Every subcomm

### Community 91 - "Community 91"
Cohesion: 1.0
Nodes (1): CLI command implementations. One file per user-facing subcommand.

### Community 92 - "Community 92"
Cohesion: 1.0
Nodes (1): VidScope MCP interface layer.  Exposes the existing :mod:`vidscope.application`

### Community 93 - "Community 93"
Cohesion: 1.0
Nodes (1): Tests for one-shot maintenance scripts under scripts/.

### Community 94 - "Community 94"
Cohesion: 1.0
Nodes (1): Stopword lists for the heuristic analyzer.  Minimal French + English stopword se

### Community 95 - "Community 95"
Cohesion: 1.0
Nodes (2): LinkExtractor Protocol, RawLink TypedDict

### Community 98 - "Community 98"
Cohesion: 1.0
Nodes (1): Public read-only accessor for the configured model name.

### Community 126 - "Community 126"
Cohesion: 1.0
Nodes (1): Public read-only accessor for the configured model name.

### Community 127 - "Community 127"
Cohesion: 1.0
Nodes (1): TagName NewType

### Community 128 - "Community 128"
Cohesion: 1.0
Nodes (1): CollectionName NewType

### Community 129 - "Community 129"
Cohesion: 1.0
Nodes (1): IngestOutcome (fields: platform, platform_id, url, media_path, title, author, duration, upload_date, view_count, creator_info, description, hashtags, mentions, music_track, music_artist)

### Community 130 - "Community 130"
Cohesion: 1.0
Nodes (1): CookieAuthError translation

### Community 131 - "Community 131"
Cohesion: 1.0
Nodes (1): watch_refreshes Table

## Knowledge Gaps
- **1039 isolated node(s):** `VidScope — local video intelligence for Instagram, TikTok, and YouTube.  A singl`, `Composite Downloader adapters.  :class:`FallbackDownloader` wraps a primary and`, `Tries *primary*; falls back to *fallback* on specific error messages.      Param`, `Routes Instagram URLs to InstaLoaderDownloader first, yt-dlp second.      Instag`, `Try yt-dlp once after instaloader was blocked, keep both reasons.` (+1034 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **Thin community `Community 86`** (2 nodes): `__init__.py`, `VidScope — local video intelligence for Instagram, TikTok, and YouTube.  A singl`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 87`** (2 nodes): `Concrete adapter implementations.  Each sub-package under :mod:`vidscope.adapter`, `__init__.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 88`** (2 nodes): `Stopword lists for the heuristic analyzer.  French + English stopword sets. St`, `stopwords.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 89`** (2 nodes): `LLM-backed analyzer adapters.  Each provider lives in its own file (one external`, `__init__.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 90`** (2 nodes): `VidScope command-line interface.  Thin Typer-based dispatch layer. Every subcomm`, `__init__.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 91`** (2 nodes): `CLI command implementations. One file per user-facing subcommand.`, `__init__.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 92`** (2 nodes): `VidScope MCP interface layer.  Exposes the existing :mod:`vidscope.application``, `__init__.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 93`** (2 nodes): `Tests for one-shot maintenance scripts under scripts/.`, `__init__.py`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 94`** (2 nodes): `stopwords.py`, `Stopword lists for the heuristic analyzer.  Minimal French + English stopword se`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 95`** (2 nodes): `LinkExtractor Protocol`, `RawLink TypedDict`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 98`** (1 nodes): `Public read-only accessor for the configured model name.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 126`** (1 nodes): `Public read-only accessor for the configured model name.`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 127`** (1 nodes): `TagName NewType`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 128`** (1 nodes): `CollectionName NewType`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 129`** (1 nodes): `IngestOutcome (fields: platform, platform_id, url, media_path, title, author, duration, upload_date, view_count, creator_info, description, hashtags, mentions, music_track, music_artist)`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 130`** (1 nodes): `CookieAuthError translation`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.
- **Thin community `Community 131`** (1 nodes): `watch_refreshes Table`
  Too small to be a meaningful cluster - may be noise or needs more connections extracted.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `VidScope ports layer.  Protocol-only interfaces describing everything the appl` connect `Community 0` to `Community 1`, `Community 8`, `Community 12`, `Community 18`, `Community 21`, `Community 25`, `Community 30`, `Community 43`, `Community 47`, `Community 48`, `Community 50`, `Community 51`, `Community 52`, `Community 53`, `Community 54`, `Community 55`, `Community 56`, `Community 58`, `Community 62`, `Community 63`, `Community 64`, `Community 66`, `Community 67`, `Community 68`, `Community 69`, `Community 74`?**
  _High betweenness centrality (0.199) - this node is a cross-community bridge._
- **Why does `build_container()` connect `Community 1` to `Community 3`, `Community 4`, `Community 5`, `Community 6`, `Community 7`, `Community 9`, `Community 10`, `Community 13`, `Community 15`, `Community 16`, `Community 19`, `Community 22`, `Community 27`, `Community 28`, `Community 34`, `Community 35`, `Community 36`, `Community 39`, `Community 41`, `Community 70`, `Community 73`?**
  _High betweenness centrality (0.192) - this node is a cross-community bridge._
- **Why does `SqliteUnitOfWork` connect `Community 3` to `Community 1`, `Community 2`, `Community 36`, `Community 4`, `Community 7`, `Community 9`, `Community 10`, `Community 13`, `Community 16`?**
  _High betweenness centrality (0.098) - this node is a cross-community bridge._
- **Are the 327 inferred relationships involving `SqliteUnitOfWork` (e.g. with `AnalysisRepositorySQLite` and `CollectionRepositorySQLite`) actually correct?**
  _`SqliteUnitOfWork` has 327 INFERRED edges - model-reasoned connections that need verification._
- **Are the 160 inferred relationships involving `StorageError` (e.g. with `LocalMediaStorage` and `Filesystem-backed :class:`MediaStorage`.  Keys are slash-separated strings (e.g.`) actually correct?**
  _`StorageError` has 160 INFERRED edges - model-reasoned connections that need verification._
- **Are the 153 inferred relationships involving `YtdlpDownloader` (e.g. with `yt-dlp adapter package.  Implements the :class:`~vidscope.ports.pipeline.Downl` and `FakeYoutubeDL`) actually correct?**
  _`YtdlpDownloader` has 153 INFERRED edges - model-reasoned connections that need verification._
- **Are the 153 inferred relationships involving `VidScope ports layer.  Protocol-only interfaces describing everything the appl` (e.g. with `YamlTaxonomy` and `YamlVocabularySource`) actually correct?**
  _`VidScope ports layer.  Protocol-only interfaces describing everything the appl` has 153 INFERRED edges - model-reasoned connections that need verification._