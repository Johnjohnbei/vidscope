# Graph Report - vidscope  (2026-12-11)

## Corpus Check
- 581 files · ~379,714 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 6 file(s) not represented in the graph (top: (none) 4, .jsonl 1, .lock 1)

## Summary
- 7941 nodes · 18203 edges · 506 communities (365 shown, 141 thin omitted)
- Extraction: 85% EXTRACTED · 15% INFERRED · 0% AMBIGUOUS · INFERRED: 2665 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5d8fd7d9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- VideoId NewType
- pytest
- DomainError Base Exception
- Platform Enum
- Video Entity
- UnitOfWorkFactory
- SearchLibraryUseCase
- AnthropicAnalyzer
- YamlTaxonomy
- ShowVideoUseCase
- acquire_container
- heuristic_v2.py
- Container
- GroqAnalyzer
- SqliteUnitOfWork
- test_refresh_stats.py
- vidscope_get_video
- _make_downloader
- Path
- _FakeCollectionRepo
- AnalyzeStage
- CollectionRepositorySQLite
- vidscope/ports/__init__.py
- build_analyzer
- IngestStage
- Gap: frames.video_id FK would need carousel_item_id extension for per-slide frames
- CliRunner
- VideoStatsRepositorySQLite
- SearchVideosUseCase
- YtdlpDownloader
- FrameText Entity
- NvidiaBuildAnalyzer
- build_container
- OpenAIAnalyzer
- OpenRouterAnalyzer
- ConfigError Exception
- vidscope_suggest_related
- run_openai_compatible
- get_config
- ytdlp/downloader.py
- IngestError Exception
- _transcript
- reset_config_cache
- FasterWhisperTranscriber.transcribe
- SuggestRelatedUseCase
- vidscope/application/__init__.py
- init_db
- ListTrendingUseCase
- build_engine
- startup.py
- StorageError Exception
- TranscribeStage
- Transcript Entity
- views_velocity_24h
- make_analysis
- LinkRepositorySQLite
- test_runner.py
- HeuristicAnalyzerV2
- AnalysisRepositorySQLite
- _stage
- capture_platform_cookies
- SponsorDetector
- _int_or_none
- normalize_url
- ShowVideoResult
- TestRejections
- Active
- FramesStage
- ytdlp/test_downloader.py
- test_show_cmd.py
- MentionRepositorySQLite
- RegexLinkExtractor
- _make_uow_factory
- _FakeCollectionRepo
- IngestVideoUseCase
- ExportRecord
- AnalysisError Exception
- TagRepositorySQLite
- SentimentLexicon
- HashtagRepositorySQLite
- VideoTrackingRepositorySQLite
- test_app.py
- GetStatusUseCase
- stub_pipeline
- LocalMediaStorage
- InstaLoaderDownloader
- TestPortSignatures
- WatchRefresh Entity
- explain.py
- Registered tools
- M002: MCP server and related-video suggestions
- Phase M011: Veille workflow layer — Research
- _ensure_description_column
- Frame Entity
- MetadataExtractStage
- StatsStage
- CLAUDE.md — VidScope (repo Python)
- FasterWhisperTranscriber
- test_trending.py
- fail_user
- IndexStage
- infrastructure/config.py
- PlatformId NewType
- CliRunner
- validate_cookies_file
- ExportLibraryUseCase
- _make_client
- What Happened
- main
- FfmpegFrameExtractor
- IndexingError Exception
- test_watch.py
- CsvExporter
- Goal Achievement
- _parse_sentiment
- SetVideoTrackingUseCase
- .test_is_satisfied_after_full_execution
- test_frame_texts_tool.py
- set_cookies
- S02: Ingestion brick (yt-dlp) for Instagram, TikTok and YouTube
- _assert_successful_ingest
- JsonExporter
- What Was Built
- VideoStats Entity
- RefreshWatchlistUseCase
- _load_fixtures
- vidscope/domain/__init__.py
- _make_container
- IngestOutcome (fields: platform, platform_id, url, media_path, title, author, duration, upload_date, view_count, creator_info, description, hashtags, mentions, music_track, music_artist)
- CookieAuthError translation
- .probe
- Tag Entity
- VisualIntelligenceStage
- VidScope quickstart
- test_stopwords.py
- TagVideoUseCase
- _make_video_with_visual
- test_visual_intelligence.py
- app.py
- _build_config
- IngestOutcome Dataclass
- OcrLine
- container
- SearchFilters
- MarkdownExporter
- Phase M012/S03: Code Review Report
- VideoTracking Entity
- _detect_media_type_and_paths
- CookiesProbeUseCase
- _sample_creator
- _make_container
- TestSearchM010Facets
- What Happened
- MonkeyPatch
- _handle_from_url
- VidScope
- instaloader/test_downloader.py
- ._prime
- _make_m011_container
- test_values.py
- ProbeResult Dataclass
- T04: Live integration tests now extract real frames via ffmpeg (installed via winget mid-slice) and verify_s04.sh ships — YouTube + TikTok run ingest+transcribe+frames in ~10s, frames stored under MediaStorage at canonical keys.
- SetCookiesUseCase
- taxonomy.yaml
- What Happened
- What Was Built
- What Was Built
- Tests existants à étendre
- refresh_stats_command
- Mention Entity
- _seed_video
- test_transcriber.py
- fake_model_class
- _make_container
- _make_result
- Cookie-based authentication
- S03: Transcription brick (faster-whisper)
- T01: Shipped FfmpegFrameExtractor: subprocess wrapper with shutil.which preflight, configurable fps, max_frames cap, typed errors for all 6 failure modes — 9 stubbed unit tests, ffmpeg subprocess never invoked.
- S05: Heuristic analyzer with pluggable provider interface
- S06: End-to-end wiring, FTS5 index, search and status commands
- S03: Documentation, verify-m002.sh, and milestone closure
- S01: Watchlist schema + WatchAccountRepository + channel listing
- S02: WatchRefreshUseCase + vidscope watch CLI sub-application
- S03: Docs + verify-m003.sh + milestone closure
- S02: Remaining 4 LLM providers (NVIDIA Build, OpenRouter, OpenAI, Anthropic)
- What Happened
- S03: Docs rewrite + verify-m005.sh + R025 validation + milestone closure
- instaloader/downloader.py
- show_video.py
- search_command
- trending_command
- _seed_video
- test_collections_cmd.py
- TestVideoStats
- TestCreatorInfoShape
- M001: Pipeline ponctuel end-to-end
- Milestone Validation: M001
- S01: Project socle, data layer and CLI skeleton
- .update_status
- T02: Shipped FasterWhisperTranscriber: lazy model loading, language auto-detection, VAD filtering, typed error translation, faster_whisper imported in exactly one file — 11 stubbed unit tests, 275 total green, all gates clean.
- S04: Frame extraction brick (ffmpeg)
- S07: Cookie-based authentication for Instagram (and other gated content)
- S01: MCP server foundation with 5 read-only tools
- S01: LLM adapter foundation: shared base + first concrete provider (Groq)
- S03: Doctor integration, docs, verify-m004.sh, milestone closure
- S01: Cookies file validation + status + clear (read-only + simple writes)
- S02: Cookies probe + typed CookieAuthError + better error remediation
- _extract_mentions
- application/cookies.py
- ClearCookiesUseCase
- ListTagsUseCase
- classify_content_shape
- ._with_stub
- .test_collection_facet
- vocabulary.yaml
- VidScope Watchlist
- updates
- Milestone Validation: M005
- Architecture Patterns
- Tests ajoutés
- M012 — Content Intelligence (v1.12)
- Résultat par rapport à l'objectif
- TaxonomyCatalog
- _parse_score_100
- _ensure_visual_media_columns
- VidScope Export Schema v1
- transcriber.py
- M003: Account monitoring and scheduled refresh
- Milestone Validation: M003
- T03: Wired Groq into the analyzer registry, added httpx to pure layers' forbidden list, added llm-isolation contract. All 4 gates clean (ruff, mypy strict on 77 files, 490 pytest, 9 import-linter contracts).
- UAT — M004/S03: Closure (doctor + docs + verify + R024)
- M011 : Rapport de revue de code
- Détails
- HaarcascadeFaceCounter
- RapidOcrEngine
- _make_m010_container
- TestTrendingToolValidation
- TestIngestOutcomeDefaults
- Knowledge
- T01: Installed uv toolchain, pinned Python 3.13, declared runtime + dev deps with compatible-release specifiers, and committed uv.lock.
- T10: Built scripts/verify-s01.sh — a 13-step bash verification script that exercises install + quality gates + CLI smoke + DB schema + ingest round-trip + doctor + error paths in one command, sandboxed under a tmp data dir.
- T06: Shipped scripts/verify-s03.sh — 7-step fast mode + integration block with whisper model warning + sandboxed DB transcript verification.
- T02: Shipped FramesStage: orchestrates FrameExtractor + MediaStorage + FrameRepository, copies extracted frames to stable storage keys, cheap is_satisfied DB check — 9 stage tests, 25 stages tests total.
- T03: Wired FfmpegFrameExtractor + FramesStage into the container as the third stage; CLI fixture extended to stub ffmpeg subprocess; pipeline now runs ingest → transcribe → frames; 300 tests green.
- T01: Shipped HeuristicAnalyzer + StubAnalyzer + FR/EN stopword lists — pure-Python zero-network analyzer with composite scoring, 15 unit tests, 70ms.
- T02: Shipped analyzer registry + Config.analyzer_name + VIDSCOPE_ANALYZER env var. Pluggable seam (R010) proven by registering both HeuristicAnalyzer and StubAnalyzer.
- T03: Shipped AnalyzeStage: reads transcript, runs analyzer, persists analysis with cheap is_satisfied DB check — 6 stage tests, 31 stage tests total.
- T04: Wired analyzer + analyze stage into the container as the 4th stage; pipeline now runs ingest → transcribe → frames → analyze; live integration confirms 4-stage chain on YouTube + TikTok in ~10s; verify-s05.sh ships.
- T01: Shipped IndexStage: writes transcripts + analysis summaries to FTS5 via uow.search_index, idempotent re-indexing — 6 stage tests, search returns real hits.
- T04: Manual end-to-end CLI smoke validated: vidscope add → status → list → show → search all work on a real YouTube Short, FTS5 search returns 2 hits ('music' from transcript + analysis_summary). Quickstart doc shipped.
- T05: Shipped scripts/verify-m001.sh — milestone-level verification: 9 steps including quality gates, live integration on 5-stage pipeline, real CLI end-to-end demo. PASSED on dev machine: 9/9 green, real YouTube ingest → search produces 2 hits.
- T06: Wrote docs/cookies.md (169 lines) covering Quick Start, browser export instructions for Firefox/Chrome, configuration priority, verification, troubleshooting, and security note — gitignore already covers cookies.txt patterns.
- T07: Shipped scripts/verify-s07.sh — 11-step bash verification with --skip-integration fast mode, cookies-aware integration block, misconfigured-cookies fail-fast test, and a summary that adapts to whether cookies are configured.
- T01: Added mcp SDK 1.27.0 as a runtime dependency, declared compatible-release specifier, added mcp modules to mypy ignore_missing_imports. 337 tests still green.
- T02: Shipped vidscope.mcp.server with 5 FastMCP tools wrapping the existing M001 use cases. 14 unit tests using call_tool() against a sandboxed container — no stdio, no network. 351 tests total green.
- T04: Extended import-linter with the mcp layer and a new forbidden contract — 8 contracts now enforced (up from 7). Architecture test expected contracts list updated. 353 tests green.
- T05: Shipped tests/integration/test_mcp_server.py with 2 subprocess integration tests that spawn the MCP server via `python -m vidscope.mcp.server` and exchange real JSON-RPC over stdio. Both pass in 1.79s.
- T01: Wrote docs/mcp.md (287 lines) covering MCP overview, 6 tools with return shapes, Claude Desktop + Cline configs, example session, troubleshooting, security notes.
- T02: Shipped scripts/verify-m002.sh — 10-step milestone gate with --skip-integration fast mode. Runs quality gates + unit tests + MCP subprocess tests + real `vidscope suggest` CLI demo seeding 2 videos. 10/10 green on dev machine.
- T02: Shipped watched_accounts + watch_refreshes SQLite tables with compound UNIQUE constraint, WatchAccountRepositorySQLite + WatchRefreshRepositorySQLite, SqliteUnitOfWork exposes both. 18 new tests, 391 total green.
- T01: Shipped docs/watchlist.md, scripts/verify-m003.sh (9 steps, 9/9 green), updated PROJECT.md, marked R021 + R022 as validated. M003 ready for milestone closure.
- M004: Pluggable LLM analyzers
- What Happened
- M005: Cookies UX improvements
- UAT — M005/S03: Closure (docs + verify + R025 validated)
- Phase M011 — Validation Strategy
- VidScope
- test_frame_extractor.py
- _extract_shortcode
- _parse_verticals
- _extract_hashtags
- FfmpegFrameExtractor.extract_frames
- T03: Built the pure-Python domain layer: entities, value objects, typed error hierarchy, 60 unit tests running in 80ms with zero third-party imports.
- T04: Defined the ports layer: 14 runtime-checkable Protocols plus 4 DTO dataclasses spanning persistence, storage, pipeline stages, and time — no implementations, imports only vidscope.domain.
- T06: Built every SQLite adapter (schema, 5 repositories, UnitOfWork, FTS5 SearchIndex) plus LocalMediaStorage with path-traversal protection — 52 adapter tests, 155 total green.
- T07: Built the PipelineRunner with resume-from-failure + transactional run-row coupling and five application use cases — 14 new tests, 172 total green.
- T09: Landed the full quality-gate baseline: ruff clean, mypy strict clean on 47 files, import-linter with 7 hexagonal-architecture contracts enforced via a pytest architecture test, 185 total tests green.
- T01: Shipped YtdlpDownloader: single-file yt-dlp wrapper behind the Downloader port with typed error translation, extractor-to-platform mapping, multi-path media file resolution, 18 unit tests with stubbed yt-dlp — 200 total green.
- T03: Shipped IngestStage: orchestrates Downloader + MediaStorage + VideoRepository through ports only, with tempdir sandboxing, platform mismatch detection, and DB-level idempotence via upsert — 9 stage tests, 238 total green.
- T04: Wired the full pipeline through the Container and rewrote IngestVideoUseCase from S01 skeleton to real runner-backed implementation — 240 tests green, 4 gates clean, CLI unsupported-URL path exercised end-to-end without network.
- T07: Shipped scripts/verify-s02.sh — 12-step bash verification with --skip-integration fast mode, sandboxed tmp dir, live YouTube/TikTok/Instagram ingest, and a sandboxed-DB round-trip that writes a real row to prove the ingest stage is alive.
- T03: Shipped TranscribeStage: orchestrates Transcriber + MediaStorage + TranscriptRepository, is_satisfied checks DB cheaply for resume-from-failure, propagates typed errors — 9 stage tests, 284 total green.
- T05: Live integration tests now exercise ingest+transcribe end-to-end on real networks: YouTube ✅, TikTok ✅, Instagram xfail (cookies needed). Discovered and fixed two real bugs in the transcriber along the way.
- T03: Live integration tests now validate the full 5-stage pipeline with FTS5 hit assertion: TikTok + YouTube produce real searchable index in ~15s.
- T01: Added cookies_file field to Config with three-step resolution (VIDSCOPE_COOKIES_FILE env > data_dir/cookies.txt > None) — 6 new tests, 249 total green, all gates clean.
- T03: Wired Config.cookies_file through build_container() to YtdlpDownloader — misconfigured cookies now fail container startup with a typed IngestError, 3 new tests, 257 total green.
- T04: Added check_cookies() to startup checks with three semantic states (ok+configured / ok+optional / not-ok+missing) — vidscope doctor now reports cookies as a third row, 4 new tests, 260 total green.
- T05: Reordered integration tests Instagram→TikTok→YouTube per D027, made Instagram conditionally xfail-or-pass based on VIDSCOPE_COOKIES_FILE — operators now see priority platform status first and have a clear path from xfail to passing.
- T01: Added WatchedAccount + WatchRefresh domain entities, WatchAccountRepository + WatchRefreshRepository + ChannelEntry ports, Downloader.list_channel_videos method + UnitOfWork.watch_accounts + watch_refreshes attributes. 113 domain + port tests green.
- T03: Implemented YtdlpDownloader.list_channel_videos using yt-dlp's extract_flat=True. 7 new tests, 398 total green, 4 quality gates clean, YtdlpDownloader now conforms to the extended Downloader Protocol.
- T01: Shipped the shared LLM adapter helpers (_base.py): build_messages, parse_llm_json, call_with_retry, make_analysis. 34 unit tests via httpx.MockTransport, all green.
- T02: Shipped AnthropicAnalyzer using the native /v1/messages format (not the OpenAI-compat layer). All 5 LLM providers now register. 552 tests, 9 contracts, 81 source files mypy strict.
- T01: Wired analyzer status into vidscope doctor, wrote docs/analyzers.md, shipped verify-m004.sh (9 steps green), validated R024, updated PROJECT.md + KNOWLEDGE.md.
- T02: Shipped 3 cookies use cases (Set/GetStatus/Clear) + tightened the application-has-no-adapters contract to also forbid infrastructure imports. Surfaced an architectural hole and closed it.
- Key Design Decisions (Resolved)
- M012 HOTFIX — XDTGraphSidecar : carousels Instagram mal détectés
- Phase M012/S03: MCP output enrichi — Discussion Log
- GSD State
- TranscriptSegment Entity
- generate_fixtures.py
- TestInfoToOutcomeEngagement
- Troubleshooting
- S07 UAT — Cookie-based authentication for Instagram
- UAT — M004/S01: LLM adapter foundation + Groq
- UAT — M004/S02: 4 remaining LLM providers
- UAT — M005/S02: Cookies probe + CookieAuthError + remediation
- verify-m011.sh
- RunResult
- _StubCv2
- _insert_video
- TestVideoTrackingEntity
- TestIngestOutcomeBackwardCompat
- TestLayering
- S01 UAT — Project socle, data layer, CLI skeleton
- T01: Installed uv toolchain, pinned Python 3.13, declared runtime + dev deps with compatible-release specifiers, and committed uv.lock.
- T03: Build pure-Python domain layer (entities, value objects, typed errors)
- T04: Define ports layer (Protocols only, imports domain only)
- T06: SQLite adapters: schema + FTS5 + repositories + UnitOfWork + LocalMediaStorage
- T07: Pipeline + application contracts: PipelineRunner + IngestVideoUseCase + GetStatusUseCase
- T08: CLI as a package: Typer app + one file per command + doctor
- T09: Quality gates: pytest + ruff + mypy strict + import-linter architecture test
- T10: End-to-end socle verification script on the layered architecture
- S02 UAT — Ingestion brick (yt-dlp) for YouTube / TikTok / Instagram
- T01: YtdlpDownloader adapter: wrap yt_dlp.YoutubeDL behind the Downloader port
- T02: Platform URL detection helper
- T03: IngestStage implementation: orchestrate Downloader + MediaStorage + VideoRepository
- T04: Container wiring + real IngestVideoUseCase
- T05: CLI add command: display real ingest result
- T06: Integration tests: real yt-dlp against live public URLs (marked, skipped by default)
- T07: verify-s02.sh: end-to-end ingest verification script
- S03 UAT — Transcription brick
- T01: Config: VIDSCOPE_WHISPER_MODEL env var + Config.whisper_model field
- T02: FasterWhisperTranscriber adapter behind the Transcriber port
- T03: TranscribeStage implementing the Stage protocol
- T04: Container wiring: instantiate Transcriber + TranscribeStage
- T05: Integration tests: real transcription against downloaded media
- T06: verify-s03.sh end-to-end script
- S04 UAT — Frame extraction
- T01: FfmpegFrameExtractor adapter shelling out to ffmpeg
- T02: FramesStage implementing the Stage protocol
- T03: Container wiring + CLI test stub for ffmpeg
- T04: Live integration test extension + verify-s04.sh
- S05 UAT — Heuristic analyzer
- T01: HeuristicAnalyzer adapter (pure Python, zero deps)
- T02: StubAnalyzer + analyzer registry to prove the pluggable seam (R010)
- T03: AnalyzeStage implementing the Stage protocol
- T04: Container wiring + integration test extension + verify-s05.sh
- S06 UAT — End-to-end wiring + FTS5 search
- T01: IndexStage implementing the Stage protocol
- T02: Container wiring for the 5th stage + CLI test extension
- T03: End-to-end live integration test for the full 5-stage pipeline + search hit
- T04: CLI smoke verification: add → status → list → show → search end-to-end
- T05: verify-m001.sh — final milestone-level verification script
- T01: Config: VIDSCOPE_COOKIES_FILE env var + Config.cookies_file field
- T02: YtdlpDownloader: optional cookies_file parameter with init-time validation
- T03: Container wiring: pass config.cookies_file to YtdlpDownloader
- T04: CLI doctor: third check for cookies file presence
- T05: Integration test: Instagram with cookies (xfail when no cookies, pass when present)
- T06: Documentation: docs/cookies.md
- T07: verify-s07.sh: end-to-end S07 verification with optional Instagram live test
- S01 UAT — MCP server foundation
- T01: Install mcp SDK + validate import
- T02: MCP server package with 5 read-only tool handlers
- T03: CLI mcp serve subcommand + doctor mcp check
- T04: import-linter mcp layer contract
- T05: Subprocess integration test: spawn MCP server + JSON-RPC tools/list round-trip
- S02 UAT — Suggestion engine
- T01: SuggestRelatedUseCase with Jaccard keyword overlap
- T02: `vidscope suggest <id>` CLI command
- S03 UAT — M002 closure
- T01: docs/mcp.md user-facing guide
- T02: scripts/verify-m002.sh milestone gate
- S01 UAT — Watchlist persistence foundation
- T01: Domain entities + ports for watched accounts and refreshes
- T02: SQLite schema + repositories for watched_accounts + watch_refreshes
- T03: YtdlpDownloader.list_channel_videos implementation
- S02 UAT
- T01: 4 watchlist use cases (add, list, remove, refresh)
- T02: vidscope watch CLI sub-application
- T01: docs/watchlist.md and verify-m003.sh + milestone closure
- T01: Shared LLM base: prompt + JSON parser + retry helper
- T02: GroqAnalyzer concrete adapter
- T03: Wire Groq into analyzer_registry + container + import-linter contract
- T01: NvidiaBuildAnalyzer + OpenRouterAnalyzer + OpenAIAnalyzer (OpenAI-compatible providers)
- T02: AnthropicAnalyzer (native /v1/messages format)
- UAT — M005/S01: Cookies validation + status + clear
- T01: validate_cookies_file helper + tests
- T02: 3 use cases: Set/GetStatus/Clear cookies
- T03: vidscope cookies CLI sub-application + register in app.py
- RapidOcrEngine.extract_text
- .list_channel_videos
- TestSupportedPlatforms
- _StubEngine
- TestRapidOcrEngineLazy
- _FakeUoW
- _FakeUoW
- TestPortReExports
- TestTrackingStatusEnum
- sandboxed_container
- sandboxed_container
- Step 1 — Export cookies from your browser
- M001: M001: Pipeline ponctuel end-to-end
- S01 Replan
- M003: Account monitoring and scheduled refresh
- M005: Cookies UX improvements
- verify-m001.sh
- verify-m002.sh
- verify-m003.sh
- verify-m004.sh
- verify-m005.sh
- verify-s01.sh
- verify-s02.sh
- verify-s03.sh
- verify-s04.sh
- verify-s05.sh
- verify-s07.sh
- TestLexiconSize
- TestHaarcascadeLazy
- TestContentTypeEnum
- TestPortReExports
- sandboxed_container
- TestOcrLine
- TestCreatorInfoExposedInPortsPublicApi
- TestProbeResultDefaults
- S02 Assessment
- S03: Transcription brick (faster-whisper)
- S05: Heuristic analyzer with pluggable provider interface
- S06: End-to-end wiring, FTS5 index, search and status commands
- S07: Cookie-based authentication for Instagram (and other gated content)
- S01: MCP server foundation with 5 read-only tools
- S03: Documentation, verify-m002.sh, and milestone closure
- S01: Watchlist schema + WatchAccountRepository + channel listing
- S02: WatchRefreshUseCase + vidscope watch CLI sub-application
- S03: Docs, verify-m003.sh, milestone closure
- S03: Docs + verify-m003.sh + milestone closure — UAT
- S01 Assessment
- S01: LLM adapter foundation: shared base + first concrete provider (Groq)
- S02 Assessment
- S03: Doctor integration, docs, verify-m004.sh, milestone closure
- S01 Assessment
- S01: Cookies file validation + status + clear (read-only + simple writes)
- S02 Assessment
- S02: Cookies probe + typed CookieAuthError + better error remediation
- S03: Docs rewrite + verify-m005.sh + R025 validation + milestone closure
- uow_factory
- DECISIONS.md
- No carousel_media / _type / post_type detection
- Gap: videos table lacks media_type/is_carousel/parent_id for carousel support
- Platform enum
- vidscope
- CreatorInfo port type
- IngestOutcome port type
- Missing: media_type / post_type / is_carousel / parent_id Columns
- UTM parameter stripping
- _EXTRACTOR_TO_PLATFORM map
- ContentShape enum

