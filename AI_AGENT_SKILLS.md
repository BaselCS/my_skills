# AI Agent Skills Index & Operational Reference

Fast lookup index for all 117+ AI agent skills. To mount skills into any target project, run `python3 /home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/project`.

---

## 1. Flutter & Dart Production Skills
| ID | Path | Triggers | Summary |
|---|---|---|---|
| `flutter-expert` | `frameworks/flutter/core/flutter-expert` | `flutter` | Flutter 3+ architecture, widget lifecycles, RenderObject performance |
| `flutter-use-dio` | `frameworks/flutter/networking/flutter-use-dio` | `dio` | Dio HTTP client with 401 token refresh queue & Result mapping |
| `flutter-state-stacked-mvvm` | `frameworks/flutter/state_management/flutter-state-stacked-mvvm` | `stacked`, `stacked_services` | Stacked MVVM architecture, `@StackedApp`, `BaseViewModel`, reactive views |
| `flutter-state-bloc` | `frameworks/flutter/state_management/flutter-state-bloc` | `flutter_bloc`, `bloc` | Unidirectional BLoC events/states, concurrency transformers, UI isolation |
| `flutter-storage-drift` | `frameworks/flutter/storage/flutter-storage-drift` | `drift`, `sqlite3_flutter_libs` | Background isolate SQLite persistence, schema migrations (`onUpgrade`) |
| `flutter-storage-objectbox` | `frameworks/flutter/storage/flutter-storage-objectbox` | `objectbox` | Ultra-fast NoSQL/ACID object database with O(1) index queries |
| `flutter-apply-architecture-best-practices` | `frameworks/flutter/core/flutter-apply-architecture-best-practices` | `flutter` | Clean architecture boundaries, domain/data layer separation |
| `flutter-build-responsive-layout` | `frameworks/flutter/core/flutter-build-responsive-layout` | `flutter` | Adaptive multi-platform layouts (Mobile/Tablet/Web) & breakpoints |
| `flutter-fix-layout-issues` | `frameworks/flutter/core/flutter-fix-layout-issues` | `flutter` | Resolving `RenderFlex overflowed` & box constraint errors |
| `flutter-setup-declarative-routing` | `frameworks/flutter/routing/flutter-setup-declarative-routing` | `go_router` | Deep linking, nested routes, and route guards via GoRouter |
| `flutter-setup-localization` | `frameworks/flutter/core/flutter-setup-localization` | `flutter` | ARB translations, dynamic locale switching, RTL support |
| `flutter-implement-json-serialization` | `frameworks/flutter/serialization/flutter-implement-json-serialization` | `freezed`, `json_serializable` | Type-safe JSON serialization & immutable data models |
| `flutter-add-widget-test` | `frameworks/flutter/testing/flutter-add-widget-test` | `flutter` | Widget testing via `WidgetTester` & pump cycles |
| `flutter-add-integration-test` | `frameworks/flutter/testing/flutter-add-integration-test` | `flutter` | End-to-end integration test flows on emulators/devices |
| `dart-proficient` | `frameworks/dart/core/dart-proficient` | `dart` | Modern Dart 3 (records, pattern matching, class modifiers, isolates) |
| `dart-use-pattern-matching` | `frameworks/dart/core/dart-use-pattern-matching` | `dart` | Pattern matching & exhaustive switch expressions |
| `dart-use-ffigen` | `frameworks/dart/ffi/dart-use-ffigen` | `ffigen` | Automated C-header parsing & type-safe Dart FFI binding generation |
| `dart-setup-ffi-assets` | `frameworks/dart/ffi/dart-setup-ffi-assets` | `dart` | Multi-platform native binary compilation hooks (`.so`, `.dylib`, `.dll`) |
| `dart-build-cli-app` | `frameworks/dart/cli/dart-build-cli-app` | `args` | High-performance CLI tools in pure Dart with stdin/stdout streams |

---

