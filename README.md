# 🚀 مستودع مهارات وكلاء الذكاء الاصطناعي (Agent Skills Toolkit)

مستودع مركزي معياري لإدارة وتوزيع مهارات وكلاء الذكاء الاصطناعي (AI Agent Skills) على مختلف بيئات ومشاريع التطوير (Flutter, Python, Web, Databases, Swarms).

---

## 📑 فهرس المحتويات
1. [نظرة عامة وهدف المشروع](#-نظرة-عامة-وهدف-المشروع)
2. [هيكل المجلدات والتصنيف المعماري](#-هيكل-المجلدات-والتصنيف-المعماري)
3. [أداة إدارة المهارات (toolkit-cli)](#-أداة-إدارة-المهارات-toolkit-cli)
4. [كيفية إضافة مهارة جديدة](#-كيفية-إضافة-مهارة-جديدة-خطوة-بخطوة)
5. [معايير الترويسة الإلزامية (YAML Frontmatter)](#-معايير-الترويسة-الإلزامية-yaml-frontmatter)
6. [نظام ميزانية التوكنز (Token Budgeting)](#-نظام-ميزانية-التوكنز-token-budgeting)
7. [خطاف التحقق التلقائي (Git Pre-Commit Hook)](#-خطاف-التحقق-التلقائي-git-pre-commit-hook)
8. [أمثلة عملية للاستخدام](#-أمثلة-عملية-للاستخدام)

---

## 🎯 نظرة عامة وهدف المشروع

يوفر هذا المستودع مجموعة معيارية تضم **أكثر من 117 مهارة متخصصة** لوكلاء الذكاء الاصطناعي. تم تصميم كل مهارة كملف تعليمات مركز `SKILL.md` خاضع لترويسة YAML قياسية وميزانية توكنز محددة لضمان أعلى كفاءة وأداء دون إهدار لنافذة السياق (Context Window).

---

## 📂 هيكل المجلدات والتصنيف المعماري

```text
my_skills/
├── bin/
│   └── toolkit-cli.py                  # الأداة المركزية لربط وإدارة المهارات
├── databases/                          # مهارات قواعد البيانات والبنية التحتية
│   ├── postgres/                       # أفضل ممارسات واستعلامات PostgreSQL
│   ├── redis/                          # كاش، بحث دلالي، كلاسترينج، وملاحظة Redis
│   └── supabase/                       # مصادقة، سياسات RLS، ودوال Edge Functions
├── frameworks/                         # مهارات أطر العمل المتخصصة
│   ├── dart/                           # لغة Dart 3، السجلات، مطابقة الأنماط، FFI، واختبارات الوحدة
│   ├── flutter/                        # فلاتر: معمارية، State Management (BLoC/Stacked)، SQLite (Drift)، Dio
│   ├── gemini_ai/                      # واجهات Gemini APIs التفاعلية، البث المباشر، وتوليد الوسائط
│   ├── python/                         # بايثون: FastAPI، PydanticAI، Logfire، ورؤية الحاسوب (TensorRT/OpenCV)
│   └── web/                            # واجهات الويب: PixiJS، أنظمة التصميم UI/UX Pro Max، و XState
├── global/                             # المهارات العامة المشتركة بين جميع المشاريع
│   ├── agents_swarm/                   # تنسيق أسراب الوكلاء وهيكلية اتخاذ القرار الجماعي
│   ├── cognitive_memory/               # مخازن الذاكرة الدلالية والتعلم التراكمي للوكلاء
│   ├── localization/                   # دعم اللغة العربية والاتجاه من اليمين لليسار (RTL)
│   ├── quality_and_dev/                # التحقق وضمان الجودة، تشخيص الأعطال، والبرمجة التشاركية
│   ├── token_efficiency/               # مهارات ضغط المخرجات وتوفير التوكنز (Caveman Suite)
│   └── workflows/git/                  # مراجعة الأكواد وإدارة مستودعات Git الآلية
├── scripts/                            # أدوات الفحص والأتمتة الداخلية
│   ├── audit_toolkit.py                # محرك الفحص والتدقيق البرمجي الشامل
│   └── install_hooks.sh                # سكربت تثبيت خطافات Git للتحقق المسبق
└── AI_AGENT_SKILLS.md                  # الفهرس المرجعي الكامل لكافة المهارات بالعربية
```

---

## 🛠️ أداة إدارة المهارات (toolkit-cli)

تتيح أداة `bin/toolkit-cli.py` ربط المهارات المتوافقة مع أي مشروع تلقائياً عبر الروابط الرمزية (Symlinks) داخل مجلد `.agent/skills/` في المشروع المستهدف.

### 1. ربط المهارات بمشروع (`mount`)
يقوم الأمر بفحص ملفات المشروع (`pubspec.yaml` أو `pyproject.toml` أو `package.json`) ومطابقة المهارات المناسبة وحل أي تعارضات:
```bash
# تشغيل باستخدام uv
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/your_project

# أو تشغيل مباشر
/home/basel/Work/my_skills/bin/toolkit-cli.py mount /path/to/your_project
```

#### حل التعارضات يدوياً عند الحاجة (`--prefer`):
إذا كان المشروع يحتوي على حزمتين متعارضتين (مثلاً `stacked` و `flutter_bloc`):
```bash
uv run --with pyyaml python bin/toolkit-cli.py mount /path/to/project --prefer=flutter-state-bloc
```

### 2. إزالة المهارات من المشروع (`unmount`)
يقوم بإلغاء كافة الروابط الرمزية وحذف ملف الفهرس دون المساس بملفاتك الخاصة:
```bash
uv run --with pyyaml python bin/toolkit-cli.py unmount /path/to/your_project
```

### 3. استعراض قائمة المهارات (`list`)
عرض جدول تفصيلي بجميع المهارات وأطر عملها وميزانية التوكنز الخاصة بها:
```bash
# عرض كل المهارات
uv run --with pyyaml python bin/toolkit-cli.py list

# تصفية حسب إطار عمل محدد
uv run --with pyyaml python bin/toolkit-cli.py list --framework=flutter
uv run --with pyyaml python bin/toolkit-cli.py list --framework=python
```

### 4. تدقيق المستودع (`audit`)
تشغيل فحص شامل للترويسات والروابط والميزانيات:
```bash
uv run --with pyyaml python bin/toolkit-cli.py audit
```

---

## ✍️ كيفية إضافة مهارة جديدة خطوة بخطوة

لإضافة مهارة جديدة للمستودع:

1. **حدد المسار المناسب:**
   - إذا كانت مهارة فلاتر: `frameworks/flutter/<category>/<skill-id>/SKILL.md`
   - إذا كانت مهارة بايثون: `frameworks/python/<category>/<skill-id>/SKILL.md`
   - إذا كانت مهارة عامة: `global/<category>/<skill-id>/SKILL.md`

2. **أنشئ ملف `SKILL.md`:**
   يجب أن يبدأ الملف بترويسة YAML مطابقة للمواصفات، متبوعة بالتعليمات والأمثلة البرمجية الكاملة.

3. **افحص المهارة للتأكد من مطابقتها:**
   ```bash
   uv run --with pyyaml python scripts/audit_toolkit.py
   ```

---

## 📋 معايير الترويسة الإلزامية (YAML Frontmatter)

يجب أن تبدأ كل مهارة `SKILL.md` بالترويسة التالية بدقة:

```yaml
---
id: "my-skill-identifier"
name: "Skill Title in English"
framework: "flutter" # الخيارات: flutter, dart, fastapi, python, redis, postgres, pixijs, web, general
version: "1.0.0"
triggers:
  dependency_contains: ["package_name"]
  file_patterns: ["*pattern*.dart"]
conflicts_with: ["conflicting-skill-id"]
tokens_budget: 650
---
```

### الحقول المطلوبة:
- **`id`**: معرف فريد بالحروف الصغيرة والشرطات (Kebab-case) يطابق اسم المجلد.
- **`name`**: عنوان وصفي وواضح للمهارة.
- **`framework`**: اسم إطار العمل أو `general` للمهارات العامة.
- **`version`**: إصدار المهارة وفق معايير الإصدار الدلالي (SemVer).
- **`triggers`**:
  - `dependency_contains`: أسماء الحزم التي تفعل المهارة عند وجودها في المشروع.
  - `file_patterns`: أنماط الملفات التي تشير لضرورة استخدام المهارة.
- **`conflicts_with`**: مصفوفة تحتوي على معرفات المهارات التي تتعارض مع هذه المهارة.
- **`tokens_budget`**: عدد صحيح يحدد الحد الأقصى المسموح به للتوكنز.

---

## 📊 نظام ميزانية التوكنز (Token Budgeting)

تم تصنيف المهارات وفق 3 مستويات لضمان عدم تجاوز السعة المثالية:

| المستوى (Tier) | النطاق المسموح | نوع المهارات المشمولة |
|---|---|---|
| **Tier 1 (Core & Syntax)** | حتى **750** توكن | القواعد النحوية، أدوات سطر الأوامر، الاختبارات البسيطة |
| **Tier 2 (Architecture & Infra)** | حتى **1200** توكن | المعماريات (BLoC/Stacked)، الشبكات (Dio)، وقواعد البيانات (Drift/Postgres) |
| **Tier 3 (High-Performance)** | حتى **1400** توكن | رؤية الحاسوب ومحركات الاستدلال (TensorRT/CUDA)، ومعالجة الفيديو |

---

## 🔒 خطاف التحقق التلقائي (Git Pre-Commit Hook)

يمنع خطاف Git أي محاولة لحفظ (Commit) مهارة غير متوافقة أو تحتوي على أخطاء تنسيق أو روابط تالفة أو تجاوز لميزانية التوكنز.

### تثبيت الخطاف:
```bash
bash scripts/install_hooks.sh
```

عند تنفيذ أي `git commit`، سيتم تشغيل الفحص آلياً:
- ✅ إذا كان كل شيء سليماً: يتم قبول الحفظ.
- ❌ إذا وجد خطأ: يتم رفض الحفظ مع عرض تفاصيل الخطأ وطريقة تصحيحه.

---

## 💡 أمثلة عملية للاستخدام

### تطبيق فلاتر يستخدم Dio و Drift:
```bash
cd /home/basel/Work/flutter/my_flutter_app
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount .
```
النتيجة: يتم تلقائياً ربط مهارات `flutter-expert`, `flutter-use-dio`, `flutter-storage-drift`, و `dart-proficient` داخل `.agent/skills/`.

### مشروع ذكاء اصطناعي يستخدم Python و YOLO TensorRT:
```bash
cd /home/basel/Work/python/my_vision_app
uv run --with pyyaml python /home/basel/Work/my_skills/bin/toolkit-cli.py mount .
```
النتيجة: يتم ربط `tensorrt-yolo-inference`, `opencv-video-pipeline`, و `caveman` فوراً.