## God Nodes (most connected - your core abstractions)
1. `VideoId NewType` - 282 edges
2. `SqliteUnitOfWork` - 240 edges
3. `Container` - 109 edges
4. `UnitOfWorkFactory` - 109 edges
5. `YtdlpDownloader` - 107 edges
6. `Video Entity` - 103 edges
7. `LocalMediaStorage` - 100 edges
8. `Platform Enum` - 91 edges
9. `StorageError Exception` - 86 edges
10. `build_mcp_server()` - 85 edges

## Surprising Connections (you probably didn't know these)
- `A-03 — Entrée `là-bas` unreachable dans `FRENCH_STOPWORDS`` --references--> `_tokenize()`  [INFERRED]
  .gsd/milestones/M012/M012-S02-REVIEW.md → src/vidscope/adapters/heuristic/analyzer.py
- `Fix` --references--> `_download_images()`  [INFERRED]
  .gsd/milestones/M012/M012-HOTFIX-XDT.md → src/vidscope/adapters/instaloader/downloader.py
- `Root cause` --references--> `_download_images()`  [INFERRED]
  .gsd/milestones/M012/M012-HOTFIX-XDT.md → src/vidscope/adapters/instaloader/downloader.py
- `Deviations` --references--> `run_openai_compatible()`  [INFERRED]
  .gsd/milestones/M004/slices/S02/S02-SUMMARY.md → src/vidscope/adapters/llm/_base.py
- `Pattern 4: Idempotent Migration Function (verified from `schema.py`)` --references--> `init_db()`  [INFERRED]
  .gsd/milestones/M011/M011-RESEARCH.md → src/vidscope/adapters/sqlite/schema.py

## Import Cycles
- None detected.

## Communities (506 total, 141 thin omitted)

### Community 0 - "VideoId NewType"
Cohesion: 0.03
Nodes (18): TaxonomyCatalog Protocol, _ensure_utc(), _row_to_link(), Analysis Entity, Link Entity, VideoId NewType, _seeded_db(), FakeLinkRepo (+10 more)

### Community 2 - "pytest"
Cohesion: 0.03
Nodes (8): _utc_now(), _tmp_data_dir(), TestPyyamlAvailable, TestSentimentLabelEnum, TestCollectionEntity, TestTagEntity, _StubFaceCounter, TestFaceCounterProtocol

### Community 3 - "DomainError Base Exception"
Cohesion: 0.04
Nodes (29): What Happened, What Happened, What Happened, _ensure_utc_for_read(), _ensure_utc_for_write(), PipelineRunRepositorySQLite, _row_to_run(), _run_to_row() (+21 more)

### Community 4 - "Platform Enum"
Cohesion: 0.06
Nodes (14): _fetch_unlinked(), main(), _parse_args(), _creator_to_row(), CreatorRepositorySQLite, _ensure_utc_for_read(), _ensure_utc_for_write(), _row_to_creator() (+6 more)

### Community 5 - "Video Entity"
Cohesion: 0.03
Nodes (15): Pitfall 5: Pipeline neutrality regression, Requirements Coverage, Data-Flow Trace (Level 4), Required Artifacts, _ensure_utc(), _row_to_video(), _video_to_row(), VideoRepositorySQLite (+7 more)

### Community 6 - "UnitOfWorkFactory"
Cohesion: 0.05
Nodes (25): GetCreatorResult, GetCreatorUseCase, ListCreatorsResult, ListCreatorsUseCase, AddWatchedAccountUseCase, RemoveWatchedAccountUseCase, vidscope_get_creator(), Clock Protocol (+17 more)

### Community 7 - "SearchLibraryUseCase"
Cohesion: 0.06
Nodes (20): SearchLibraryUseCase, FakeFrameTextRepo, FakeHashtagRepo, FakeLinkRepo, FakeMentionRepo, FakeSearchIndex, FakeUoW, FakeVideoRepo (+12 more)

### Community 8 - "AnthropicAnalyzer"
Cohesion: 0.07
Nodes (29): Anthropic, Groq, LLM providers, NVIDIA Build, OpenAI, OpenRouter, AnthropicAnalyzer, _anthropic_response() (+21 more)

### Community 9 - "YamlTaxonomy"
Cohesion: 0.05
Nodes (10): YamlTaxonomy, _deduplicate(), _pack_into_budget(), YamlVocabularySource, TestRealTaxonomyFile, TestYamlTaxonomyLoader, TestYamlTaxonomyMatch, TestYamlTaxonomyProtocolConformance (+2 more)

### Community 10 - "ShowVideoUseCase"
Cohesion: 0.06
Nodes (24): ShowVideoUseCase, _make_fake_uow(), _make_stats(), _make_video(), test_show_video_includes_latest_stats_when_present(), test_show_video_no_stats_rows_gives_none_fields(), test_show_video_not_found_new_fields_are_none(), test_show_video_result_backward_compatible() (+16 more)

### Community 11 - "acquire_container"
Cohesion: 0.07
Nodes (19): What Happened, export_command(), links_command(), list_command(), _render_frame_texts(), _render_stats(), show_command(), suggest_command() (+11 more)

### Community 12 - "heuristic_v2.py"
Cohesion: 0.11
Nodes (12): STRIDE Threat Register, _build_summary(), _compute_score(), _is_meaningful_word(), _tokenize(), _top_n(), _actionability_score(), _detect_content_type() (+4 more)

### Community 13 - "Container"
Cohesion: 0.08
Nodes (17): Container, build_mcp_server(), _resolve_tool(), TestMcpSearchFacets, _call_tool(), _seed_carousel_video(), _seed_library(), _seed_video_stats() (+9 more)

### Community 14 - "GroqAnalyzer"
Cohesion: 0.08
Nodes (19): GroqAnalyzer, _client(), _groq_response(), _no_sleep(), TestAnalyzeErrors, handler(), handler(), TestAnalyzeHappyPath (+11 more)

### Community 15 - "SqliteUnitOfWork"
Cohesion: 0.07
Nodes (15): Test de pipeline neutrality — invariant documenté, W-01 — `uow.frame_texts` absent du Protocol `UnitOfWork`, SqliteUnitOfWork, TestUoWExposure, TestSqliteUnitOfWork, _sample_video(), TestDescriptionRoundTrip, TestListByAuthor (+7 more)

### Community 16 - "test_refresh_stats.py"
Cohesion: 0.07
Nodes (28): RefreshStatsForWatchlistUseCase, RefreshStatsResult, RefreshStatsUseCase, _FrozenClock, _make_s03_uow_factory(), _make_stage(), _make_stage_raises(), _make_uow_factory() (+20 more)

### Community 17 - "vidscope_get_video"
Cohesion: 0.05
Nodes (56): What Happened, R064 Implementation: Description + Latest Engagement, Canonical References, Claude's Discretion, D-01 : Périmètre de `latest_engagement`, D-02 : Signalement de `vidscope_get_frame_texts`, D-03 : `ocr_preview` pour non-carousels, D-04 : Détection carousel (+48 more)

