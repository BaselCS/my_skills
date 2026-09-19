# 🌟 دليل مهارات وكلاء الذكاء الاصطناعي الشامل (Skibme Guide)

دليل عربي متكامل وشامل لمستودع مهارات وكلاء الذكاء الاصطناعي (AI Agent Skills Toolkit)، يحتوي على كافة التعليمات، جداول المهارات، حالات الاستخدام، وطريقة العمل مع أداة الربط الآلي.

---

## 📑 فهرس المحتويات
1. [مقدمة عن المشروع](#-مقدمة-عن-المشروع)
2. [هيكل المجلدات وتوزيع المهارات](#-هيكل-المجلدات-وتوزيع-المهارات)
3. [دليل استخدام أداة سطر الأوامر (toolkit-cli)](#-دليل-استخدام-أداة-سطر-الأوامر-toolkit-cli)
4. [فهرس المهارات المصنف وحالات الاستخدام](#-فهرس-المهارات-المصنف-وحالات-الاستخدام)
5. [كيفية إضافة مهارة جديدة](#-كيفية-إضافة-مهارة-جديدة-للمستودع)
6. [نظام الترويسات وميزانية التوكنز](#-نظام-الترويسات-وميزانية-التوكنز)
7. [خطاف الحماية التلقائي في Git](#-خطاف-الحماية-التلقائي-في-git)

---

## 🎯 مقدمة عن المشروع

هذا المشروع يوفر منصة مركزية تحتوي على **أكثر من 117 مهارة ذكاء اصطناعي احترافية**. تم تصميم كل مهارة كملف `SKILL.md` ذري خفيف الوزن يحتوي على قواعد برمجية صارمة، قوالب كود إنتاجية، وحلول للأخطاء الشائعة لتمكين الوكلاء من كتابة أكواد عالية الجودة بأقل استهلاك ممكن للتوكنز.

---

## 📂 هيكل المجلدات وتوزيع المهارات

```text
my_skills/
├── bin/
│   └── toolkit-cli.py                  # أداة الربط والفحص التلقائي
├── databases/                          # مهارات قواعد البيانات (Postgres, Redis, Supabase)
├── frameworks/                         # مهارات أطر العمل (Flutter, Dart, Python, Gemini, Web)
├── global/                             # المهارات العامة (الأسراب، الذاكرة، ضغط التوكنز، الجودة)
├── scripts/                            # محرك الفحص وخطافات Git
├── README.md                           # الدليل الأساسي باللغة الإنجليزية
├── AI_AGENT_SKILLS.md                  # الفهرس المرجعي باللغة الإنجليزية
└── skibme.md                           # هذا الدليل الشامل باللغة العربية
```

---

## 🛠️ دليل استخدام أداة سطر الأوامر (toolkit-cli)

تتيح أداة `bin/toolkit-cli.py` فحص أي مشروع وربط المهارات المناسبة له تلقائياً:

### 1. ربط المهارات بمشروع (`mount`)
```bash
# تشغيل باستخدام uv
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/project

# أو تشغيل مباشر
/home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/project
```
عند تشغيل الأمر:
1. يتم فحص ملفات المشروع (`pubspec.yaml`, `pyproject.toml`, `package.json`, إلخ).
2. تتم مطابقة المهارات ذات الصلة وحل التعارضات تلقائياً.
3. يتم إنشاء روابط رمزية داخل مجلد `.agent/skills/` في مشروعك مع ملف `ACTIVE_SKILLS.md`.

#### تحديد المهارة المفضلة عند التعارض (`--prefer`):
```bash
uv run --with pyyaml python bin/toolkit-cli.py mount /path/to/project --prefer=flutter-state-bloc
```

### 2. إزالة المهارات من المشروع (`unmount`)
```bash
uv run --with pyyaml python bin/toolkit-cli.py unmount /path/to/project
```

### 3. استعراض قائمة المهارات (`list`)
```bash
uv run --with pyyaml python bin/toolkit-cli.py list
uv run --with pyyaml python bin/toolkit-cli.py list --framework=flutter
```

### 4. فحص وتدقيق المستودع (`audit`)
```bash
uv run --with pyyaml python bin/toolkit-cli.py audit
```

---

## 📚 فهرس المهارات المصنف وحالات الاستخدام

### 1. مهارات فلاتر ودارت (Flutter & Dart)

| المهارة | متى تستخدمها؟ | الوصف بالعربية |
| :--- | :--- | :--- |
| [**flutter-expert**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-expert) | عند بناء تطبيقات فلاتر متكاملة بأعلى معايير الأداء | توجيهات شاملة لإدارة دورة حياة الودجت، RenderObject، الواجهات المتجاوبة، وفصل الطبقات. |
| [**flutter-use-dio**](file:///home/basel/Work/my_skills/frameworks/flutter/networking/flutter-use-dio) | عند الاتصال بخوادم REST مع الحاجة لتجديد التوكن التلقائي وإعادة المحاولة | عميل Dio إنتاجي مع `QueuedInterceptor` لحجز الطلبات أثناء تجديد التوكن 401 ومعالجة الأخطاء بنمط Result. |
| [**flutter-state-stacked-mvvm**](file:///home/basel/Work/my_skills/frameworks/flutter/state_management/flutter-state-stacked-mvvm) | عند تنظيم كود فلاتر بنمط MVVM وفصل الواجهة تماماً عن منطق الأعمال | معمارية Stacked مع تسجيل `@StackedApp`، تحديث الحالة عبر `rebuildUi()`، وحقن الاعتماديات. |
| [**flutter-state-bloc**](file:///home/basel/Work/my_skills/frameworks/flutter/state_management/flutter-state-bloc) | عند إدارة الحالات المعقدة بنمط التدفق أحادي الاتجاه عبر الأحداث | تطبيق نمط BLoC مع تصنيف الأحداث والحالات بفئات مختومة (Sealed Classes) ومحولات التزامن. |
| [**flutter-storage-drift**](file:///home/basel/Work/my_skills/frameworks/flutter/storage/flutter-storage-drift) | عند الحاجة لقاعدة بيانات SQLite محلية تعمل خارج مسار الواجهة الرئيسي | إعداد Drift في Isolate منفصل في الخلفية، استعلامات متدفقة `watch()`، واستراتيجية ترقية المخططات `onUpgrade`. |
| [**flutter-storage-objectbox**](file:///home/basel/Work/my_skills/frameworks/flutter/storage/flutter-storage-objectbox) | عند الحاجة لقاعدة بيانات كائنات فائقة السرعة بزمن استعلام O(1) | إعداد ObjectBox مع الكيانات المفهرسة والاستعلامات المتفاعلة للتطبيقات ذات البيانات الضخمة. |
| [**flutter-apply-architecture-best-practices**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-apply-architecture-best-practices) | عند تأسيس الهيكل العام للمشروع وتطبيق Clean Architecture | فصل طبقات العرض، النطاق، والبيانات وتطبيق مبادئ عكس التبعيات. |
| [**flutter-build-responsive-layout**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-build-responsive-layout) | عند تصميم شاشات متكيفة مع الهواتف والأجهزة اللوحية والويب | تقنيات التخطيط المتجاوب باستخدام `LayoutBuilder`، `MediaQuery`، وشبكات الـ Slivers المرنة. |
| [**flutter-fix-layout-issues**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-fix-layout-issues) | عند ظهور مشاكل الـ Overflow وأخطاء القياس غير المحدود | تشخيص وحل أخطاء `RenderFlex overflowed` وقيود الصناديق في الشجرة البصرية. |
| [**flutter-setup-declarative-routing**](file:///home/basel/Work/my_skills/frameworks/flutter/routing/flutter-setup-declarative-routing) | عند إعداد التوجيه المتقدم والروابط العميقة عبر GoRouter | تكوين المسارات الفرعية، حراس التوجيه (Guards)، وشاشات الخطأ الآمنة. |
| [**flutter-setup-localization**](file:///home/basel/Work/my_skills/frameworks/flutter/core/flutter-setup-localization) | عند دعم لغات متعددة والاتجاه من اليمين لليسار (RTL) | إعداد الترجمة التلقائية وتوليد ملفات ARB وتبديل اللغات ديناميكياً. |
| [**dart-proficient**](file:///home/basel/Work/my_skills/frameworks/dart/core/dart-proficient) | عند كتابة شيفرات Dart 3 المتقدمة (السجلات، المعاملات، العزل) | إتقان ميزات Dart 3 كالسجلات (Records)، مطابقة الأنماط، ومعدلات الفئات (`sealed`, `base`). |
| [**dart-use-ffigen**](file:///home/basel/Work/my_skills/frameworks/dart/ffi/dart-use-ffigen) | عند ربط مكتبات C / C++ الأصلية بتطبيقات دارت وفلاتر | توليد روابط FFI آمنة برمجياً من ملفات الترويسة C عبر `package:ffigen`. |

---

### 2. مهارات بايثون ورؤية الحاسوب والذكاء الاصطناعي (Python & AI)

| المهارة | متى تستخدمها؟ | الوصف بالعربية |
| :--- | :--- | :--- |
| [**tensorrt-yolo-inference**](file:///home/basel/Work/my_skills/frameworks/python/computer_vision/tensorrt-yolo-inference) | عند تشغيل نماذج كشف الكائنات YOLO بزمن استجابة فائق السرعة على كروت NVIDIA | خط إنتاج TensorRT متكامل مع حجز الذاكرة الموصدة (Pinned Memory)، التدفقات غير المتزامنة، ودقة FP16. |
| [**opencv-video-pipeline**](file:///home/basel/Work/my_skills/frameworks/python/computer_vision/opencv-video-pipeline) | عند قراءة وتدفق إطارات الفيديو الحية دون إسقاط أو تأخير | بنية التقاط إطارات متعددة الخيوط مع طوابير ذكية لضمان المعالجة اللحظية. |
| [**fastapi-core**](file:///home/basel/Work/my_skills/frameworks/python/fastapi/fastapi-core) | عند بناء واجهات REST سريعة وغير متزامنة في بايثون | تصميم معماري منظم لـ FastAPI مع حقن التبعيات والتحقق عبر Pydantic. |
| [**fastapi-docker-containerization**](file:///home/basel/Work/my_skills/frameworks/python/fastapi/fastapi-docker-containerization) | عند بناء حاويات Docker إنتاجية آمنة وعالية الأداء | ملف `Dockerfile` متعدد المراحل مع مستخدم غير جذري (Non-root) وفحص الصحة وكاش الطبقات. |
| [**building-pydantic-ai-agents**](file:///home/basel/Work/my_skills/frameworks/python/pydantic_ai/building-pydantic-ai-agents) | عند بناء وكلاء ذكاء اصطناعي منظمين بأدوات استدعاء الوظائف | برمجة وكلاء PydanticAI مع حقن الأدوات والقوالب المنهجية الصارمة. |
| [**pydantic-ai-harness**](file:///home/basel/Work/my_skills/frameworks/python/pydantic_ai/pydantic-ai-harness) | عند تقييم واختبار جودة استدلال الوكلاء وتتبع مخرجاتهم | بيئة اختبار وتقييم مؤتمتة لقياس دقة استدعاء الأدوات ومسار تفكير النماذج. |
| [**gemini-interactions-api**](file:///home/basel/Work/my_skills/frameworks/gemini_ai/apis/gemini-interactions-api) | عند استدعاء نماذج Gemini للمحادثات والمهام التوليدية المنظمة | واجهة Interactions API الموصى بها لنماذج Gemini للتعامل مع المحادثات واستدعاء الأدوات. |
| [**gemini-live-api-dev**](file:///home/basel/Work/my_skills/frameworks/gemini_ai/apis/gemini-live-api-dev) | عند تطوير تفاعلات صوتية ومرئية حية لحظية عبر WebSockets | بث مباشر منخفض التأخير للصوت والفيديو مع اكتشاف نشاط الصوت (VAD). |

---

### 3. مهارات أسراب الوكلاء، الذاكرة، وضغط التوكنز (Global & Swarms)

| المهارة | متى تستخدمها؟ | الوصف بالعربية |
| :--- | :--- | :--- |
| [**swarm-orchestration**](file:///home/basel/Work/my_skills/global/agents_swarm/swarm-orchestration) | عند إدارة شبكات وكلاء متعددة تعمل معاً لحل مهام معقدة | تنسيق أسراب الوكلاء بنظام هرمي وشبكي مع تصويت الإجماع ودورة تطوير SPARC. |
| [**agent-memory-store**](file:///home/basel/Work/my_skills/global/cognitive_memory/agent-memory-store) | عند إدارة الذاكرة الدائمة والبحث المتجهي الدلالي للوكيل | بنية تخزين متجهات الذاكرة، ضغط السياق، والتعلم التراكمي من التجارب السابقة. |
| [**cavecrew**](file:///home/basel/Work/my_skills/global/token_efficiency/cavecrew) | عند تفويض مهام لوكلاء فرعيين مقتضبين لتوفير نافذة السياق | دليل اتخاذ القرار لتشغيل وكلاء البحث والبناء والمراجعة بمخرجات مضغوطة توفر 60% توكنز. |
| [**caveman**](file:///home/basel/Work/my_skills/global/token_efficiency/caveman) | لضغط مخرجات الوكيل وتوفير 65% من التوكنز مع الحفاظ على الدقة | بروتوكول تواصل مقتضب يزيل الحشو اللغوي ويحافظ على كامل الدقة التقنية. |
| [**verification-quality**](file:///home/basel/Work/my_skills/global/quality_and_dev/verification-quality) | عند فحص مخرجات الكود والتحقق من الجودة آلياً قبل الاعتماد | بوابات فحص الجودة مع التراجع التلقائي عند انخفاض مقاييس الموثوقية. |
| [**arabic-rtl**](file:///home/basel/Work/my_skills/global/localization/arabic-rtl) | عند تصميم وتطوير واجهات باللغة العربية والخطوط التراثية | قواعد عكس الواجهات، خصائص CSS المنطقية، ومعايير طباعة النصوص العربية. |

---

## ✍️ كيفية إضافة مهارة جديدة للمستودع

1. أنشئ المجلد المناسب داخل المستودع:
   - فلاتر: `frameworks/flutter/<category>/<skill-id>/SKILL.md`
   - بايثون: `frameworks/python/<category>/<skill-id>/SKILL.md`
   - عام: `global/<category>/<skill-id>/SKILL.md`

2. اكتب ترويسة YAML الإلزامية في بداية الملف:
```yaml
---
id: "my-new-skill"
name: "Skill Title in English"
framework: "flutter" # الخيارات: flutter, dart, fastapi, python, redis, postgres, pixijs, web, general
version: "1.0.0"
triggers:
  dependency_contains: ["package_name"]
  file_patterns: ["*pattern*.dart"]
conflicts_with: []
tokens_budget: 650
---
```

3. افحص المهارة للتأكد من مطابقتها:
```bash
uv run --with pyyaml python scripts/audit_toolkit.py
```

---

## 📊 نظام الترويسات وميزانية التوكنز

| المستوى (Tier) | الحد الأقصى للتوكنز | نطاق المهارات |
|---|---|---|
| **Tier 1 (Core & Syntax)** | **750 توكن** | القواعد النحوية، أدوات سطر الأوامر، المساعدات البسيطة |
| **Tier 2 (Architecture & Infra)** | **1200 توكن** | إدارة الحالات (BLoC/Stacked)، الشبكات (Dio)، وقواعد البيانات (Drift) |
| **Tier 3 (High-Performance)** | **1400 توكن** | رؤية الحاسوب (TensorRT/YOLO/CUDA)، معالجة الفيديو، والأسراب |

---

## 🔒 خطاف الحماية التلقائي في Git

لمنع رفع أي مهارة تحتوي على أخطاء تنسيق أو روابط تالفة أو تجاوز لميزانية التوكنز:

```bash
# تثبيت الخطاف
bash scripts/install_hooks.sh
```

عند محاولة إجراء `git commit`:
- يتم تشغيل الفحص آلياً عبر `scripts/audit_toolkit.py`.
- يتم قبول الحفظ فقط إذا اجتازت جميع المهارات الفحص بنسبة 100%.
