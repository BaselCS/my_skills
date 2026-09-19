# AI Agent Skills Reference Catalog

A comprehensive master index of all production-ready AI Agent Skills available in the repository, organized by domain with trigger conditions, when to use, and technical descriptions.

---

## 1. Flutter & Dart Production Skills

| Skill ID | When to Use | Description |
| :--- | :--- | :--- |
| [**flutter-expert**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-expert) | When building full-scale Flutter applications requiring clean architecture and optimal frame rates | Core directives for Flutter 3+ widget lifecycles, RenderObject performance, responsive layouts, and clean separation of concerns. |
| [**flutter-use-dio**](file:///home/basel/Work/my_skills/frameworks/flutter/networking/flutter-use-dio) | When communicating with REST APIs requiring automated 401 token refresh, retry logic, and request logging | Production Dio HTTP client with `QueuedInterceptor` token locking, retry policies, and Dart 3 `sealed class Result<T, E>` mappings. |
| [**flutter-state-stacked-mvvm**](file:///home/basel/Work/my_skills/frameworks/flutter/state_management/flutter-state-stacked-mvvm) | When structuring Flutter apps using MVVM architecture with strict View-ViewModel isolation | Stacked MVVM implementation with `@StackedApp` locator registration, `BaseViewModel` with `rebuildUi()`, and reactive views. |
| [**flutter-state-bloc**](file:///home/basel/Work/my_skills/frameworks/flutter/state_management/flutter-state-bloc) | When managing complex unidirectional state flows via reactive events and streams | BLoC pattern using Dart 3 sealed event/state hierarchies, concurrency transformers (`droppable`, `restartable`), and UI rebuild separation. |
| [**flutter-storage-drift**](file:///home/basel/Work/my_skills/frameworks/flutter/storage/flutter-storage-drift) | When implementing offline-first relational databases running off the main UI isolate | Drift (SQLite) setup with `NativeDatabase.createInBackground`, reactive query streams (`watch()`), and explicit `MigrationStrategy`. |
| [**flutter-storage-objectbox**](file:///home/basel/Work/my_skills/frameworks/flutter/storage/flutter-storage-objectbox) | When requiring high-throughput, ultra-fast NoSQL/ACID object persistence with O(1) index queries | ObjectBox embedded database setup with entity schemas, index decorators, and reactive box queries. |
| [**flutter-apply-architecture-best-practices**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-apply-architecture-best-practices) | When organizing Flutter project structure and establishing Clean Architecture boundaries | Architectural blueprints separating presentation, domain, and data layers with dependency inversion. |
| [**flutter-build-responsive-layout**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-build-responsive-layout) | When designing multi-platform adaptive layouts for Mobile, Tablet, and Web | Responsive layout techniques utilizing `LayoutBuilder`, `MediaQuery`, responsive grid slivers, and adaptive breakpoints. |
| [**flutter-fix-layout-issues**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-fix-layout-issues) | When diagnosing and resolving `RenderFlex overflowed` or unbounded height errors | Diagnosis and fixes for box constraints, intrinsic sizing, flexible widgets, and layout tree overflows. |
| [**flutter-setup-declarative-routing**](file:///home/basel/Work/my_skills/frameworks/flutter/routing/flutter-setup-declarative-routing) | When configuring deep linking, nested navigation, and authentication route guards via GoRouter | Declarative routing configuration with sub-routes, route guards, error screens, and typed parameters. |
| [**flutter-setup-localization**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-setup-localization) | When supporting multiple languages, RTL directionality, and ARB translation files | Internationalization setup with `flutter_localizations`, ARB generation, and dynamic locale switching. |
| [**flutter-implement-json-serialization**](file:///home/basel/Work/my_skills/frameworks/flutter/serialization/flutter-implement-json-serialization) | When serializing/deserializing JSON data to immutable Dart model classes | Type-safe JSON serialization using `json_serializable` and `freezed` with custom converters. |
| [**flutter-add-widget-test**](file:///home/basel/Work/my_skills/frameworks/flutter/testing/flutter-add-widget-test) | When writing isolated unit tests for UI widgets and user interaction simulation | Widget testing using `WidgetTester`, pump cycles, finder matchers, and accessibility assertions. |
| [**flutter-add-integration-test**](file:///home/basel/Work/my_skills/frameworks/flutter/testing/flutter-add-integration-test) | When verifying end-to-end user flows on emulators or real hardware devices | Integration testing suite using `integration_test` to execute full scenario automation. |
| [**dart-proficient**](file:///home/basel/Work/my_skills/frameworks/dart/core/dart-proficient) | When writing modern Dart 3+ idioms, sealed hierarchies, records, and isolates | Language mastery over Dart 3 records, pattern matching, class modifiers (`sealed`, `base`), and sound null safety. |
| [**dart-use-pattern-matching**](file:///home/basel/Work/my_skills/frameworks/dart/core/dart-use-pattern-matching) | When destructuring complex data structures and writing exhaustive switch expressions | Advanced pattern matching techniques across tuples, maps, lists, and object properties. |
| [**dart-use-ffigen**](file:///home/basel/Work/my_skills/frameworks/dart/ffi/dart-use-ffigen) | When binding C/C++ native shared libraries to Dart applications | Automated FFI C-header parsing and type-safe Dart binding generation via `package:ffigen`. |
| [**dart-setup-ffi-assets**](file:///home/basel/Work/my_skills/frameworks/dart/ffi/dart-setup-ffi-assets) | When bundling compiled native binaries (`.so`, `.dylib`, `.dll`) across platforms | Configuration of native asset compilation hooks for multi-platform binary loading. |
| [**dart-build-cli-app**](file:///home/basel/Work/my_skills/frameworks/dart/cli/dart-build-cli-app) | When authoring high-performance command-line utilities in pure Dart | CLI application development using `args`, stdout progress bars, exit codes, and interactive input streams. |

---

## 2. Python, Computer Vision & Edge AI

| Skill ID | When to Use | Description |
| :--- | :--- | :--- |
| [**tensorrt-yolo-inference**](file:///home/basel/Work/my_skills/frameworks/python/computer_vision/tensorrt-yolo-inference) | When deploying real-time YOLO object detection with ultra-low latency on NVIDIA GPUs | High-throughput TensorRT engine pipeline with page-locked host memory allocation, async CUDA streams, and FP16 inference. |
| [**opencv-video-pipeline**](file:///home/basel/Work/my_skills/frameworks/python/computer_vision/opencv-video-pipeline) | When ingesting high-framerate camera or RTSP streams without frame dropping | Decoupled multi-threaded video frame capture with queue management and real-time buffering. |
| [**fastapi-core**](file:///home/basel/Work/my_skills/frameworks/python/fastapi/fastapi-core) | When building asynchronous, high-performance REST APIs in Python | FastAPI application architecture with dependency injection, lifespan handlers, Pydantic validation, and route modularization. |
| [**fastapi-docker-containerization**](file:///home/basel/Work/my_skills/frameworks/python/fastapi/fastapi-docker-containerization) | When containerizing Python APIs for secure, multi-worker production deployments | Production multi-stage `Dockerfile` with unprivileged non-root user execution, layer caching, and health checks. |
| [**building-pydantic-ai-agents**](file:///home/basel/Work/my_skills/frameworks/python/pydantic_ai/building-pydantic-ai-agents) | When designing type-safe autonomous agents with tool-calling in Python | PydanticAI agent construction with structured tool dependencies, system prompt templates, and output validation. |
| [**pydantic-ai-harness**](file:///home/basel/Work/my_skills/frameworks/python/pydantic_ai/pydantic-ai-harness) | When benchmarking, evaluating, and tracking agent execution quality | Automated test harness and evaluation pipeline to score LLM agent reasoning traces and tool calls. |
| [**logfire-instrumentation**](file:///home/basel/Work/my_skills/frameworks/python/logfire/logfire-instrumentation) | When adding full OpenTelemetry observability and LLM trace spans to Python apps | End-to-end tracing and performance metrics collection using Pydantic Logfire. |

---

## 3. Gemini Multimodal & Live Agent APIs

| Skill ID | When to Use | Description |
| :--- | :--- | :--- |
| [**gemini-interactions-api**](file:///home/basel/Work/my_skills/frameworks/gemini_ai/apis/gemini-interactions-api) | When calling Gemini models for structured text, multimodal reasoning, and background tasks | The recommended Interactions API for Gemini models covering multi-turn chat, tool calling, and structured outputs. |
| [**gemini-live-api-dev**](file:///home/basel/Work/my_skills/frameworks/gemini_ai/apis/gemini-live-api-dev) | When building real-time, bidirectional voice and video streaming interactions | WebSocket-based low-latency audio/video streaming with Voice Activity Detection (VAD) and ephemeral authentication. |
| [**gemini-omni-flash-api**](file:///home/basel/Work/my_skills/frameworks/gemini_ai/apis/gemini-omni-flash-api) | When performing generative video editing, text-to-video, and image animations | Video synthesis, frame interpolation, and editing workflows via the `gemini-omni-flash-preview` model. |
| [**google-antigravity-sdk**](file:///home/basel/Work/my_skills/frameworks/gemini_ai/apis/google-antigravity-sdk) | When developing autonomous agents using the Google Antigravity SDK | Design and orchestration of single and multi-agent workflows using native Google AGY primitives. |

---

## 4. Multi-Agent Swarms & Cognitive Memory

| Skill ID | When to Use | Description |
| :--- | :--- | :--- |
| [**swarm-orchestration**](file:///home/basel/Work/my_skills/global/agents_swarm/swarm-orchestration) | When coordinating multi-agent swarms across complex, multi-stage engineering tasks | Swarm orchestration incorporating hierarchical/mesh topologies, consensus voting, and SPARC development lifecycles. |
| [**agent-memory-store**](file:///home/basel/Work/my_skills/global/cognitive_memory/agent-memory-store) | When managing persistent episodic memory and semantic vector search for agents | Vector indexing, memory compaction, and self-learning feedback loops for autonomous agents. |
| [**reasoningbank-intelligence**](file:///home/basel/Work/my_skills/global/cognitive_memory/reasoningbank-intelligence) | When guiding agents through ambiguous reasoning paths and multi-step deduction | Strategic reasoning patterns and heuristic banks to optimize chain-of-thought problem solving. |

---

## 5. Token Efficiency & Quality Assurance

| Skill ID | When to Use | Description |
| :--- | :--- | :--- |
| [**cavecrew**](file:///home/basel/Work/my_skills/global/token_efficiency/cavecrew) | When delegating sub-tasks to ultra-compressed subagents to save context window | Decision framework for spawning compressed investigator, builder, and reviewer subagents. |
| [**caveman**](file:///home/basel/Work/my_skills/global/token_efficiency/caveman) | To cut output token consumption by 65% while preserving 100% technical accuracy | Ultra-compressed communication protocol eliminating linguistic fluff without compromising technical substance. |
| [**caveman-compress**](file:///home/basel/Work/my_skills/global/token_efficiency/caveman-compress) | When compressing natural language memory files and documentation | Utility script suite to compress Markdown documentation into dense, low-token formats. |
| [**caveman-review**](file:///home/basel/Work/my_skills/global/token_efficiency/caveman-review) | When conducting concise, high-density code reviews | Single-line PR review comments highlighting location, defect, and remediation. |
| [**diagnose-crash**](file:///home/basel/Work/my_skills/global/quality_and_dev/diagnose-crash) | When isolating and root-causing unexpected application crashes | Automated stack trace triage, core dump inspection, and regression analysis. |
| [**verification-quality**](file:///home/basel/Work/my_skills/global/quality_and_dev/verification-quality) | When running automated truth-scoring and output verification gates | Code verification engine with automated rollback triggers on quality threshold drops. |
| [**generative_ui**](file:///home/basel/Work/my_skills/global/quality_and_dev/generative_ui) | When rendering interactive visual HTML widgets and data dashboards in chat | Inline interactive widget generation for rich data visualization and simulation controls. |
| [**arabic-rtl**](file:///home/basel/Work/my_skills/global/localization/arabic-rtl) | When designing and debugging Arabic Right-to-Left (RTL) applications | RTL layout flipping rules, bidirectional text boundaries, and Arabic typography standards. |