### Community 18 - "_make_downloader"
Cohesion: 0.09
Nodes (14): FallbackDownloader, _is_instagram_url(), PlatformRoutingDownloader, ChannelEntry Dataclass, _make_downloader(), _outcome(), TestDelegation, TestDownloadErrorNotForwarded (+6 more)

### Community 19 - "Path"
Cohesion: 0.11
Nodes (7): FakeYoutubeDL, _install_fake(), TestCookieAuthDetection, TestCreatorInfoExtraction, TestErrorTranslation, TestHappyPath, TestInfoToOutcomeM007

### Community 20 - "_FakeCollectionRepo"
Cohesion: 0.07
Nodes (18): WR-02 : `ListCollectionsUseCase` — décompte vidéos silencieusement tronqué à 10 000, AddToCollectionUseCase, CollectionSummary, CreateCollectionUseCase, ListCollectionsUseCase, RemoveFromCollectionUseCase, collection_add(), collection_create() (+10 more)

### Community 21 - "AnalyzeStage"
Cohesion: 0.10
Nodes (21): Checklist must_haves (goal-backward), Fichiers source touchés, Fichiers source à lire (non modifiés mais contextuels), Tests à étendre / modifier, Trust Boundaries, Vérification globale de phase, Résumé, Artefacts requis (+13 more)

### Community 22 - "CollectionRepositorySQLite"
Cohesion: 0.08
Nodes (15): Export schema contract, Layer Architecture, M011 — Veille workflow layer (tracking, tags, collections, exports), Out of Scope (explicit), Requirements Mapping, Slice Overview, Test Strategy, Vision (+7 more)

### Community 23 - "vidscope/ports/__init__.py"
Cohesion: 0.03
Nodes (36): What Happened, What Happened, Pattern 5: UoW Extension (verified from `unit_of_work.py` — port and adapter), STRIDE Threat Register, Trust Boundaries, STRIDE Threat Register, Trust Boundaries, Vérification des liens clés (wiring) (+28 more)

### Community 24 - "build_analyzer"
Cohesion: 0.08
Nodes (12): What Happened, build_analyzer(), repo_root_cwd(), test_the_docs_name_the_default_the_code_runs(), test_the_model_is_the_adapter_default_unless_the_env_names_one(), TestBuildAnalyzer, TestBuildAnthropicAnalyzer, TestBuildGroqAnalyzer (+4 more)

### Community 25 - "IngestStage"
Cohesion: 0.07
Nodes (23): What Happened, _build_media_key helper, _correct (post-corrections helper), detect_platform, Downloader port, IngestOutcome (Downloader outcome), IngestStage, Media Key Layout (videos/{platform}/{id}/media{ext}) (+15 more)

### Community 27 - "CliRunner"
Cohesion: 0.08
Nodes (21): Deviations, Files Created/Modified, Known Issues, T03: Shipped vidscope cookies sub-application (set/status/clear) wired to the M005 use cases. Registered alongside watch + mcp via add_typer. 12 CLI tests, all 4 quality gates clean (598 unit tests, 84 source files, 9 contracts)., Verification, Verification Evidence, What Happened, _make_ydl_mock() (+13 more)

### Community 28 - "VideoStatsRepositorySQLite"
Cohesion: 0.10
Nodes (8): VideoStatsRepositorySQLite, _persist_video(), TestAppend, TestHasAnyForVideo, TestLatestForVideo, TestListForVideo, TestListVideosWithMinSnapshots, TestNoneCountersRoundtrip

### Community 29 - "SearchVideosUseCase"
Cohesion: 0.10
Nodes (19): STRIDE Threat Register, Trust Boundaries, MCP tool signature finale `vidscope_search` (7 facets), SearchVideosUseCase, vidscope_search(), test_matrix_50_combinations_do_not_crash(), _FakeHit, _factory() (+11 more)

### Community 30 - "YtdlpDownloader"
Cohesion: 0.11
Nodes (12): CookieAuthError domain error, IngestError domain error, What Happened, ChannelEntry port type, ProbeResult port type, YtdlpDownloader.download(), entries[] channel listing (list_channel_videos), YtdlpDownloader.list_channel_videos() (+4 more)

### Community 31 - "FrameText Entity"
Cohesion: 0.11
Nodes (14): OcrEngine Protocol, OcrLine Dataclass, _ensure_utc(), FrameTextRepositorySQLite, _row_to_frame_text(), FrameText Entity, _make_frame(), _make_video() (+6 more)

### Community 32 - "NvidiaBuildAnalyzer"
Cohesion: 0.10
Nodes (17): NvidiaBuildAnalyzer, _client(), _no_sleep(), _openai_response(), TestAnalyzeErrors, handler(), TestAnalyzeHappyPath, handler() (+9 more)

### Community 33 - "build_container"
Cohesion: 0.06
Nodes (11): What Happened, Config, build_container(), _uow_factory(), sandboxed_container(), TestContainerTaxonomyWiring, _sandbox(), TestBuildContainer (+3 more)

### Community 34 - "OpenAIAnalyzer"
Cohesion: 0.11
Nodes (19): OpenAIAnalyzer, _client(), _no_sleep(), _openai_response(), TestAnalyzeErrors, handler(), handler(), TestAnalyzeHappyPath (+11 more)

### Community 35 - "OpenRouterAnalyzer"
Cohesion: 0.11
Nodes (18): OpenRouterAnalyzer, _client(), _no_sleep(), _openai_response(), TestAnalyzeErrors, handler(), TestAnalyzeHappyPath, handler() (+10 more)

### Community 36 - "ConfigError Exception"
Cohesion: 0.06
Nodes (23): Deviations, Files Created/Modified, Known Issues, T01: Added Config.whisper_model with VIDSCOPE_WHISPER_MODEL env var resolution and known-models validation — 4 new tests, 264 total green., Verification, Verification Evidence, What Happened, M004: Pluggable LLM analyzers (+15 more)

### Community 37 - "vidscope_suggest_related"
Cohesion: 0.05
Nodes (40): M002: MCP server and related-video suggestions, Slice Overview, Vision, Cross-Slice Integration, M002 Success Criteria — Final Verification, Milestone Validation: M002, Requirement Coverage, Requirement Coverage (+32 more)

### Community 38 - "run_openai_compatible"
Cohesion: 0.07
Nodes (29): Adding a new provider, LLM analyzer adapter pattern (M004), What Happened, Cross-Slice Integration, Milestone Validation: M004, Requirement Coverage, Requirement coverage, Slice Delivery Audit (+21 more)

### Community 39 - "get_config"
Cohesion: 0.09
Nodes (12): Expected Output, Inputs, T02: Created the src/vidscope/ package and a frozen-dataclass Config module with platformdirs-based path resolution and an env override., Verification, What Happened, get_config(), _sandbox(), TestAnalyzerNameConfig (+4 more)

### Community 40 - "ytdlp/downloader.py"
Cohesion: 0.10
Nodes (21): _best_image_url(), _bool_or_none(), _build_creator_info(), _describe_images(), _embed_image_url(), _embed_slides_to_outcome(), _extract_music_artist(), _fetch_slide() (+13 more)

### Community 41 - "IngestError Exception"
Cohesion: 0.07
Nodes (29): S02: Ingestion brick (yt-dlp) for Instagram, TikTok and YouTube, Tasks, What Happened, Success criteria, What Happened, Deviations, Files Created/Modified, Known Issues (+21 more)

### Community 42 - "_transcript"
Cohesion: 0.06
Nodes (19): Auto-fixed Issues, Deviations from Plan, Known Stubs, Phase M012 Plan S02: Analyze intelligence carousel — Summary, Requirements Coverage, Retroactive note for pre-existing carousels, Self-Check: PASSED, Tasks Completed (+11 more)

### Community 43 - "reset_config_cache"
Cohesion: 0.11
Nodes (10): What Happened, reset_config_cache(), TestCheckAnalyzer, TestCheckCookies, TestCheckFfmpeg, fake_run(), TestCheckVision, _fake_find_spec() (+2 more)

### Community 44 - "FasterWhisperTranscriber.transcribe"
Cohesion: 0.25
Nodes (8): Transcript domain entity, TranscriptionError domain error, hotwords beam-search boost parameter, _LANGUAGE_MAP (fr/en â†’ FRENCH/ENGLISH, else UNKNOWN), No non-audio file guard (only existence check), Post-correction regex pass (Cloudâ†’Claude etc), FasterWhisperTranscriber.transcribe(), VAD disabled (vad_filter=False) for short-form

### Community 45 - "SuggestRelatedUseCase"
Cohesion: 0.10
Nodes (18): Deviations, Files Created/Modified, Known Issues, T01: Shipped SuggestRelatedUseCase with Jaccard keyword overlap — 11 unit tests covering happy path, 6 edge cases, score ordering. Pure stdlib, zero deps., Verification, Verification Evidence, What Happened, _jaccard() (+10 more)

### Community 46 - "vidscope/application/__init__.py"
Cohesion: 0.06
Nodes (13): TrendingEntry, ListVideosResult, RefreshStatsBatchResult, RefreshStatsForWatchlistResult, SearchLibraryResult, AddedAccountResult, ListedAccountsResult, ListWatchedAccountsUseCase (+5 more)

### Community 47 - "init_db"
Cohesion: 0.07
Nodes (10): DDL finale de la table video_tracking, _create_fts5(), _ensure_analysis_v2_columns(), _ensure_m006_m007_m008_tables(), _ensure_video_stats_indexes(), _ensure_video_stats_table(), init_db(), engine() (+2 more)

### Community 48 - "ListTrendingUseCase"
Cohesion: 0.12
Nodes (15): ListTrendingUseCase, _FrozenClock, _hist(), _make_uow_factory(), _make_video(), test_engagement_rate_from_metrics_module(), test_excludes_videos_with_less_than_two_snapshots(), test_passes_platform_filter_to_repository() (+7 more)

### Community 49 - "build_engine"
Cohesion: 0.07
Nodes (14): build_engine(), clock(), engine(), uow_factory(), _factory(), uow_factory(), _factory(), _fake_container() (+6 more)

### Community 50 - "startup.py"
Cohesion: 0.09
Nodes (18): S01: Project socle, data layer and CLI skeleton, Tasks, Expected Output, Inputs, T05: Infrastructure layer: relocate config, add composition root, SQLite engine, startup checks, Verification, What Happened, What Happened (+10 more)

### Community 51 - "StorageError Exception"
Cohesion: 0.09
Nodes (11): What Happened, _normalize_key(), _account_to_row(), _ensure_utc_for_read(), _ensure_utc_for_write(), _row_to_account(), WatchAccountRepositorySQLite, WatchedAccount Entity (+3 more)

### Community 52 - "TranscribeStage"
Cohesion: 0.13
Nodes (13): What Happened, MediaStorage port, Transcriber port, TranscribeStage, engine(), FakeTranscriber, media_file(), media_storage() (+5 more)

### Community 53 - "Transcript Entity"
Cohesion: 0.07
Nodes (14): Analyzer providers, Costs and quotas — comparison table, How analyzers fit into the pipeline, Privacy notes, Quick reference, Switching providers mid-project, The default: heuristic, Verifying your setup (+6 more)

### Community 54 - "views_velocity_24h"
Cohesion: 0.09
Nodes (10): engagement_rate(), views_velocity_24h(), _make_stats(), test_engagement_rate_non_negative_when_computable(), test_engagement_rate_none_when_view_count_zero_or_none(), test_velocity_never_raises(), test_velocity_none_for_empty_history(), test_velocity_none_for_single_snapshot() (+2 more)

### Community 55 - "make_analysis"
Cohesion: 0.13
Nodes (7): build_messages(), make_analysis(), _t(), TestBuildMessages, TestMakeAnalysis, TestMakeAnalysisV2, _transcript()

### Community 56 - "LinkRepositorySQLite"
Cohesion: 0.14
Nodes (5): LinkRepositorySQLite, _link(), _make_video(), _sample_video(), TestLinkRepositoryAddAndList

### Community 57 - "test_runner.py"
Cohesion: 0.10
Nodes (13): clock(), DummyCrashingStage, DummyFailingStage, DummyOkStage, DummySatisfiedStage, engine(), FixedClock, TestFailurePaths (+5 more)

### Community 58 - "HeuristicAnalyzerV2"
Cohesion: 0.13
Nodes (11): HeuristicAnalyzerV2, _make_transcript(), _StubTaxonomy, TestAllNineFieldsPopulated, TestConstructor, TestEmptyTranscript, TestProviderName, TestReasoning (+3 more)

### Community 59 - "AnalysisRepositorySQLite"
Cohesion: 0.16
Nodes (5): _analysis_to_row(), AnalysisRepositorySQLite, _insert_video(), TestListByFilters, TestM010Persistence

### Community 60 - "_stage"
Cohesion: 0.15
Nodes (8): _ctx(), _FakeFaceCounter, _FakeMediaStorage, _stage(), TestCompoundIsSatisfied, TestContentShape, TestIsSatisfied, TestThumbnail

### Community 61 - "capture_platform_cookies"
Cohesion: 0.14
Nodes (6): capture_platform_cookies(), _write_netscape(), _inject_playwright(), _make_playwright_mock(), TestCapturePlatformCookies, TestWriteNetscape

### Community 62 - "SponsorDetector"
Cohesion: 0.12
Nodes (12): SponsorDetector, det(), TestMarkersSize, TestSponsorAffiliate, TestSponsorCaseInsensitive, TestSponsorHashtags, TestSponsorLimitationDocumented, TestSponsorLinkInBio (+4 more)

### Community 63 - "_int_or_none"
Cohesion: 0.06
Nodes (8): VideoStats domain entity, _int_or_none(), probe-never-raises contract (T-PROBE-01), YtdlpStatsProbe.probe_stats(), YtdlpStatsProbe, _make_probe(), TestIntOrNone, TestProbeStats

### Community 65 - "ShowVideoResult"
Cohesion: 0.13
Nodes (8): ShowVideoResult, _invoke_show(), _make_stats(), _make_video(), TestShowStatsActionableMessage, TestShowStatsAsciiOnly, TestShowStatsSection, TestShowStatsSingleSnapshot

### Community 66 - "TestRejections"
Cohesion: 0.06
Nodes (12): Deviations, Files Created/Modified, Known Issues, T02: Shipped detect_platform() in the domain layer: URL → Platform enum with stdlib-only parsing, suffix matching, and typed error rejection — 29 tests, 229 total green, all gates clean., Verification, Verification Evidence, What Happened, TestErrorProperties (+4 more)

### Community 67 - "Active"
Cohesion: 0.06
Nodes (32): Active, Coverage Summary, Deferred, M012 — Content Intelligence (v1.12), Out of Scope, R001 — Given a public video URL from Instagram (Reel or post), TikTok, or YouTube (video or Short), the tool downloads the media file to a local cache and records the canonical metadata (platform, author, title, duration, upload date, view count when available)., R002 — For every ingested video, produce a full-text transcript and timestamped segments in the video's spoken language. Must handle at least French and English reliably on CPU., R003 — Produce a small set of frames per video (keyframes plus a fixed-rate sample) stored as images on disk with their timestamps recorded in the DB, so a multimodal agent or a human can inspect the visual content without loading the full video. (+24 more)

### Community 68 - "FramesStage"
Cohesion: 0.18
Nodes (13): Frame domain entity, FrameExtractor port, FramesStage, cache_dir(), engine(), FakeFrameExtractor, media_file(), media_storage() (+5 more)

### Community 69 - "ytdlp/test_downloader.py"
Cohesion: 0.13
Nodes (6): _carousel_info(), _embed_page(), FakeImageYoutubeDL, _FakeResponse, TestInstagramEmbedFallback, TestInstagramImageOnlyPost

### Community 70 - "test_show_cmd.py"
Cohesion: 0.12
Nodes (8): _invoke_show(), _make_result(), _make_video(), TestShowCommandBaseline, TestShowCommandDescription, TestShowCommandHashtags, TestShowCommandMentions, TestShowCommandMusic

### Community 71 - "MentionRepositorySQLite"
Cohesion: 0.20
Nodes (7): _canonicalise_handle(), MentionRepositorySQLite, _make_video(), _mention(), _sample_video(), TestMentionRepositoryCascadeAndFind, TestMentionRepositoryReplaceAndList