## 2. Python, Computer Vision & Edge AI
| ID | Path | Triggers | Summary |
|---|---|---|---|
| `tensorrt-yolo-inference` | `frameworks/python/computer_vision/tensorrt-yolo-inference` | `tensorrt`, `ultralytics` | GPU YOLO inference with pinned memory, async CUDA streams, and FP16 |
| `opencv-video-pipeline` | `frameworks/python/computer_vision/opencv-video-pipeline` | `opencv-python`, `numpy` | Multi-threaded async video frame capture & queue buffering |
| `fastapi-core` | `frameworks/python/fastapi/fastapi-core` | `fastapi`, `uvicorn` | Asynchronous REST APIs, dependency injection, Pydantic validation |
| `fastapi-docker-containerization` | `frameworks/python/fastapi/fastapi-docker-containerization` | `docker`, `fastapi` | Multi-stage non-root Dockerfile, layer caching, and health checks |
| `building-pydantic-ai-agents` | `frameworks/python/pydantic_ai/building-pydantic-ai-agents` | `pydantic_ai` | Structured Python AI agents with type-safe tool dependencies |
| `pydantic-ai-harness` | `frameworks/python/pydantic_ai/pydantic-ai-harness` | `pydantic_ai` | Automated test harness & evaluation scoring for LLM agent reasoning |
| `logfire-instrumentation` | `frameworks/python/logfire/logfire-instrumentation` | `logfire` | OpenTelemetry tracing and LLM span observability via Pydantic Logfire |

---

## 3. Gemini Multimodal & Live APIs
| ID | Path | Triggers | Summary |
|---|---|---|---|
| `gemini-interactions-api` | `frameworks/gemini_ai/apis/gemini-interactions-api` | `google-genai` | Multi-turn chat, structured output, background tasks, tool calls |
| `gemini-live-api-dev` | `frameworks/gemini_ai/apis/gemini-live-api-dev` | `google-genai` | Real-time WebSocket bidirectional audio/video streaming & VAD |
| `gemini-omni-flash-api` | `frameworks/gemini_ai/apis/gemini-omni-flash-api` | `google-genai` | Generative video editing, text-to-video, and image animations |
| `google-antigravity-sdk` | `frameworks/gemini_ai/apis/google-antigravity-sdk` | `antigravity` | Native Google Antigravity autonomous agent orchestration |

---

## 4. Multi-Agent Swarms & Cognitive Memory
| ID | Path | Triggers | Summary |
|---|---|---|---|
| `swarm-orchestration` | `global/agents_swarm/swarm-orchestration` | `swarm`, `mesh` | Multi-agent swarms, hierarchical/mesh topologies, SPARC lifecycles |
| `agent-memory-store` | `global/cognitive_memory/agent-memory-store` | `agentdb`, `memory` | Semantic vector search, episodic memory, self-learning loops |
| `reasoningbank-intelligence` | `global/cognitive_memory/reasoningbank-intelligence` | `reasoning` | Heuristic banks & multi-step chain-of-thought optimization |

---

## 5. Token Efficiency & Quality Assurance
| ID | Path | Triggers | Summary |
|---|---|---|---|
| `cavecrew` | `global/token_efficiency/cavecrew` | `subagent` | Spawns compressed subagents to cut main context usage ~60% |
| `caveman` | `global/token_efficiency/caveman` | `caveman` | Ultra-compressed communication (-65% output tokens) |
| `caveman-compress` | `global/token_efficiency/caveman-compress` | `compress` | Compresses Markdown memory/doc files into dense format |
| `caveman-review` | `global/token_efficiency/caveman-review` | `review` | Terse single-line code review comments for PRs |
| `diagnose-crash` | `global/quality_and_dev/diagnose-crash` | `crash` | Stack trace triage, core dump inspection, and root-cause analysis |
| `verification-quality` | `global/quality_and_dev/verification-quality` | `verification` | Truth-scoring & automated rollback quality gates |
| `generative_ui` | `global/quality_and_dev/generative_ui` | `widget` | Inline interactive HTML widget rendering in chat |
| `arabic-rtl` | `global/localization/arabic-rtl` | `arabic`, `rtl` | Arabic typography, RTL layout flipping, and logical CSS properties |

---

## 6. Databases & Infrastructure
| ID | Path | Triggers | Summary |
|---|---|---|---|
| `postgres-best-practices` | `databases/postgres/postgres-best-practices` | `postgres` | B-Tree/GIN indexing, parameterized queries, connection pooling |
| `supabase` | `databases/supabase` | `supabase` | Supabase Auth, Row Level Security (RLS), Edge Functions |
| `redis-core` | `databases/redis/redis-core` | `redis` | In-memory caching, pub/sub messaging, clustering |
| `redis-semantic-cache` | `databases/redis/redis-semantic-cache` | `redis` | Vector search & LLM semantic response caching |