### Community 72 - "RegexLinkExtractor"
Cohesion: 0.07
Nodes (12): RawLink port type, Pass 2: bare-domain regex (restricted TLD list), RegexLinkExtractor.extract() two-pass, RegexLinkExtractor, Pass 1: scheme-explicit URL regex, corpus(), extractor(), TestLinkCorpus (+4 more)

### Community 73 - "_make_uow_factory"
Cohesion: 0.11
Nodes (7): ListLinksResult, ListLinksUseCase, FakeUoW, _make_link(), _make_uow_factory(), _make_video(), TestListLinksUseCaseBasic

### Community 74 - "_FakeCollectionRepo"
Cohesion: 0.06
Nodes (5): _FakeAnalysisRepo, _FakeCollectionRepo, _FakeSearchIndex, _FakeTagRepo, _FakeTrackingRepo

### Community 75 - "IngestVideoUseCase"
Cohesion: 0.14
Nodes (14): What Happened, IngestResult, IngestVideoUseCase, StageOutcome, engine(), FakeRunner, FakeRunResult, _seed_video() (+6 more)

### Community 76 - "ExportRecord"
Cohesion: 0.08
Nodes (22): Open Questions, Phase Requirements, STRIDE Threat Register, Trust Boundaries, 11e contrat import-linter, 3 Adapters self-contained, Auto-fixed Issues, CLI `vidscope export` (+14 more)

### Community 77 - "AnalysisError Exception"
Cohesion: 0.11
Nodes (5): _parse_reasoning(), response_json_object(), AnalysisError Exception, TestParseReasoning, TestAnalysisError

### Community 78 - "TagRepositorySQLite"
Cohesion: 0.18
Nodes (7): _row_to_tag(), TagRepositorySQLite, _insert_video(), TestAssignUnassign, TestGetOrCreate, TestListAndFindTag, TestTagMigration

### Community 79 - "SentimentLexicon"
Cohesion: 0.15
Nodes (9): SentimentLexicon, lex(), TestEdgeCases, TestMixed, TestNegativeEnglish, TestNegativeFrench, TestNeutral, TestPositiveEnglish (+1 more)

### Community 80 - "HashtagRepositorySQLite"
Cohesion: 0.18
Nodes (6): _canonicalise_tag(), HashtagRepositorySQLite, _make_video(), _sample_video(), TestHashtagRepositoryCascadeAndFind, TestHashtagRepositoryReplaceAndList

### Community 81 - "VideoTrackingRepositorySQLite"
Cohesion: 0.17
Nodes (7): VideoTrackingRepositorySQLite, _insert_video(), TestCascade, TestMigration, TestReads, TestUoWExposure, TestUpsertInsert

### Community 82 - "test_app.py"
Cohesion: 0.08
Nodes (15): CLI sub-application pattern (M002, M003, M005), Deviations, Files Created/Modified, Known Issues, T02: Shipped `vidscope suggest <id>` CLI command wrapping SuggestRelatedUseCase with a rich table showing video_id/platform/title/score/matched_keywords. 14 CLI tests green., Verification, Verification Evidence, What Happened (+7 more)

### Community 83 - "GetStatusUseCase"
Cohesion: 0.10
Nodes (12): Deviations, Files Created/Modified, Known Issues, T08: Built the Typer CLI as a package with six commands (add, show, list, search, status, doctor) each in its own file — 10 CLI tests, 182 total green, full end-to-end smoke from install to add to status., Verification, Verification Evidence, What Happened, GetStatusResult (+4 more)

### Community 84 - "stub_pipeline"
Cohesion: 0.08
Nodes (17): Deviations, Files Created/Modified, Known Issues, T04: Wired FasterWhisperTranscriber + TranscribeStage into the container; pipeline now chains ingest → transcribe; updated CLI test fixture to stub WhisperModel; 284 tests green., Verification, Verification Evidence, What Happened, Deviations (+9 more)

### Community 85 - "LocalMediaStorage"
Cohesion: 0.07
Nodes (12): StorageError domain error, LocalMediaStorage, LocalMediaStorage.store() atomic copy, Path traversal guard (_resolve_safe), source_file(), storage(), TestConstructor, TestDelete (+4 more)

### Community 86 - "InstaLoaderDownloader"
Cohesion: 0.24
Nodes (5): InstaLoaderDownloader, _make_fake_instaloader(), _make_post(), TestBlockedDetection, TestInstaLoaderDownloaderDownload

### Community 87 - "TestPortSignatures"
Cohesion: 0.07
Nodes (4): TestDataclassShapes, TestLayerIsolation, TestPortSignatures, TestProtocolConformance

### Community 88 - "WatchRefresh Entity"
Cohesion: 0.13
Nodes (7): _ensure_utc_for_read(), _ensure_utc_for_write(), _refresh_to_row(), _row_to_refresh(), WatchRefreshRepositorySQLite, WatchRefresh Entity, TestWatchRefresh

### Community 89 - "explain.py"
Cohesion: 0.12
Nodes (11): ExplainAnalysisResult, ExplainAnalysisUseCase, explain_command(), _fmt_bool(), _fmt_enum(), _fmt_score(), _render(), _make_analysis() (+3 more)

### Community 90 - "Registered tools"
Cohesion: 0.08
Nodes (26): Claude Desktop configuration, Cline configuration, Example agent session, Example safe agent prompt, Rate limiting and Instagram safety, Registered tools, Safe usage rules, Security notes (+18 more)

### Community 91 - "M002: MCP server and related-video suggestions"
Cohesion: 0.09
Nodes (14): Definition of Done Results, Definition of Done Results, Deviations, Follow-ups, M002: MCP server and related-video suggestions, Requirement Outcomes, Requirement Outcomes, Success Criteria Results (+6 more)

### Community 92 - "Phase M011: Veille workflow layer — Research"
Cohesion: 0.08
Nodes (25): Assumptions Log, Code Examples, Core (already in dependencies — no new installs for S01–S03), Dev test dependency (if ROADMAP test coverage requires it), Don't Hand-Roll, Environment Availability, Import-Linter Contracts: Current + New, Many-to-many: tags assignment table (+17 more)

### Community 93 - "_ensure_description_column"
Cohesion: 0.10
Nodes (22): STRIDE Threat Register, Avertissements, IN-01 : Expression redondante `post.likes if post.likes is not None else None`, IN-02 : Import `re` en milieu de fichier dans `ytdlp/downloader.py`, IN-03 : La migration `_ensure_description_column` ne teste pas le type de colonne sur les données de migration (base existante), Informations, M012/S01 — Rapport de revue de code, Résumé (+14 more)

### Community 94 - "Frame Entity"
Cohesion: 0.10
Nodes (6): _ensure_utc(), _frame_to_row(), _row_to_frame(), Frame Entity, FakeFrameRepo, TestFrame

### Community 95 - "MetadataExtractStage"
Cohesion: 0.06
Nodes (15): Link domain entity, LinkExtractor port (description/transcript), MetadataExtractStage, RawLink TypedDict, FakeLinkExtractor, FakeTranscript, FakeTranscriptRepo, FakeUoW (+7 more)

### Community 96 - "StatsStage"
Cohesion: 0.15
Nodes (14): PipelineContext, StatsStage standalone pattern (not in default pipeline), StatsProbe port, StatsStage, _FakeStatsProbe, _make_ctx(), _make_uow(), test_execute_handles_probe_returning_none() (+6 more)

### Community 97 - "CLAUDE.md — VidScope (repo Python)"
Cohesion: 0.08
Nodes (24): Anti-features (out of scope — NE PAS ajouter), Architecture hexagonal (CRITICAL), Atelier vault (méthodologie), CLAUDE.md — VidScope (repo Python), Code style (ruff config dans pyproject), Conventions, Conventions session, Cookies & secrets (+16 more)

### Community 98 - "FasterWhisperTranscriber"
Cohesion: 0.20
Nodes (6): FasterWhisperTranscriber, Lazy WhisperModel load (_ensure_model_loaded), FakeWhisperModel, TestErrorPaths, TestHappyPath, TestLazyLoading

### Community 99 - "test_trending.py"
Cohesion: 0.13
Nodes (11): _make_entries(), _patch_container(), test_trending_empty_results(), test_trending_filters_forwarded(), test_trending_happy_path(), test_trending_invalid_platform(), test_trending_invalid_since_format(), test_trending_limit_zero_rejected() (+3 more)

### Community 100 - "fail_user"
Cohesion: 0.14
Nodes (9): What Happened, add_command(), _render_result_panel(), creator_videos(), list_creators(), _parse_platform(), show_creator(), fail_system() (+1 more)

### Community 101 - "IndexStage"
Cohesion: 0.13
Nodes (14): Deviations, Files Created/Modified, Known Issues, T02: Wired IndexStage as the 5th and final pipeline stage; pipeline now runs ingest → transcribe → frames → analyze → index; 337 tests green., Verification, Verification Evidence, What Happened, Analysis domain entity (+6 more)

### Community 102 - "infrastructure/config.py"
Cohesion: 0.09
Nodes (3): _call_trending(), TestTrendingToolHappyPath, TestTrendingToolRegistration

### Community 103 - "PlatformId NewType"
Cohesion: 0.18
Nodes (8): ListCreatorVideosResult, ListCreatorVideosUseCase, PlatformId NewType, _creator(), TestListCreatorVideosFound, TestListCreatorVideosNotFound, _video(), TestNewTypes

### Community 104 - "CliRunner"
Cohesion: 0.13
Nodes (4): TestAdd, TestStatus, TestWatch, fake_list_channel_videos()

### Community 105 - "validate_cookies_file"
Cohesion: 0.24
Nodes (4): validate_cookies_file(), TestInvalidCookies, TestValidCookies, _write()

### Community 106 - "ExportLibraryUseCase"
Cohesion: 0.17
Nodes (5): ExportLibraryUseCase, _CaptureExporter, _factory_from(), _make(), TestExportLibraryUseCase

### Community 107 - "_make_client"
Cohesion: 0.20
Nodes (5): _ctx(), _make_client(), _no_sleep(), TestCallWithRetry, handler()

### Community 108 - "What Happened"
Cohesion: 0.12
Nodes (9): Deviations, Files Created/Modified, Known Issues, T02: Added cookies_file parameter to YtdlpDownloader with init-time validation, tilde expansion, and three distinct error messages (not found / not a file / valid) — 5 new tests, 254 total green, all gates clean., Verification, Verification Evidence, What Happened, CapturingFakeYoutubeDL (+1 more)

### Community 109 - "main"
Cohesion: 0.10
Nodes (10): Deviations, Files Created/Modified, Known Issues, T03: Added `vidscope mcp serve` CLI subcommand + check_mcp_sdk doctor check (mcp 1.27.0 confirmed). doctor now shows 4 rows (ffmpeg, yt-dlp, mcp, cookies). 353 tests green., Verification, Verification Evidence, What Happened, serve() (+2 more)

### Community 110 - "FfmpegFrameExtractor"
Cohesion: 0.27
Nodes (4): FfmpegFrameExtractor, _install_fake_ffmpeg(), TestErrorPaths, TestHappyPath

### Community 111 - "IndexingError Exception"
Cohesion: 0.14
Nodes (5): _row_to_result(), SearchIndexSQLite, IndexingError Exception, SearchResult Dataclass, TestIndexingError

### Community 112 - "test_watch.py"
Cohesion: 0.18
Nodes (9): _make_stats_result(), _make_watch_summary(), _patch_watch(), test_watch_refresh_calls_both_use_cases(), execute(), test_watch_refresh_empty_watchlist(), test_watch_refresh_no_unicode_glyphs(), test_watch_refresh_resilient_to_stats_failure() (+1 more)

### Community 113 - "CsvExporter"
Cohesion: 0.17
Nodes (3): CsvExporter, _fixture(), TestCsvExporter

### Community 114 - "Goal Achievement"
Cohesion: 0.10
Nodes (19): Common Pitfalls, Pitfall 1: Breaking existing `SearchVideosUseCase` callers, Pitfall 2: Migration order dependency, Pitfall 3: `video_tracking` UNIQUE constraint on `video_id`, Pitfall 4: Tag name case sensitivity, Pitfall 6: Import-linter violation with export adapter, Pitfall 7: `updated_at` on `video_tracking`, Anti-Patterns Found (+11 more)

### Community 115 - "_parse_sentiment"
Cohesion: 0.13
Nodes (7): _parse_bool_flag(), _parse_content_type(), _parse_sentiment(), TestParseBoolFlag, TestParseContentType, TestParseSentiment, TestSystemPromptM010

### Community 116 - "SetVideoTrackingUseCase"
Cohesion: 0.22
Nodes (5): SetVideoTrackingResult, SetVideoTrackingUseCase, _FakeTrackingRepo, _make_factory(), TestSetVideoTrackingUseCase

### Community 117 - ".test_is_satisfied_after_full_execution"
Cohesion: 0.16
Nodes (5): _LocalMediaStorage, _StubFaceCounter, _StubOcr, TestVisualIntelligenceIntegration, TestVisualIntelligenceIntegrationS03

### Community 118 - "test_frame_texts_tool.py"
Cohesion: 0.14
Nodes (3): _call_tool(), _seed_video_with_frame_texts(), TestVidscopeGetFrameTexts

### Community 119 - "set_cookies"
Cohesion: 0.15
Nodes (6): clear(), from_browser(), login(), set_cookies(), status(), test_cookies()

### Community 120 - "S02: Ingestion brick (yt-dlp) for Instagram, TikTok and YouTube"
Cohesion: 0.11
Nodes (16): Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated, S02: Ingestion brick (yt-dlp) for Instagram, TikTok and YouTube (+8 more)

### Community 121 - "_assert_successful_ingest"
Cohesion: 0.15
Nodes (9): What Happened, What Happened, What Happened, What Happened, _assert_successful_ingest(), _cookies_file_available(), TestLiveInstagram, TestLiveTikTok (+1 more)

### Community 122 - "JsonExporter"
Cohesion: 0.17
Nodes (9): CR-01 : Interpolation f-string dans du DDL SQLite brut (`_ensure_analysis_v2_columns`), Fixed Issues, M011 : Rapport de correction de revue de code, WR-01 : `UntagVideoUseCase.execute` retourne `True` même si l'assignation était absente, WR-03 : `MarkdownExporter.write` — accès d'attributs directs sur un objet `Any` sans protection, JsonExporter, _fixture_records(), TestJsonExporter (+1 more)

### Community 123 - "What Was Built"
Cohesion: 0.10
Nodes (13): 8 use cases, CLI signatures finales, DDL des 4 tables (UNIQUE + FK CASCADE), Deviations from Plan, Entités `Tag` et `Collection` (frozen+slots), Interface complète des 2 Protocols, Known Stubs, Pattern de normalisation (+5 more)

### Community 124 - "VideoStats Entity"
Cohesion: 0.12
Nodes (3): _entity_to_row(), _row_to_entity(), VideoStats Entity

### Community 125 - "RefreshWatchlistUseCase"
Cohesion: 0.33
Nodes (6): RefreshWatchlistUseCase, FrozenClock, _FakeDownloader, _FakeRunner, _seed_account(), TestRefreshWatchlistUseCase

### Community 126 - "_load_fixtures"
Cohesion: 0.15
Nodes (4): _load_fixtures(), _StubTaxonomy, TestFixtureStructure, TestGoldenGate

### Community 127 - "vidscope/domain/__init__.py"
Cohesion: 0.03
Nodes (20): Field List, FaceCounter Protocol, _build_reasoning(), _ensure_utc(), _row_to_analysis(), _ensure_utc(), detect_platform(), CollectionName NewType (+12 more)

### Community 128 - "_make_container"
Cohesion: 0.15
Nodes (10): _fake_stats(), _fake_video(), _make_container(), test_cli_output_has_no_forbidden_unicode_glyphs(), test_refresh_stats_all_no_videos(), test_refresh_stats_all_one_video_ok(), test_refresh_stats_since_valid_24h(), test_refresh_stats_since_valid_7d() (+2 more)

### Community 133 - "VisualIntelligenceStage"
Cohesion: 0.13
Nodes (10): Resume-from-failure pattern (is_satisfied), FaceCounter port, FrameText domain entity, OCR Graceful Degradation (rapidocr unavailable), LinkExtractor port (OCR source), OcrEngine port, Thumbnail Key (videos.thumbnail_key), VisualIntelligenceStage (+2 more)

### Community 134 - "VidScope quickstart"
Cohesion: 0.11
Nodes (18): Adding images and carousels, Adding Instagram, Choosing a different whisper model, Driving VidScope from an AI agent, Find related videos, Ingest your first video, Inspect one video, Install (+10 more)

### Community 135 - "test_stopwords.py"
Cohesion: 0.11
Nodes (3): TestFrenchConjugatedVerbs, TestFrenchContractions, TestStopwordSetSizes

### Community 136 - "TagVideoUseCase"
Cohesion: 0.21
Nodes (5): TagVideoUseCase, UntagVideoUseCase, _factory_from(), TestTagVideoUseCase, TestUntagVideoUseCase

### Community 137 - "_make_video_with_visual"
Cohesion: 0.20
Nodes (4): _invoke_show_m008(), _make_frame_text(), _make_video_with_visual(), TestShowCommandM008

### Community 138 - "test_visual_intelligence.py"
Cohesion: 0.13
Nodes (6): _FakeFrameRepo, _FakeUoW, _FakeVideoRepo, TestExecuteContractViolations, TestExecuteMediaResolutionErrors, TestExecuteUnavailableEngine

### Community 139 - "app.py"
Cohesion: 0.12
Nodes (4): main(), _version_callback(), _parse_status(), review_command()

### Community 140 - "_build_config"
Cohesion: 0.12
Nodes (11): Deviations, Files Created/Modified, Known Issues, T02: Created the src/vidscope/ package and a frozen-dataclass Config module with platformdirs-based path resolution and an env override., Verification, Verification Evidence, What Happened, _build_config() (+3 more)

### Community 141 - "IngestOutcome Dataclass"
Cohesion: 0.12
Nodes (11): Anti-Patterns Found, Behavioral Spot-Checks, Gaps Summary, Goal Achievement, Human Verification Required, Key Link Verification, Observable Truths, Phase M012/S01: Metadata coherence at ingest — Verification Report (+3 more)

### Community 142 - "OcrLine"
Cohesion: 0.20
Nodes (6): OcrLine, _FakeOcrEngine, TestExecuteHappyPaths, _UnavailableOcrEngine, _StubOcrEngine, TestOcrEngineProtocol

### Community 143 - "container"
Cohesion: 0.26
Nodes (4): _call_tool(), container(), _insert_creator(), TestVidscopeGetCreatorTool

### Community 144 - "SearchFilters"
Cohesion: 0.30
Nodes (4): D5: S03 SearchVideos extension strategy, SearchFilters, TestSearchFiltersExtended, TestSearchFiltersIsEmpty

### Community 145 - "MarkdownExporter"
Cohesion: 0.23
Nodes (7): Avertissements, WR-01 : `UntagVideoUseCase.execute` retourne `True` même si l'assignation était absente, WR-02 : `ListCollectionsUseCase` — décompte vidéos silencieusement tronqué à 10 000, WR-03 : `MarkdownExporter.write` — accès d'attributs directs sur un objet `Any` sans protection, MarkdownExporter, _fixture(), TestMarkdownExporter

### Community 146 - "Phase M012/S03: Code Review Report"
Cohesion: 0.12
Nodes (15): Against Code Quality Rules, Against Specification (M012-S03-PLAN.md), Code Quality, Compliance Verification, Conclusion, Detailed Analysis, Edge Cases Analyzed, Phase M012/S03: Code Review Report (+7 more)

### Community 148 - "_detect_media_type_and_paths"
Cohesion: 0.31
Nodes (3): _detect_media_type_and_paths(), _make_file(), TestDetectMediaTypeAndPaths

### Community 149 - "CookiesProbeUseCase"
Cohesion: 0.33
Nodes (3): CookiesProbeUseCase, _FakeDownloader, TestCookiesProbe

### Community 150 - "_sample_creator"
Cohesion: 0.28
Nodes (3): _sample_creator(), TestCreatorRepositoryReads, TestCreatorRepositoryWrites

### Community 153 - "What Happened"
Cohesion: 0.17
Nodes (9): Deviations, Files Created/Modified, Known Issues, T05: Built the infrastructure layer: relocated Config, added SQLite engine factory with FK + WAL pragmas, startup checks for ffmpeg/yt-dlp, and the composition-root Container — 26 unit tests, 103 total green., Verification, Verification Evidence, What Happened, SystemClock (+1 more)

### Community 154 - "MonkeyPatch"
Cohesion: 0.30
Nodes (3): What Happened, _ListCapturingFake, TestListChannelVideos

### Community 155 - "_handle_from_url"
Cohesion: 0.16
Nodes (9): Deviations, Files Created/Modified, Known Issues, T01: Shipped 4 watchlist use cases (Add/List/Remove/Refresh). RefreshWatchlistUseCase iterates accounts, dedupes against existing videos, runs new URLs through PipelineRunner, captures per-account errors. 23 unit tests, 421 total green., Verification, Verification Evidence, What Happened, _handle_from_url() (+1 more)

### Community 156 - "VidScope"
Cohesion: 0.13
Nodes (15): Anti-features (out of scope), Architecture, Documentation, Installation, License, Pluggable analyzers, Privacy, Project layout (+7 more)

### Community 157 - "instaloader/test_downloader.py"
Cohesion: 0.27
Nodes (4): _download_images(), _make_node(), _make_session(), TestDownloadImages

### Community 160 - "test_values.py"
Cohesion: 0.13
Nodes (4): TestLanguage, TestPlatform, TestRunStatus, TestStageName

### Community 161 - "ProbeResult Dataclass"
Cohesion: 0.16
Nodes (5): Architecture notes, ProbeResult Dataclass, ProbeStatus Enum, fake_probe(), fake_probe()

### Community 162 - "T04: Live integration tests now extract real frames via ffmpeg (installed via winget mid-slice) and verify_s04.sh ships — YouTube + TikTok run ingest+transcribe+frames in ~10s, frames stored under MediaStorage at canonical keys."
Cohesion: 0.14
Nodes (11): S04: Frame extraction brick (ffmpeg), Tasks, What Happened, Deviations, Files Created/Modified, Known Issues, T04: Live integration tests now extract real frames via ffmpeg (installed via winget mid-slice) and verify_s04.sh ships — YouTube + TikTok run ingest+transcribe+frames in ~10s, frames stored under MediaStorage at canonical keys., Verification (+3 more)

### Community 163 - "SetCookiesUseCase"
Cohesion: 0.34
Nodes (3): SetCookiesUseCase, TestSetCookies, _valid_cookies_content()

### Community 164 - "taxonomy.yaml"
Cohesion: 0.15
Nodes (12): ai, beauty, education, fashion, finance, fitness, food, gaming (+4 more)

### Community 165 - "What Happened"
Cohesion: 0.18
Nodes (10): What Happened, Deviations, Files Created/Modified, Known Issues, T01: Shipped permissive Netscape cookies validator with 15 unit tests covering valid files, no-header exports, mixed comments, CRLF, and every error path., Verification, Verification Evidence, What Happened (+2 more)

### Community 166 - "What Was Built"
Cohesion: 0.15
Nodes (12): Auto-fixed Issues, CLI signature finale de `vidscope review`, Deviations from Plan, Known Stubs, Notes semantics (Open Q3 résolue), Pattern upsert choisi, Phase M011 Plan S01: Socle VideoTracking Summary, Self-Check: PASSED (+4 more)

### Community 167 - "What Was Built"
Cohesion: 0.15
Nodes (12): Algorithme d'intersection AND, CLI signature finale `vidscope search`, Deviations from Plan, Known Stubs, Matrix test, Oversample factor 5x préservé, Payloads fuzz SQL injection, Phase M011 Plan S03: Facetted Search Summary (+4 more)

### Community 168 - "Tests existants à étendre"
Cohesion: 0.15
Nodes (9): Checklist must_haves (goal-backward), Downloaders touchés, Port touché, Schéma + repo touchés, Stage touché, Tests existants à étendre, Trust Boundaries, Vérification globale de phase (+1 more)

### Community 169 - "refresh_stats_command"
Cohesion: 0.15
Nodes (4): _parse_since(), refresh_stats_command(), _render_batch(), _render_single()

### Community 172 - "test_transcriber.py"
Cohesion: 0.32
Nodes (5): FakeSegment, _make_fake_with_segments(), __init__(), __init__(), TestPostCorrections

### Community 173 - "fake_model_class"
Cohesion: 0.18
Nodes (5): fake_model_class(), __init__(), FakeInfo, __init__(), transcribe()

### Community 174 - "_make_container"
Cohesion: 0.19
Nodes (4): _make_analysis(), _make_container(), _make_video(), TestExplainCommand

### Community 175 - "_make_result"
Cohesion: 0.19
Nodes (3): _make_link(), _make_result(), TestLinksCommandBasic

### Community 176 - "Cookie-based authentication"
Cohesion: 0.17
Nodes (12): 5-minute setup, Advanced: `VIDSCOPE_COOKIES_FILE` environment variable, Cookie-based authentication, Other `vidscope cookies` commands, Platform support matrix, Security, Step 2 — Install with `vidscope cookies set`, Step 3 — Verify with `vidscope cookies test` (+4 more)

### Community 177 - "S03: Transcription brick (faster-whisper)"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 178 - "T01: Shipped FfmpegFrameExtractor: subprocess wrapper with shutil.which preflight, configurable fps, max_frames cap, typed errors for all 6 failure modes — 9 stubbed unit tests, ffmpeg subprocess never invoked."
Cohesion: 0.18
Nodes (9): Deviations, Files Created/Modified, Known Issues, T01: Shipped FfmpegFrameExtractor: subprocess wrapper with shutil.which preflight, configurable fps, max_frames cap, typed errors for all 6 failure modes — 9 stubbed unit tests, ffmpeg subprocess never invoked., Verification, Verification Evidence, What Happened, _FakeCompleted (+1 more)

### Community 179 - "S05: Heuristic analyzer with pluggable provider interface"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 180 - "S06: End-to-end wiring, FTS5 index, search and status commands"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 181 - "S03: Documentation, verify-m002.sh, and milestone closure"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 182 - "S01: Watchlist schema + WatchAccountRepository + channel listing"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 183 - "S02: WatchRefreshUseCase + vidscope watch CLI sub-application"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 184 - "S03: Docs + verify-m003.sh + milestone closure"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 185 - "S02: Remaining 4 LLM providers (NVIDIA Build, OpenRouter, OpenAI, Anthropic)"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 186 - "What Happened"
Cohesion: 0.33
Nodes (4): What Happened, CookiesStatus, GetCookiesStatusUseCase, TestGetCookiesStatus

### Community 187 - "S03: Docs rewrite + verify-m005.sh + R025 validation + milestone closure"
Cohesion: 0.17
Nodes (11): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+3 more)

### Community 188 - "instaloader/downloader.py"
Cohesion: 0.20
Nodes (3): _fetch(), _is_blocked(), _load_netscape_cookies()

### Community 189 - "show_video.py"
Cohesion: 0.21
Nodes (3): _ensure_utc(), _row_to_hashtag(), Hashtag Entity

### Community 190 - "search_command"
Cohesion: 0.21
Nodes (4): _fmt_filters(), _parse_content_type(), _parse_sponsored(), search_command()

### Community 191 - "trending_command"
Cohesion: 0.17
Nodes (4): _parse_platform(), _parse_window(), _render_trending(), trending_command()

### Community 193 - "test_collections_cmd.py"
Cohesion: 0.23
Nodes (3): _insert_video(), TestCollectionCmd, _tmp_data_dir()

### Community 196 - "M001: Pipeline ponctuel end-to-end"
Cohesion: 0.18
Nodes (10): Definition of Done Results, Definition of Done Results, Deviations, Follow-ups, M001: Pipeline ponctuel end-to-end, Requirement Outcomes, Requirement Outcomes, Success Criteria Results (+2 more)

### Community 197 - "Milestone Validation: M001"
Cohesion: 0.18
Nodes (10): Cross-Slice Integration, M001 Success Criteria — Final Verification, Milestone Validation: M001, Requirement Coverage, Requirement Coverage, Slice Delivery Audit, Success Criteria Checklist, Verdict Rationale (+2 more)

### Community 198 - "S01: Project socle, data layer and CLI skeleton"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 199 - ".update_status"
Cohesion: 0.20
Nodes (8): Deviations, Deviations, Files Created/Modified, Known Issues, T06: Live-network integration tests on three platforms: YouTube Short ✅, TikTok video ✅, Instagram Reel ⚠️ xfailed with clear "Instagram requires login" message — surfaced a real runner bug on pipeline_runs.video_id update and fixed it along the way., Verification, Verification Evidence, What Happened

### Community 200 - "T02: Shipped FasterWhisperTranscriber: lazy model loading, language auto-detection, VAD filtering, typed error translation, faster_whisper imported in exactly one file — 11 stubbed unit tests, 275 total green, all gates clean."
Cohesion: 0.18
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped FasterWhisperTranscriber: lazy model loading, language auto-detection, VAD filtering, typed error translation, faster_whisper imported in exactly one file — 11 stubbed unit tests, 275 total green, all gates clean., Verification, Verification Evidence, What Happened

### Community 201 - "S04: Frame extraction brick (ffmpeg)"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 202 - "S07: Cookie-based authentication for Instagram (and other gated content)"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 203 - "S01: MCP server foundation with 5 read-only tools"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 204 - "S01: LLM adapter foundation: shared base + first concrete provider (Groq)"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 205 - "S03: Doctor integration, docs, verify-m004.sh, milestone closure"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 206 - "S01: Cookies file validation + status + clear (read-only + simple writes)"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 207 - "S02: Cookies probe + typed CookieAuthError + better error remediation"
Cohesion: 0.18
Nodes (10): Deviations, Files Created/Modified, Follow-ups, Known Limitations, New Requirements Surfaced, Requirements Advanced, Requirements Invalidated or Re-scoped, Requirements Validated (+2 more)

### Community 209 - "application/cookies.py"
Cohesion: 0.18
Nodes (3): ClearCookiesResult, _default_cookies_path(), SetCookiesResult

### Community 211 - "ListTagsUseCase"
Cohesion: 0.25
Nodes (3): ListTagsUseCase, ListVideoTagsUseCase, TestListUseCases

### Community 214 - ".test_collection_facet"
Cohesion: 0.25
Nodes (4): _seeded_db(), TestSqlInjectionResistance, _factory(), _factory()

### Community 215 - "vocabulary.yaml"
Cohesion: 0.20
Nodes (9): ai, brands, corrections, right, wrong, en, fr, hotwords (+1 more)

### Community 216 - "VidScope Watchlist"
Cohesion: 0.20
Nodes (10): Commands, Concepts, Cookies, Database, Scheduling, `vidscope watch add <url>`, `vidscope watch list`, `vidscope watch refresh [-n LIMIT]` (+2 more)

### Community 217 - "updates"
Cohesion: 0.20
Nodes (9): mineures, update-types, interval, updates, directory, groups, package-ecosystem, schedule (+1 more)

### Community 218 - "Milestone Validation: M005"
Cohesion: 0.20
Nodes (9): Cross-Slice Integration, Milestone Validation: M005, Requirement Coverage, Requirement coverage, Slice Delivery Audit, Success Criteria Checklist, Verdict Rationale, Verification Class Compliance (+1 more)

### Community 219 - "Architecture Patterns"
Cohesion: 0.20
Nodes (10): Anti-Patterns to Avoid, Architecture Patterns, Existing Layer Structure (verified), Pattern 1: Frozen Domain Entity (verified from `entities.py`), Pattern 2: StrEnum Value Object (verified from `values.py`), Pattern 3: Repository Protocol (verified from `ports/repositories.py`), Pattern 4: Idempotent Migration Function (verified from `schema.py`), Pattern 6: CLI Sub-App (verified from `commands/watch.py` + `app.py`) (+2 more)

### Community 220 - "Tests ajoutés"
Cohesion: 0.44
Nodes (3): Tests ajoutés, _normalize_post_typename(), TestNormalizePostTypename

### Community 221 - "M012 — Content Intelligence (v1.12)"
Cohesion: 0.20
Nodes (9): Coverage Map, M012 — Content Intelligence (v1.12), M012/S01: Metadata cohérence à l'ingestion, M012/S02: Analyze intelligence carousel, M012/S03: MCP output enrichi, M012/S04: Audit dead code inter-adapters, Phase Details, Phases (+1 more)

### Community 222 - "Résultat par rapport à l'objectif"
Cohesion: 0.20
Nodes (9): Anti-patterns détectés, Couverture des exigences, Mineurs (non-bloquants), Phase M012/S02 : Analyze intelligence carousel — Rapport de vérification, Résultat par rapport à l'objectif, Résumé des écarts vs PLAN, Trace du flux de données (Niveau 4), Vérification humaine requise (+1 more)

### Community 226 - "VidScope Export Schema v1"
Cohesion: 0.22
Nodes (8): Adding a New Export Format, CSV, JSON, Markdown, Per-Format Conventions, Rationale, Stability Contract, VidScope Export Schema v1

### Community 228 - "M003: Account monitoring and scheduled refresh"
Cohesion: 0.22
Nodes (8): Definition of Done Results, Deviations, Follow-ups, M003: Account monitoring and scheduled refresh, Requirement Outcomes, Requirement Status Transitions, Success Criteria Results, What Happened

### Community 229 - "Milestone Validation: M003"
Cohesion: 0.22
Nodes (8): Cross-Slice Integration, Milestone Validation: M003, Requirement Coverage, Slice Delivery Audit, Success Criteria, Success Criteria Checklist, Verdict Rationale, Verification Class Compliance

### Community 230 - "T03: Wired Groq into the analyzer registry, added httpx to pure layers' forbidden list, added llm-isolation contract. All 4 gates clean (ruff, mypy strict on 77 files, 490 pytest, 9 import-linter contracts)."
Cohesion: 0.22
Nodes (7): Deviations, Files Created/Modified, Known Issues, T03: Wired Groq into the analyzer registry, added httpx to pure layers' forbidden list, added llm-isolation contract. All 4 gates clean (ruff, mypy strict on 77 files, 490 pytest, 9 import-linter contracts)., Verification, Verification Evidence, _backoff_seconds()

### Community 231 - "UAT — M004/S03: Closure (doctor + docs + verify + R024)"
Cohesion: 0.22
Nodes (8): Quality gates, S03: Doctor integration, docs, verify-m004.sh, milestone closure — UAT, UAT — M004/S03: Closure (doctor + docs + verify + R024), Verify docs, Verify each provider produces an Analysis (no real keys needed), Verify R024 is validated, Verify the closure signal, Verify the doctor row

### Community 232 - "M011 : Rapport de revue de code"
Cohesion: 0.22
Nodes (8): CR-01 : Interpolation f-string dans du DDL SQLite brut (`_ensure_analysis_v2_columns`), IN-01 : `CsvExporter.write` — comportement asymétrique quand `records` est vide, IN-02 : `TYPE_CHECKING` import inutilisé dans `export_library.py`, IN-03 : `_parse_tracking_status` dupliqué entre `search.py` et `export.py`, Info, M011 : Rapport de revue de code, Problèmes critiques, Résumé

### Community 233 - "Détails"
Cohesion: 0.22
Nodes (8): A-01 — Entrées `n'a` et `j'y` redondantes dans `_FRENCH_CONTRACTIONS`, A-02 — Entrées `dit` et `mis` redondantes dans `_FRENCH_COMMON_VERBS`, A-03 — Entrée `là-bas` unreachable dans `FRENCH_STOPWORDS`, Détails, Findings, I-01 — Double évaluation implicite de `ft.text.strip()` dans le filtre OCR, M012/S02 — Rapport de Code Review, Points validés (conformes)

### Community 239 - "Knowledge"
Cohesion: 0.25
Nodes (7): Application layer cannot import infrastructure (M005), Architecture rules — non-negotiable, Don't use unicode glyphs in CLI output that goes to stdout (M005), httpx + mcp are forbidden in domain/ports (M004), Knowledge, Probe pattern for diagnostic operations (M005), Use Annotated[T, typer.Argument(...)] for non-str CLI defaults (M005)

### Community 240 - "T01: Installed uv toolchain, pinned Python 3.13, declared runtime + dev deps with compatible-release specifiers, and committed uv.lock."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T01: Installed uv toolchain, pinned Python 3.13, declared runtime + dev deps with compatible-release specifiers, and committed uv.lock., Verification, Verification Evidence, What Happened

### Community 241 - "T10: Built scripts/verify-s01.sh — a 13-step bash verification script that exercises install + quality gates + CLI smoke + DB schema + ingest round-trip + doctor + error paths in one command, sandboxed under a tmp data dir."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T10: Built scripts/verify-s01.sh — a 13-step bash verification script that exercises install + quality gates + CLI smoke + DB schema + ingest round-trip + doctor + error paths in one command, sandboxed under a tmp data dir., Verification, Verification Evidence, What Happened

### Community 242 - "T06: Shipped scripts/verify-s03.sh — 7-step fast mode + integration block with whisper model warning + sandboxed DB transcript verification."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T06: Shipped scripts/verify-s03.sh — 7-step fast mode + integration block with whisper model warning + sandboxed DB transcript verification., Verification, Verification Evidence, What Happened

### Community 243 - "T02: Shipped FramesStage: orchestrates FrameExtractor + MediaStorage + FrameRepository, copies extracted frames to stable storage keys, cheap is_satisfied DB check — 9 stage tests, 25 stages tests total."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped FramesStage: orchestrates FrameExtractor + MediaStorage + FrameRepository, copies extracted frames to stable storage keys, cheap is_satisfied DB check — 9 stage tests, 25 stages tests total., Verification, Verification Evidence, What Happened

### Community 244 - "T03: Wired FfmpegFrameExtractor + FramesStage into the container as the third stage; CLI fixture extended to stub ffmpeg subprocess; pipeline now runs ingest → transcribe → frames; 300 tests green."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T03: Wired FfmpegFrameExtractor + FramesStage into the container as the third stage; CLI fixture extended to stub ffmpeg subprocess; pipeline now runs ingest → transcribe → frames; 300 tests green., Verification, Verification Evidence, What Happened

### Community 245 - "T01: Shipped HeuristicAnalyzer + StubAnalyzer + FR/EN stopword lists — pure-Python zero-network analyzer with composite scoring, 15 unit tests, 70ms."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T01: Shipped HeuristicAnalyzer + StubAnalyzer + FR/EN stopword lists — pure-Python zero-network analyzer with composite scoring, 15 unit tests, 70ms., Verification, Verification Evidence, What Happened

### Community 246 - "T02: Shipped analyzer registry + Config.analyzer_name + VIDSCOPE_ANALYZER env var. Pluggable seam (R010) proven by registering both HeuristicAnalyzer and StubAnalyzer."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped analyzer registry + Config.analyzer_name + VIDSCOPE_ANALYZER env var. Pluggable seam (R010) proven by registering both HeuristicAnalyzer and StubAnalyzer., Verification, Verification Evidence, What Happened

### Community 247 - "T03: Shipped AnalyzeStage: reads transcript, runs analyzer, persists analysis with cheap is_satisfied DB check — 6 stage tests, 31 stage tests total."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T03: Shipped AnalyzeStage: reads transcript, runs analyzer, persists analysis with cheap is_satisfied DB check — 6 stage tests, 31 stage tests total., Verification, Verification Evidence, What Happened

### Community 248 - "T04: Wired analyzer + analyze stage into the container as the 4th stage; pipeline now runs ingest → transcribe → frames → analyze; live integration confirms 4-stage chain on YouTube + TikTok in ~10s; verify-s05.sh ships."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T04: Wired analyzer + analyze stage into the container as the 4th stage; pipeline now runs ingest → transcribe → frames → analyze; live integration confirms 4-stage chain on YouTube + TikTok in ~10s; verify-s05.sh ships., Verification, Verification Evidence, What Happened

### Community 249 - "T01: Shipped IndexStage: writes transcripts + analysis summaries to FTS5 via uow.search_index, idempotent re-indexing — 6 stage tests, search returns real hits."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T01: Shipped IndexStage: writes transcripts + analysis summaries to FTS5 via uow.search_index, idempotent re-indexing — 6 stage tests, search returns real hits., Verification, Verification Evidence, What Happened

### Community 250 - "T04: Manual end-to-end CLI smoke validated: vidscope add → status → list → show → search all work on a real YouTube Short, FTS5 search returns 2 hits ('music' from transcript + analysis_summary). Quickstart doc shipped."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T04: Manual end-to-end CLI smoke validated: vidscope add → status → list → show → search all work on a real YouTube Short, FTS5 search returns 2 hits ('music' from transcript + analysis_summary). Quickstart doc shipped., Verification, Verification Evidence, What Happened

### Community 251 - "T05: Shipped scripts/verify-m001.sh — milestone-level verification: 9 steps including quality gates, live integration on 5-stage pipeline, real CLI end-to-end demo. PASSED on dev machine: 9/9 green, real YouTube ingest → search produces 2 hits."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T05: Shipped scripts/verify-m001.sh — milestone-level verification: 9 steps including quality gates, live integration on 5-stage pipeline, real CLI end-to-end demo. PASSED on dev machine: 9/9 green, real YouTube ingest → search produces 2 hits., Verification, Verification Evidence, What Happened

### Community 252 - "T06: Wrote docs/cookies.md (169 lines) covering Quick Start, browser export instructions for Firefox/Chrome, configuration priority, verification, troubleshooting, and security note — gitignore already covers cookies.txt patterns."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T06: Wrote docs/cookies.md (169 lines) covering Quick Start, browser export instructions for Firefox/Chrome, configuration priority, verification, troubleshooting, and security note — gitignore already covers cookies.txt patterns., Verification, Verification Evidence, What Happened

### Community 253 - "T07: Shipped scripts/verify-s07.sh — 11-step bash verification with --skip-integration fast mode, cookies-aware integration block, misconfigured-cookies fail-fast test, and a summary that adapts to whether cookies are configured."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T07: Shipped scripts/verify-s07.sh — 11-step bash verification with --skip-integration fast mode, cookies-aware integration block, misconfigured-cookies fail-fast test, and a summary that adapts to whether cookies are configured., Verification, Verification Evidence, What Happened

### Community 254 - "T01: Added mcp SDK 1.27.0 as a runtime dependency, declared compatible-release specifier, added mcp modules to mypy ignore_missing_imports. 337 tests still green."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T01: Added mcp SDK 1.27.0 as a runtime dependency, declared compatible-release specifier, added mcp modules to mypy ignore_missing_imports. 337 tests still green., Verification, Verification Evidence, What Happened

### Community 255 - "T02: Shipped vidscope.mcp.server with 5 FastMCP tools wrapping the existing M001 use cases. 14 unit tests using call_tool() against a sandboxed container — no stdio, no network. 351 tests total green."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped vidscope.mcp.server with 5 FastMCP tools wrapping the existing M001 use cases. 14 unit tests using call_tool() against a sandboxed container — no stdio, no network. 351 tests total green., Verification, Verification Evidence, What Happened

### Community 256 - "T04: Extended import-linter with the mcp layer and a new forbidden contract — 8 contracts now enforced (up from 7). Architecture test expected contracts list updated. 353 tests green."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T04: Extended import-linter with the mcp layer and a new forbidden contract — 8 contracts now enforced (up from 7). Architecture test expected contracts list updated. 353 tests green., Verification, Verification Evidence, What Happened

### Community 257 - "T05: Shipped tests/integration/test_mcp_server.py with 2 subprocess integration tests that spawn the MCP server via `python -m vidscope.mcp.server` and exchange real JSON-RPC over stdio. Both pass in 1.79s."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T05: Shipped tests/integration/test_mcp_server.py with 2 subprocess integration tests that spawn the MCP server via `python -m vidscope.mcp.server` and exchange real JSON-RPC over stdio. Both pass in 1.79s., Verification, Verification Evidence, What Happened

### Community 258 - "T01: Wrote docs/mcp.md (287 lines) covering MCP overview, 6 tools with return shapes, Claude Desktop + Cline configs, example session, troubleshooting, security notes."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T01: Wrote docs/mcp.md (287 lines) covering MCP overview, 6 tools with return shapes, Claude Desktop + Cline configs, example session, troubleshooting, security notes., Verification, Verification Evidence, What Happened

### Community 259 - "T02: Shipped scripts/verify-m002.sh — 10-step milestone gate with --skip-integration fast mode. Runs quality gates + unit tests + MCP subprocess tests + real `vidscope suggest` CLI demo seeding 2 videos. 10/10 green on dev machine."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped scripts/verify-m002.sh — 10-step milestone gate with --skip-integration fast mode. Runs quality gates + unit tests + MCP subprocess tests + real `vidscope suggest` CLI demo seeding 2 videos. 10/10 green on dev machine., Verification, Verification Evidence, What Happened

### Community 260 - "T02: Shipped watched_accounts + watch_refreshes SQLite tables with compound UNIQUE constraint, WatchAccountRepositorySQLite + WatchRefreshRepositorySQLite, SqliteUnitOfWork exposes both. 18 new tests, 391 total green."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped watched_accounts + watch_refreshes SQLite tables with compound UNIQUE constraint, WatchAccountRepositorySQLite + WatchRefreshRepositorySQLite, SqliteUnitOfWork exposes both. 18 new tests, 391 total green., Verification, Verification Evidence, What Happened

### Community 261 - "T01: Shipped docs/watchlist.md, scripts/verify-m003.sh (9 steps, 9/9 green), updated PROJECT.md, marked R021 + R022 as validated. M003 ready for milestone closure."
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T01: Shipped docs/watchlist.md, scripts/verify-m003.sh (9 steps, 9/9 green), updated PROJECT.md, marked R021 + R022 as validated. M003 ready for milestone closure., Verification, Verification Evidence, What Happened

### Community 262 - "M004: Pluggable LLM analyzers"
Cohesion: 0.25
Nodes (7): Definition of Done Results, Deviations, Follow-ups, M004: Pluggable LLM analyzers, Requirement Outcomes, Requirement status transitions, Success Criteria Results

### Community 263 - "What Happened"
Cohesion: 0.25
Nodes (7): Deviations, Files Created/Modified, Known Issues, T02: Shipped GroqAnalyzer — first concrete LLM provider, 17 unit tests via httpx.MockTransport, all green., Verification, Verification Evidence, What Happened

### Community 264 - "M005: Cookies UX improvements"
Cohesion: 0.25
Nodes (7): Definition of Done Results, Deviations, Follow-ups, M005: Cookies UX improvements, Requirement Outcomes, Requirement status transitions, Success Criteria Results

### Community 265 - "UAT — M005/S03: Closure (docs + verify + R025 validated)"
Cohesion: 0.25
Nodes (7): Quality gates, S03: Docs rewrite + verify-m005.sh + R025 validation + milestone closure — UAT, UAT — M005/S03: Closure (docs + verify + R025 validated), Verify docs, Verify R025 is validated, Verify the closure signal, Verify the cookies cycle works

### Community 266 - "Phase M011 — Validation Strategy"
Cohesion: 0.25
Nodes (7): Manual-Only Verifications, Per-Task Verification Map, Phase M011 — Validation Strategy, Sampling Rate, Test Infrastructure, Validation Sign-Off, Wave 0 Requirements

### Community 267 - "VidScope"
Cohesion: 0.25
Nodes (7): Architecture / Key Patterns, Capability Contract, Core Value, Current Milestone: v1.12 — Content Intelligence, Milestone Sequence, VidScope, What This Is

### Community 273 - "FfmpegFrameExtractor.extract_frames"
Cohesion: 0.29
Nodes (7): Frame domain entity, FrameExtractionError domain error, FfmpegFrameExtractor.extract_frames(), Default FPS=0.2 (1 frame per 5s), Output template frame_%04d.jpg, max_frames=30 cap, No image/non-video input guard in frame_extractor

### Community 274 - "T03: Built the pure-Python domain layer: entities, value objects, typed error hierarchy, 60 unit tests running in 80ms with zero third-party imports."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T03: Built the pure-Python domain layer: entities, value objects, typed error hierarchy, 60 unit tests running in 80ms with zero third-party imports., Verification, Verification Evidence

### Community 275 - "T04: Defined the ports layer: 14 runtime-checkable Protocols plus 4 DTO dataclasses spanning persistence, storage, pipeline stages, and time — no implementations, imports only vidscope.domain."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T04: Defined the ports layer: 14 runtime-checkable Protocols plus 4 DTO dataclasses spanning persistence, storage, pipeline stages, and time — no implementations, imports only vidscope.domain., Verification, Verification Evidence

### Community 276 - "T06: Built every SQLite adapter (schema, 5 repositories, UnitOfWork, FTS5 SearchIndex) plus LocalMediaStorage with path-traversal protection — 52 adapter tests, 155 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T06: Built every SQLite adapter (schema, 5 repositories, UnitOfWork, FTS5 SearchIndex) plus LocalMediaStorage with path-traversal protection — 52 adapter tests, 155 total green., Verification, Verification Evidence

### Community 277 - "T07: Built the PipelineRunner with resume-from-failure + transactional run-row coupling and five application use cases — 14 new tests, 172 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T07: Built the PipelineRunner with resume-from-failure + transactional run-row coupling and five application use cases — 14 new tests, 172 total green., Verification, Verification Evidence

### Community 278 - "T09: Landed the full quality-gate baseline: ruff clean, mypy strict clean on 47 files, import-linter with 7 hexagonal-architecture contracts enforced via a pytest architecture test, 185 total tests green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T09: Landed the full quality-gate baseline: ruff clean, mypy strict clean on 47 files, import-linter with 7 hexagonal-architecture contracts enforced via a pytest architecture test, 185 total tests green., Verification, Verification Evidence

### Community 279 - "T01: Shipped YtdlpDownloader: single-file yt-dlp wrapper behind the Downloader port with typed error translation, extractor-to-platform mapping, multi-path media file resolution, 18 unit tests with stubbed yt-dlp — 200 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T01: Shipped YtdlpDownloader: single-file yt-dlp wrapper behind the Downloader port with typed error translation, extractor-to-platform mapping, multi-path media file resolution, 18 unit tests with stubbed yt-dlp — 200 total green., Verification, Verification Evidence

### Community 280 - "T03: Shipped IngestStage: orchestrates Downloader + MediaStorage + VideoRepository through ports only, with tempdir sandboxing, platform mismatch detection, and DB-level idempotence via upsert — 9 stage tests, 238 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T03: Shipped IngestStage: orchestrates Downloader + MediaStorage + VideoRepository through ports only, with tempdir sandboxing, platform mismatch detection, and DB-level idempotence via upsert — 9 stage tests, 238 total green., Verification, Verification Evidence

### Community 281 - "T04: Wired the full pipeline through the Container and rewrote IngestVideoUseCase from S01 skeleton to real runner-backed implementation — 240 tests green, 4 gates clean, CLI unsupported-URL path exercised end-to-end without network."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T04: Wired the full pipeline through the Container and rewrote IngestVideoUseCase from S01 skeleton to real runner-backed implementation — 240 tests green, 4 gates clean, CLI unsupported-URL path exercised end-to-end without network., Verification, Verification Evidence

### Community 282 - "T07: Shipped scripts/verify-s02.sh — 12-step bash verification with --skip-integration fast mode, sandboxed tmp dir, live YouTube/TikTok/Instagram ingest, and a sandboxed-DB round-trip that writes a real row to prove the ingest stage is alive."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T07: Shipped scripts/verify-s02.sh — 12-step bash verification with --skip-integration fast mode, sandboxed tmp dir, live YouTube/TikTok/Instagram ingest, and a sandboxed-DB round-trip that writes a real row to prove the ingest stage is alive., Verification, Verification Evidence

### Community 283 - "T03: Shipped TranscribeStage: orchestrates Transcriber + MediaStorage + TranscriptRepository, is_satisfied checks DB cheaply for resume-from-failure, propagates typed errors — 9 stage tests, 284 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T03: Shipped TranscribeStage: orchestrates Transcriber + MediaStorage + TranscriptRepository, is_satisfied checks DB cheaply for resume-from-failure, propagates typed errors — 9 stage tests, 284 total green., Verification, Verification Evidence

### Community 284 - "T05: Live integration tests now exercise ingest+transcribe end-to-end on real networks: YouTube ✅, TikTok ✅, Instagram xfail (cookies needed). Discovered and fixed two real bugs in the transcriber along the way."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T05: Live integration tests now exercise ingest+transcribe end-to-end on real networks: YouTube ✅, TikTok ✅, Instagram xfail (cookies needed). Discovered and fixed two real bugs in the transcriber along the way., Verification, Verification Evidence

### Community 285 - "T03: Live integration tests now validate the full 5-stage pipeline with FTS5 hit assertion: TikTok + YouTube produce real searchable index in ~15s."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T03: Live integration tests now validate the full 5-stage pipeline with FTS5 hit assertion: TikTok + YouTube produce real searchable index in ~15s., Verification, Verification Evidence

### Community 286 - "T01: Added cookies_file field to Config with three-step resolution (VIDSCOPE_COOKIES_FILE env > data_dir/cookies.txt > None) — 6 new tests, 249 total green, all gates clean."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T01: Added cookies_file field to Config with three-step resolution (VIDSCOPE_COOKIES_FILE env > data_dir/cookies.txt > None) — 6 new tests, 249 total green, all gates clean., Verification, Verification Evidence

### Community 287 - "T03: Wired Config.cookies_file through build_container() to YtdlpDownloader — misconfigured cookies now fail container startup with a typed IngestError, 3 new tests, 257 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T03: Wired Config.cookies_file through build_container() to YtdlpDownloader — misconfigured cookies now fail container startup with a typed IngestError, 3 new tests, 257 total green., Verification, Verification Evidence

### Community 288 - "T04: Added check_cookies() to startup checks with three semantic states (ok+configured / ok+optional / not-ok+missing) — vidscope doctor now reports cookies as a third row, 4 new tests, 260 total green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T04: Added check_cookies() to startup checks with three semantic states (ok+configured / ok+optional / not-ok+missing) — vidscope doctor now reports cookies as a third row, 4 new tests, 260 total green., Verification, Verification Evidence

### Community 289 - "T05: Reordered integration tests Instagram→TikTok→YouTube per D027, made Instagram conditionally xfail-or-pass based on VIDSCOPE_COOKIES_FILE — operators now see priority platform status first and have a clear path from xfail to passing."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T05: Reordered integration tests Instagram→TikTok→YouTube per D027, made Instagram conditionally xfail-or-pass based on VIDSCOPE_COOKIES_FILE — operators now see priority platform status first and have a clear path from xfail to passing., Verification, Verification Evidence

### Community 290 - "T01: Added WatchedAccount + WatchRefresh domain entities, WatchAccountRepository + WatchRefreshRepository + ChannelEntry ports, Downloader.list_channel_videos method + UnitOfWork.watch_accounts + watch_refreshes attributes. 113 domain + port tests green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T01: Added WatchedAccount + WatchRefresh domain entities, WatchAccountRepository + WatchRefreshRepository + ChannelEntry ports, Downloader.list_channel_videos method + UnitOfWork.watch_accounts + watch_refreshes attributes. 113 domain + port tests green., Verification, Verification Evidence

### Community 291 - "T03: Implemented YtdlpDownloader.list_channel_videos using yt-dlp's extract_flat=True. 7 new tests, 398 total green, 4 quality gates clean, YtdlpDownloader now conforms to the extended Downloader Protocol."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T03: Implemented YtdlpDownloader.list_channel_videos using yt-dlp's extract_flat=True. 7 new tests, 398 total green, 4 quality gates clean, YtdlpDownloader now conforms to the extended Downloader Protocol., Verification, Verification Evidence

### Community 292 - "T01: Shipped the shared LLM adapter helpers (_base.py): build_messages, parse_llm_json, call_with_retry, make_analysis. 34 unit tests via httpx.MockTransport, all green."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T01: Shipped the shared LLM adapter helpers (_base.py): build_messages, parse_llm_json, call_with_retry, make_analysis. 34 unit tests via httpx.MockTransport, all green., Verification, Verification Evidence

### Community 293 - "T02: Shipped AnthropicAnalyzer using the native /v1/messages format (not the OpenAI-compat layer). All 5 LLM providers now register. 552 tests, 9 contracts, 81 source files mypy strict."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T02: Shipped AnthropicAnalyzer using the native /v1/messages format (not the OpenAI-compat layer). All 5 LLM providers now register. 552 tests, 9 contracts, 81 source files mypy strict., Verification, Verification Evidence

### Community 294 - "T01: Wired analyzer status into vidscope doctor, wrote docs/analyzers.md, shipped verify-m004.sh (9 steps green), validated R024, updated PROJECT.md + KNOWLEDGE.md."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T01: Wired analyzer status into vidscope doctor, wrote docs/analyzers.md, shipped verify-m004.sh (9 steps green), validated R024, updated PROJECT.md + KNOWLEDGE.md., Verification, Verification Evidence

### Community 295 - "T02: Shipped 3 cookies use cases (Set/GetStatus/Clear) + tightened the application-has-no-adapters contract to also forbid infrastructure imports. Surfaced an architectural hole and closed it."
Cohesion: 0.29
Nodes (6): Deviations, Files Created/Modified, Known Issues, T02: Shipped 3 cookies use cases (Set/GetStatus/Clear) + tightened the application-has-no-adapters contract to also forbid infrastructure imports. Surfaced an architectural hole and closed it., Verification, Verification Evidence

### Community 296 - "Key Design Decisions (Resolved)"
Cohesion: 0.29
Nodes (7): D1: `VideoTracking` auto-create on first access, D2: TrackingStatus state machine, D3: Tag name uniqueness and normalization, D4: Collection cascade behavior, D6: Export record schema (v1 frozen contract), D7: `python-frontmatter` — runtime vs dev dependency, Key Design Decisions (Resolved)

### Community 297 - "M012 HOTFIX — XDTGraphSidecar : carousels Instagram mal détectés"
Cohesion: 0.29
Nodes (6): Bug connu post-fix (hors scope), Fix, M012 HOTFIX — XDTGraphSidecar : carousels Instagram mal détectés, Root cause, Symptôme observé, Validation réelle

### Community 298 - "Phase M012/S03: MCP output enrichi — Discussion Log"
Cohesion: 0.29
Nodes (6): Claude's Discretion, Deferred Ideas, Hint vidscope_get_frame_texts, ocr_preview absent vs null, Phase M012/S03: MCP output enrichi — Discussion Log, Périmètre engagement

### Community 299 - "GSD State"
Cohesion: 0.29
Nodes (6): Blockers, GSD State, Milestone Registry, Next Action, Performance Metrics, Recent Decisions

### Community 301 - "generate_fixtures.py"
Cohesion: 0.48
Nodes (4): generate_blank_jpg(), generate_text_jpg(), main(), _require_pil()

### Community 304 - "Troubleshooting"
Cohesion: 0.33
Nodes (6): "cookies missing or expired" during `vidscope add`, Cookies work in `vidscope cookies test` but `vidscope add` still fails, "rate limit" / 429 errors, Troubleshooting, `vidscope cookies test` says `auth_required` but I just exported fresh cookies, `vidscope cookies test` says `not_found` for the default URL

### Community 305 - "S07 UAT — Cookie-based authentication for Instagram"
Cohesion: 0.33
Nodes (5): Manual checks (no cookies needed), Manual checks (with real Instagram cookies — if you have them), Quality gates, S07: Cookie-based authentication for Instagram (and other gated content) — UAT, S07 UAT — Cookie-based authentication for Instagram

### Community 306 - "UAT — M004/S01: LLM adapter foundation + Groq"
Cohesion: 0.33
Nodes (5): Live smoke test (requires real API key, optional), Manual smoke test (no API key required), Quality gates, S01: LLM adapter foundation: shared base + first concrete provider (Groq) — UAT, UAT — M004/S01: LLM adapter foundation + Groq

### Community 307 - "UAT — M004/S02: 4 remaining LLM providers"
Cohesion: 0.33
Nodes (5): Live smoke test (requires real API key — pick whichever you have), Manual smoke test (no API keys required), Quality gates, S02: Remaining 4 LLM providers (NVIDIA Build, OpenRouter, OpenAI, Anthropic) — UAT, UAT — M004/S02: 4 remaining LLM providers

### Community 308 - "UAT — M005/S02: Cookies probe + CookieAuthError + remediation"
Cohesion: 0.33
Nodes (5): Manual smoke test (no real network, no real cookies), Quality gates, S02: Cookies probe + typed CookieAuthError + better error remediation — UAT, UAT — M005/S02: Cookies probe + CookieAuthError + remediation, Verify the typed error path (no real network)

### Community 309 - "verify-m011.sh"
Cohesion: 0.53
Nodes (5): fail(), pass(), section(), verify-m011.sh script, VIDSCOPE_DB

### Community 316 - "S01 UAT — Project socle, data layer, CLI skeleton"
Cohesion: 0.40
Nodes (4): Manual checks, S01: Project socle, data layer and CLI skeleton — UAT, S01 UAT — Project socle, data layer, CLI skeleton, Success criteria from the slice plan

### Community 317 - "T01: Installed uv toolchain, pinned Python 3.13, declared runtime + dev deps with compatible-release specifiers, and committed uv.lock."
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: Installed uv toolchain, pinned Python 3.13, declared runtime + dev deps with compatible-release specifiers, and committed uv.lock., Verification

### Community 318 - "T03: Build pure-Python domain layer (entities, value objects, typed errors)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: Build pure-Python domain layer (entities, value objects, typed errors), Verification

### Community 319 - "T04: Define ports layer (Protocols only, imports domain only)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: Define ports layer (Protocols only, imports domain only), Verification

### Community 320 - "T06: SQLite adapters: schema + FTS5 + repositories + UnitOfWork + LocalMediaStorage"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T06: SQLite adapters: schema + FTS5 + repositories + UnitOfWork + LocalMediaStorage, Verification

### Community 321 - "T07: Pipeline + application contracts: PipelineRunner + IngestVideoUseCase + GetStatusUseCase"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T07: Pipeline + application contracts: PipelineRunner + IngestVideoUseCase + GetStatusUseCase, Verification

### Community 322 - "T08: CLI as a package: Typer app + one file per command + doctor"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T08: CLI as a package: Typer app + one file per command + doctor, Verification

### Community 323 - "T09: Quality gates: pytest + ruff + mypy strict + import-linter architecture test"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T09: Quality gates: pytest + ruff + mypy strict + import-linter architecture test, Verification

### Community 324 - "T10: End-to-end socle verification script on the layered architecture"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T10: End-to-end socle verification script on the layered architecture, Verification

### Community 325 - "S02 UAT — Ingestion brick (yt-dlp) for YouTube / TikTok / Instagram"
Cohesion: 0.40
Nodes (4): Manual checks, S02: Ingestion brick (yt-dlp) for Instagram, TikTok and YouTube — UAT, S02 UAT — Ingestion brick (yt-dlp) for YouTube / TikTok / Instagram, Success criteria from the slice plan

### Community 326 - "T01: YtdlpDownloader adapter: wrap yt_dlp.YoutubeDL behind the Downloader port"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: YtdlpDownloader adapter: wrap yt_dlp.YoutubeDL behind the Downloader port, Verification

### Community 327 - "T02: Platform URL detection helper"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: Platform URL detection helper, Verification

### Community 328 - "T03: IngestStage implementation: orchestrate Downloader + MediaStorage + VideoRepository"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: IngestStage implementation: orchestrate Downloader + MediaStorage + VideoRepository, Verification

### Community 329 - "T04: Container wiring + real IngestVideoUseCase"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: Container wiring + real IngestVideoUseCase, Verification

### Community 330 - "T05: CLI add command: display real ingest result"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T05: CLI add command: display real ingest result, Verification

### Community 331 - "T06: Integration tests: real yt-dlp against live public URLs (marked, skipped by default)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T06: Integration tests: real yt-dlp against live public URLs (marked, skipped by default), Verification

### Community 332 - "T07: verify-s02.sh: end-to-end ingest verification script"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T07: verify-s02.sh: end-to-end ingest verification script, Verification

### Community 333 - "S03 UAT — Transcription brick"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S03: Transcription brick (faster-whisper) — UAT, S03 UAT — Transcription brick

### Community 334 - "T01: Config: VIDSCOPE_WHISPER_MODEL env var + Config.whisper_model field"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: Config: VIDSCOPE_WHISPER_MODEL env var + Config.whisper_model field, Verification

### Community 335 - "T02: FasterWhisperTranscriber adapter behind the Transcriber port"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: FasterWhisperTranscriber adapter behind the Transcriber port, Verification

### Community 336 - "T03: TranscribeStage implementing the Stage protocol"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: TranscribeStage implementing the Stage protocol, Verification

### Community 337 - "T04: Container wiring: instantiate Transcriber + TranscribeStage"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: Container wiring: instantiate Transcriber + TranscribeStage, Verification

### Community 338 - "T05: Integration tests: real transcription against downloaded media"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T05: Integration tests: real transcription against downloaded media, Verification

### Community 339 - "T06: verify-s03.sh end-to-end script"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T06: verify-s03.sh end-to-end script, Verification

### Community 340 - "S04 UAT — Frame extraction"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S04: Frame extraction brick (ffmpeg) — UAT, S04 UAT — Frame extraction

### Community 341 - "T01: FfmpegFrameExtractor adapter shelling out to ffmpeg"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: FfmpegFrameExtractor adapter shelling out to ffmpeg, Verification

### Community 342 - "T02: FramesStage implementing the Stage protocol"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: FramesStage implementing the Stage protocol, Verification

### Community 343 - "T03: Container wiring + CLI test stub for ffmpeg"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: Container wiring + CLI test stub for ffmpeg, Verification

### Community 344 - "T04: Live integration test extension + verify-s04.sh"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: Live integration test extension + verify-s04.sh, Verification

### Community 345 - "S05 UAT — Heuristic analyzer"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S05: Heuristic analyzer with pluggable provider interface — UAT, S05 UAT — Heuristic analyzer

### Community 346 - "T01: HeuristicAnalyzer adapter (pure Python, zero deps)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: HeuristicAnalyzer adapter (pure Python, zero deps), Verification

### Community 347 - "T02: StubAnalyzer + analyzer registry to prove the pluggable seam (R010)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: StubAnalyzer + analyzer registry to prove the pluggable seam (R010), Verification

### Community 348 - "T03: AnalyzeStage implementing the Stage protocol"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: AnalyzeStage implementing the Stage protocol, Verification

### Community 349 - "T04: Container wiring + integration test extension + verify-s05.sh"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: Container wiring + integration test extension + verify-s05.sh, Verification

### Community 350 - "S06 UAT — End-to-end wiring + FTS5 search"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S06: End-to-end wiring, FTS5 index, search and status commands — UAT, S06 UAT — End-to-end wiring + FTS5 search

### Community 351 - "T01: IndexStage implementing the Stage protocol"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: IndexStage implementing the Stage protocol, Verification

### Community 352 - "T02: Container wiring for the 5th stage + CLI test extension"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: Container wiring for the 5th stage + CLI test extension, Verification

### Community 353 - "T03: End-to-end live integration test for the full 5-stage pipeline + search hit"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: End-to-end live integration test for the full 5-stage pipeline + search hit, Verification

### Community 354 - "T04: CLI smoke verification: add → status → list → show → search end-to-end"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: CLI smoke verification: add → status → list → show → search end-to-end, Verification

### Community 355 - "T05: verify-m001.sh — final milestone-level verification script"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T05: verify-m001.sh — final milestone-level verification script, Verification

### Community 356 - "T01: Config: VIDSCOPE_COOKIES_FILE env var + Config.cookies_file field"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: Config: VIDSCOPE_COOKIES_FILE env var + Config.cookies_file field, Verification

### Community 357 - "T02: YtdlpDownloader: optional cookies_file parameter with init-time validation"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: YtdlpDownloader: optional cookies_file parameter with init-time validation, Verification

### Community 358 - "T03: Container wiring: pass config.cookies_file to YtdlpDownloader"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: Container wiring: pass config.cookies_file to YtdlpDownloader, Verification

### Community 359 - "T04: CLI doctor: third check for cookies file presence"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: CLI doctor: third check for cookies file presence, Verification

### Community 360 - "T05: Integration test: Instagram with cookies (xfail when no cookies, pass when present)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T05: Integration test: Instagram with cookies (xfail when no cookies, pass when present), Verification

### Community 361 - "T06: Documentation: docs/cookies.md"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T06: Documentation: docs/cookies.md, Verification

### Community 362 - "T07: verify-s07.sh: end-to-end S07 verification with optional Instagram live test"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T07: verify-s07.sh: end-to-end S07 verification with optional Instagram live test, Verification

### Community 363 - "S01 UAT — MCP server foundation"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S01: MCP server foundation with 5 read-only tools — UAT, S01 UAT — MCP server foundation

### Community 364 - "T01: Install mcp SDK + validate import"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: Install mcp SDK + validate import, Verification

### Community 365 - "T02: MCP server package with 5 read-only tool handlers"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: MCP server package with 5 read-only tool handlers, Verification

### Community 366 - "T03: CLI mcp serve subcommand + doctor mcp check"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: CLI mcp serve subcommand + doctor mcp check, Verification

### Community 367 - "T04: import-linter mcp layer contract"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T04: import-linter mcp layer contract, Verification

### Community 368 - "T05: Subprocess integration test: spawn MCP server + JSON-RPC tools/list round-trip"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T05: Subprocess integration test: spawn MCP server + JSON-RPC tools/list round-trip, Verification

### Community 369 - "S02 UAT — Suggestion engine"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S02: Related-video suggestion engine + suggest tool + CLI suggest — UAT, S02 UAT — Suggestion engine

### Community 370 - "T01: SuggestRelatedUseCase with Jaccard keyword overlap"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: SuggestRelatedUseCase with Jaccard keyword overlap, Verification

### Community 371 - "T02: `vidscope suggest <id>` CLI command"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: `vidscope suggest <id>` CLI command, Verification

### Community 372 - "S03 UAT — M002 closure"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S03: Documentation, verify-m002.sh, and milestone closure — UAT, S03 UAT — M002 closure

### Community 373 - "T01: docs/mcp.md user-facing guide"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: docs/mcp.md user-facing guide, Verification

### Community 374 - "T02: scripts/verify-m002.sh milestone gate"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: scripts/verify-m002.sh milestone gate, Verification

### Community 375 - "S01 UAT — Watchlist persistence foundation"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S01 UAT — Watchlist persistence foundation, S01: Watchlist schema + WatchAccountRepository + channel listing — UAT

### Community 376 - "T01: Domain entities + ports for watched accounts and refreshes"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: Domain entities + ports for watched accounts and refreshes, Verification

### Community 377 - "T02: SQLite schema + repositories for watched_accounts + watch_refreshes"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: SQLite schema + repositories for watched_accounts + watch_refreshes, Verification

### Community 378 - "T03: YtdlpDownloader.list_channel_videos implementation"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: YtdlpDownloader.list_channel_videos implementation, Verification

### Community 379 - "S02 UAT"
Cohesion: 0.40
Nodes (4): Manual checks, Quality gates, S02 UAT, S02: WatchRefreshUseCase + vidscope watch CLI sub-application — UAT

### Community 380 - "T01: 4 watchlist use cases (add, list, remove, refresh)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: 4 watchlist use cases (add, list, remove, refresh), Verification

### Community 381 - "T02: vidscope watch CLI sub-application"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: vidscope watch CLI sub-application, Verification

### Community 382 - "T01: docs/watchlist.md and verify-m003.sh + milestone closure"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: docs/watchlist.md and verify-m003.sh + milestone closure, Verification

### Community 383 - "T01: Shared LLM base: prompt + JSON parser + retry helper"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: Shared LLM base: prompt + JSON parser + retry helper, Verification

### Community 384 - "T02: GroqAnalyzer concrete adapter"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: GroqAnalyzer concrete adapter, Verification

### Community 385 - "T03: Wire Groq into analyzer_registry + container + import-linter contract"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: Wire Groq into analyzer_registry + container + import-linter contract, Verification

### Community 386 - "T01: NvidiaBuildAnalyzer + OpenRouterAnalyzer + OpenAIAnalyzer (OpenAI-compatible providers)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: NvidiaBuildAnalyzer + OpenRouterAnalyzer + OpenAIAnalyzer (OpenAI-compatible providers), Verification

### Community 387 - "T02: AnthropicAnalyzer (native /v1/messages format)"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: AnthropicAnalyzer (native /v1/messages format), Verification

### Community 388 - "UAT — M005/S01: Cookies validation + status + clear"
Cohesion: 0.40
Nodes (4): Manual smoke test (no real network needed), Quality gates, S01: Cookies file validation + status + clear (read-only + simple writes) — UAT, UAT — M005/S01: Cookies validation + status + clear

### Community 389 - "T01: validate_cookies_file helper + tests"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T01: validate_cookies_file helper + tests, Verification

### Community 390 - "T02: 3 use cases: Set/GetStatus/Clear cookies"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T02: 3 use cases: Set/GetStatus/Clear cookies, Verification

### Community 391 - "T03: vidscope cookies CLI sub-application + register in app.py"
Cohesion: 0.40
Nodes (4): Expected Output, Inputs, T03: vidscope cookies CLI sub-application + register in app.py, Verification

### Community 392 - "RapidOcrEngine.extract_text"
Cohesion: 0.40
Nodes (5): HaarcascadeFaceCounter.count_faces(), Graceful degradation (returns 0 when unavailable), OcrLine port type, RapidOcrEngine.extract_text(), Graceful degradation (returns [] when unavailable)

### Community 403 - "Step 1 — Export cookies from your browser"
Cohesion: 0.50
Nodes (4): Chrome / Edge / Brave, Firefox, Multi-site cookies in one file, Step 1 — Export cookies from your browser

### Community 404 - "M001: M001: Pipeline ponctuel end-to-end"
Cohesion: 0.50
Nodes (3): M001: M001: Pipeline ponctuel end-to-end, Slice Overview, Vision

### Community 405 - "S01 Replan"
Cohesion: 0.50
Nodes (3): Blocker Description, S01 Replan, What Changed

### Community 406 - "M003: Account monitoring and scheduled refresh"
Cohesion: 0.50
Nodes (3): M003: Account monitoring and scheduled refresh, Slice Overview, Vision

### Community 407 - "M005: Cookies UX improvements"
Cohesion: 0.50
Nodes (3): M005: Cookies UX improvements, Slice Overview, Vision

### Community 408 - "verify-m001.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-m001.sh script, VIDSCOPE_DATA_DIR

### Community 409 - "verify-m002.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-m002.sh script, VIDSCOPE_DATA_DIR

### Community 410 - "verify-m003.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-m003.sh script, VIDSCOPE_DATA_DIR

### Community 411 - "verify-m004.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-m004.sh script, VIDSCOPE_DATA_DIR

### Community 412 - "verify-m005.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-m005.sh script, VIDSCOPE_DATA_DIR

### Community 413 - "verify-s01.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-s01.sh script, VIDSCOPE_DATA_DIR

### Community 414 - "verify-s02.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-s02.sh script, VIDSCOPE_DATA_DIR

### Community 415 - "verify-s03.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-s03.sh script, VIDSCOPE_DATA_DIR

### Community 416 - "verify-s04.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-s04.sh script, VIDSCOPE_DATA_DIR

### Community 417 - "verify-s05.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-s05.sh script, VIDSCOPE_DATA_DIR

### Community 418 - "verify-s07.sh"
Cohesion: 0.67
Nodes (3): run_step(), verify-s07.sh script, VIDSCOPE_DATA_DIR

## Knowledge Gaps
- **71 isolated node(s):** `vidscope`, `VIDSCOPE_DATA_DIR`, `VIDSCOPE_DATA_DIR`, `VIDSCOPE_DATA_DIR`, `VIDSCOPE_DATA_DIR` (+66 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 3407 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **141 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `VideoId NewType` connect `VideoId NewType` to `pytest`, `DomainError Base Exception`, `Platform Enum`, `Video Entity`, `Tag Entity`, `SearchLibraryUseCase`, `TagVideoUseCase`, `ShowVideoUseCase`, `acquire_container`, `test_frame_extractor.py`, `Container`, `test_visual_intelligence.py`, `test_refresh_stats.py`, `VideoTracking Entity`, `_FakeCollectionRepo`, `AnalyzeStage`, `CollectionRepositorySQLite`, `vidscope/ports/__init__.py`, `VideoStatsRepositorySQLite`, `FrameText Entity`, `vidscope_suggest_related`, `ytdlp/downloader.py`, `refresh_stats_command`, `Mention Entity`, `_seed_video`, `SuggestRelatedUseCase`, `vidscope/application/__init__.py`, `TranscribeStage`, `Transcript Entity`, `LinkRepositorySQLite`, `AnalysisRepositorySQLite`, `show_video.py`, `_seed_video`, `TestVideoStats`, `FramesStage`, `MentionRepositorySQLite`, `.update_status`, `_make_uow_factory`, `IngestVideoUseCase`, `TagRepositorySQLite`, `HashtagRepositorySQLite`, `VideoTrackingRepositorySQLite`, `_extract_mentions`, `ListTagsUseCase`, `TestPortSignatures`, `explain.py`, `Frame Entity`, `MetadataExtractStage`, `FasterWhisperTranscriber`, `transcriber.py`, `IndexStage`, `PlatformId NewType`, `ExportLibraryUseCase`, `FfmpegFrameExtractor`, `IndexingError Exception`, `SetVideoTrackingUseCase`, `test_frame_texts_tool.py`, `What Was Built`, `VideoStats Entity`, `vidscope/domain/__init__.py`?**
  _High betweenness centrality (0.128) - this node is a cross-community bridge._
- **Are the 22 inferred relationships involving `VideoId NewType` (e.g. with `main()` and `Analysis Entity`) actually correct?**
  _`VideoId NewType` has 22 INFERRED edges - model-reasoned connections that need verification._
- **What connects `vidscope`, `VIDSCOPE_DATA_DIR`, `VIDSCOPE_DATA_DIR` to the rest of the system?**
  _71 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `VideoId NewType` be split into smaller, more focused modules?**
  _Cohesion score 0.025757575757575757 - nodes in this community are weakly interconnected._
- **Why does `SqliteUnitOfWork` connect `SqliteUnitOfWork` to `VideoId NewType`, `pytest`, `DomainError Base Exception`, `Platform Enum`, `Video Entity`, `acquire_container`, `T06: Built every SQLite adapter (schema, 5 repositories, UnitOfWork, FTS5 SearchIndex) plus LocalMediaStorage with path-traversal protection — 52 adapter tests, 155 total green.`, `AnalyzeStage`, `CollectionRepositorySQLite`, `vidscope/ports/__init__.py`, `_sample_creator`, `IngestStage`, `VideoStatsRepositorySQLite`, `FrameText Entity`, `build_container`, `_seed_video`, `SuggestRelatedUseCase`, `build_engine`, `StorageError Exception`, `TranscribeStage`, `Transcript Entity`, `LinkRepositorySQLite`, `test_runner.py`, `AnalysisRepositorySQLite`, `_seed_video`, `uow_factory`, `FramesStage`, `MentionRepositorySQLite`, `IngestVideoUseCase`, `TagRepositorySQLite`, `HashtagRepositorySQLite`, `VideoTrackingRepositorySQLite`, `GetStatusUseCase`, `.test_collection_facet`, `WatchRefresh Entity`, `IndexStage`, `M011 : Rapport de revue de code`, `ExportLibraryUseCase`, `IndexingError Exception`, `.test_is_satisfied_after_full_execution`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 91 inferred relationships involving `SqliteUnitOfWork` (e.g. with `What Happened` and `Deviations`) actually correct?**
  _`SqliteUnitOfWork` has 91 INFERRED edges - model-reasoned connections that need verification._
- **Should `pytest` be split into smaller, more focused modules?**
  _Cohesion score 0.030358504958047292 - nodes in this community are weakly interconnected._