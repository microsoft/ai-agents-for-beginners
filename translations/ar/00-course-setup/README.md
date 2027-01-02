# إعداد الدورة

## مقدمة

سيتناول هذا الدرس كيفية تشغيل نماذج التعليمات البرمجية في هذه الدورة.

## انضم إلى المتعلمين الآخرين واحصل على المساعدة

قبل البدء باستنساخ المستودع، انضم إلى [قناة Discord الخاصة بـ AI Agents For Beginners](https://aka.ms/ai-agents/discord) للحصول على المساعدة بشأن الإعداد، أو طرح أي أسئلة حول الدورة، أو التواصل مع المتعلمين الآخرين.

## استنسخ هذا المستودع أو أنشئ نسخة متفرعة منه

للبدء، يرجى استنساخ مستودع GitHub أو إنشاء نسخة متفرعة منه. سيؤدي ذلك إلى إنشاء نسختك الخاصة من مواد الدورة، لتتمكن من تشغيل التعليمات البرمجية واختبارها وتعديلها!

يمكنك إجراء ذلك بالنقر على الرابط إلى <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">إنشاء نسخة متفرعة من المستودع</a>

ينبغي أن تكون لديك الآن نسختك المتفرعة من هذه الدورة على الرابط التالي:

![المستودع المتفرع](../../../translated_images/ar/forked-repo.33f27ca1901baa6a.webp)

### استنساخ سطحي (موصى به لورشة العمل / Codespaces)

  >قد يكون المستودع الكامل كبيرًا (~3 GB) عند تنزيل السجل الكامل وجميع الملفات. إذا كنت تحضر ورشة العمل فقط أو تحتاج إلى مجلدات دروس قليلة فحسب، فإن الاستنساخ السطحي (أو الاستنساخ المتناثر) ينزّل بيانات أقل بكثير.

#### استنساخ سطحي سريع — سجل محدود، وجميع الملفات

استبدل `<your-username>` في الأوامر أدناه برابط نسختك المتفرعة (أو برابط المستودع الأصلي إذا كنت تفضّل ذلك).

لاستنساخ أحدث سجل للالتزامات فقط (تنزيل صغير):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

لاستنساخ فرع محدد:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### استنساخ (متناثر) — كتل محدودة ومجلدات محددة فقط

يستخدم هذا الاستنساخ الجزئي وميزة sparse-checkout (يتطلب Git 2.25 أو إصدارًا أحدث، ويوصى باستخدام إصدار حديث من Git يدعم الاستنساخ الجزئي):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

انتقل إلى مجلد المستودع:

```bash
cd ai-agents-for-beginners
```

ثم حدّد المجلدات التي تريدها (يعرض المثال أدناه مجلدين):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

بعد الاستنساخ والتحقق من الملفات، إذا كنت تحتاج إلى الملفات فقط وتريد تحرير مساحة (من دون سجل Git)، فيرجى حذف البيانات الوصفية للمستودع (💀لا يمكن التراجع عن ذلك — ستفقد جميع وظائف Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### استخدام GitHub Codespaces (موصى به لتجنب التنزيلات المحلية الكبيرة)

- أنشئ Codespace جديدًا لهذا المستودع عبر [واجهة GitHub](https://github.com/codespaces).  

- في الوحدة الطرفية ضمن Codespace الذي أُنشئ حديثًا، شغّل أحد أوامر الاستنساخ السطحي/أو المتناثر أعلاه لإحضار مجلدات الدروس التي تحتاجها فقط إلى مساحة عمل Codespace.
- اختياري: بعد الاستنساخ داخل Codespaces، احذف .git لاستعادة مساحة إضافية (راجع أوامر الحذف أعلاه).
- ملاحظة: إذا كنت تفضّل فتح المستودع مباشرةً في Codespaces (من دون استنساخ إضافي)، فضع في اعتبارك أن Codespaces سينشئ بيئة devcontainer وقد يوفّر موارد أكثر مما تحتاج.

#### نصائح

- استبدل دائمًا عنوان URL للاستنساخ برابط نسختك المتفرعة إذا كنت تريد إجراء تعديلات/وإرسال الالتزامات.
- إذا احتجت لاحقًا إلى سجل أو ملفات إضافية، فيمكنك جلبها أو تعديل sparse-checkout لتضمين مجلدات أخرى.

## تشغيل التعليمات البرمجية

تقدم هذه الدورة مجموعة من دفاتر Jupyter التي يمكنك تشغيلها لاكتساب خبرة عملية في بناء وكلاء الذكاء الاصطناعي.

تستخدم دفاتر Foundry **Microsoft Agent Framework (MAF)**. `FoundryChatClient` إرسال الطلبات إلى **واجهة Responses API في مشروع Foundry الخاص بك**. يعمل الوكيل وأدواته المكتوبة بلغة Python في النواة؛ واستدعاء `as_agent()` لا ينشر وكيلًا مستضافًا.

تنطبق التعليمات أدناه على `*-python-agent-framework.ipynb` دفاتر الملاحظات. أما عينات Python الأخرى، بما فيها دفاتر Azure OpenAI والنماذج المحلية المنفصلة، فلها متطلبات مسبقة خاصة بها.

## المتطلبات

- Python 3.12 أو أحدث
  - **ملاحظة**: إذا لم يكن Python 3.12 مثبتًا لديك، فتأكد من تثبيته. ثم أنشئ بيئة venv باستخدام python3.12 لضمان تثبيت الإصدارات الصحيحة من ملف requirements.txt.
  
    >مثال

    أنشئ مجلد بيئة Python افتراضية:

    ```bash
    python -m venv venv
    ```

    ثم فعّل بيئة venv من أجل:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 أو أحدث: بالنسبة إلى نماذج التعليمات البرمجية التي تستخدم .NET، تأكد من تثبيت [حزمة تطوير البرامج .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0) أو إصدار أحدث. ثم تحقّق من إصدار .NET SDK المثبّت لديك:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — مطلوب للمصادقة. ثبّته من [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **اشتراك Azure** — للوصول إلى Microsoft Foundry وMicrosoft Foundry Agent Service.
- **مشروع Microsoft Foundry** — مشروع يتضمن نموذجًا منشورًا (مثلًا، `gpt-5-mini`). راجع [الخطوة 1](#step-1-create-a-microsoft-foundry-project) أدناه.

أدرجنا `requirements.txt` ملفًا في جذر هذا المستودع يحتوي على جميع حزم Python المطلوبة لتشغيل نماذج التعليمات البرمجية.

يمكنك تثبيتها بتشغيل الأمر التالي في الوحدة الطرفية من جذر المستودع:

```bash
pip install -r requirements.txt
```

نوصي بإنشاء بيئة Python افتراضية لتجنب أي تعارضات ومشكلات.

## إعداد VSCode

تأكد من استخدام إصدار Python الصحيح في VSCode.

![صورة](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## إعداد Microsoft Foundry وMicrosoft Foundry Agent Service

### الخطوة 1: إنشاء مشروع Microsoft Foundry

تحتاج إلى **مشروع** Microsoft Foundry يتضمن نموذجًا منشورًا لتشغيل دفاتر الملاحظات. إذا كان لديك وصول إلى أحدها بالفعل، فانتقل إلى الخطوة 2. وإلا، فأنشئ المشروع ضمن تجربة Microsoft Foundry الحالية؛ إذ لا يلزم وجود مركز.

1. انتقل إلى [ai.azure.com](https://ai.azure.com) وسجّل الدخول باستخدام حساب Azure الخاص بك.
2. حدّد **إنشاء مشروع** واتبع المطالبات لإنشاء مشروعك.
3. في المشروع، انتقل إلى **إنشاء** → **النماذج**, وحدّد نموذجًا مدعومًا وانشره.

### الخطوة 2: استرداد نقطة نهاية المشروع واسم نشر النموذج

من مشروعك في مدخل Microsoft Foundry:

- **نقطة نهاية المشروع** — انتقل إلى صفحة **نظرة عامة** وانسخ عنوان URL لنقطة النهاية.

![سلسلة اتصال المشروع](../../../translated_images/ar/project-endpoint.8cf04c9975bbfbf1.webp)

- **اسم نشر النموذج** — انتقل إلى **إنشاء** → **النماذج**, وحدّد النموذج المنشور ولاحظ اسم النشر الخاص به.

### الخطوة 3: سجّل الدخول إلى Azure باستخدام `az login`

شغّل `az login` في الوحدة الطرفية **على الجهاز أو في Codespace الذي يشغّل نواة Jupyter**. اختر الاشتراك الذي يتضمن المشروع من الخطوة 1.

#### حسابات Microsoft الشخصية

يمكن لحساب Microsoft شخصي (مثل `@hotmail.com` أو `@outlook.com`) مع اشتراك Azure مجاني أو بالدفع حسب الاستخدام استخدام دفاتر الملاحظات هذه. ولا **تحتاج** إلى حساب عمل أو مدرسة أو مستأجر جديد. اشتراكك مرتبط بالفعل بمستأجر Microsoft Entra، يُسمى غالبًا **الدليل الافتراضي**. ما زلت بحاجة إلى نشر نموذج وحصة استخدام متاحين؛ وقد تترتب رسوم على استدعاءات النموذج.

في مدخل Azure، انتقل إلى الدليل الذي يتضمن اشتراكك وانسخ **معرّف المستأجر من Microsoft Entra ID ← نظرة عامة**. إذا كان الاشتراك الصحيح محددًا بالفعل في CLI، فإن `az account show --query tenantId -o tsv` يعرض المعرّف نفسه. استبدل العناصر النائبة أدناه (بما في ذلك الأقواس الزاوية):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **لماذا؟ `az login`?** تستخدم دفاتر الملاحظات هذه `AzureCliCredential` لذا فهي تستخدم هوية CLI التي اخترتها، وليس حسابًا آخر مخزنًا مؤقتًا في المحرر. لا يلزم استخدام مفتاح API للنموذج. عادةً لا **تُمرّر** إلى `--scope`: تطلب SDK رمزًا مميزًا للخدمة. إذا طلب منك CLI صراحةً تسجيل الدخول مجددًا لجمهور Foundry، فاستخدم `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. احتفظ بالبادئة `https://` .

#### منح المتعلم حق الوصول إلى المشروع

لتشغيل دفاتر الملاحظات هذه باستخدام نشر موجود، استخدم دور **Foundry User** (المعروف سابقًا باسم **Azure AI User**) في **مشروع Foundry**, أو أذونات مستوى البيانات المكافئة الموروثة من المورد الأصلي. يدعم هذا الدور الاستدلال في المشروع وبناء الوكلاء. ولا يمنحك الإذن بعرض مورد Azure أو إدارته وحده حق الوصول إلى مستوى البيانات. إنشاء المشروع ونشر نموذج في الخطوة 1 مهمتان إداريتان منفصلتان.

في قسم **التحكم بالوصول ((IAM) في المشروع،)**, تحقّق من أذونات وصول المتعلم قبل إضافة دور. عند الحاجة، اطلب من شخص لديه صلاحية تعيين الأدوار ضمن هذا النطاق (مثل **المالك** في ذلك النطاق) لتشغيل الأمر التالي. استخدم **معرّف كائن المستخدم الخاص بالمتعلم في مستأجر المشروع**, وليس بريده الإلكتروني أو معرّف المستأجر أو معرّف الاشتراك. يمكن للمتعلم الحصول عليه بعد تسجيل الدخول باستخدام `az ad signed-in-user show --query id -o tsv`. انسخ معرّف Azure الكامل لـ **المورد** (الذي ينتهي بـ `/accounts/<account>/projects/<project>`) من خصائصه في المدخل؛ فهو **ليس** نقطة نهاية HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

هذا هو معرّف الدور الثابت الموصى به في [Microsoft Learn: التحكم في الوصول المستند إلى الأدوار لـ Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). انتظر بضع دقائق حتى يسري مفعول التعيين الجديد.

### الخطوة 4: أنشئ ملف `.env` الإعدادات

انسخ ملف المثال:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

افتح `.env` وأدخل هاتين القيمتين:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | مدخل Foundry ← مشروعك ← **نظرة عامة** الصفحة |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | مدخل Foundry ← **إنشاء** → **النماذج** ← اسم نشر النموذج الذي نشرته |
| `AZURE_TENANT_ID` (اختياري) | اضبطه على معرّف المستأجر من الخطوة 3 لتوجيه طلبات الرموز المميزة إلى دليل المشروع. اتركه دون ضبط لاستخدام دليل CLI النشط. |

هذا كل ما تحتاج إليه في معظم الدروس! ستتم المصادقة في دفاتر الملاحظات تلقائيًا عبر جلسة `az login` الخاصة بك.

### الخطوة 5: تثبيت تبعيات Python

```bash
pip install -r requirements.txt
```

شغّل هذا الأمر داخل البيئة الافتراضية التي أنشأتها سابقًا، ثم حدّد تلك البيئة بوصفها نواة Jupyter لدفتر الملاحظات.

### التحقق من الإعداد

- [ ] شغّل `az account show` في بيئة النواة. تحقّق من `tenantId` والاشتراك `id` مقارنةً بالدليل والاشتراك الظاهرين لمشروع Foundry في مدخل Azure.
- [ ] شغّل `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. يشير ظهور طابع زمني إلى أن Entra أصدر رمز Foundry؛ ويمنع الاستعلام طباعة الرمز نفسه. هذا لا **يختبر** أذونات المشروع.
- [ ] افتح مورد Foundry وProject في ذلك الاشتراك. قارن **نقطة نهاية المشروع ضمن نظرة عامة** مع `AZURE_AI_PROJECT_ENDPOINT` في `.env`، بما في ذلك اسم مضيف الحساب و `/api/projects/<project-name>`. تحقّق من اسم النشر في المشروع نفسه. لا يكشف عنوان URL وحده عن الاشتراك أو المستأجر.
- [ ] بعد `az login`, `az account set` أو إجراء `.env` تعديل، أعد تشغيل نواة Jupyter، ثم شغّل دفتر الملاحظات بدءًا من الخلية الأولى. تتحقق فحوصات ما قبل التشغيل من الإعدادات والحصول على الرمز؛ أما أول تشغيل للوكيل فيتحقق من الوصول إلى الخدمة. لا تشارك الرموز المميزة أو مخرجات الحساب غير المنقحة عند طلب المساعدة.

## إعداد اختياري: Foundry IQ (Azure AI Search؛ الدروسان 5 و16)

يستخدم الدرسان 5 و16 **قاعدة معرفة في الذاكرة** افتراضيًا. لا يتصل الدرس 5 مطلقًا بخدمة Search. ولا ينتقل الدرس 16 إلى فهرس موجود إلا عند ضبط كل من **و** `AZURE_SEARCH_SERVICE_ENDPOINT` على قيمة. `AZURE_SEARCH_API_KEY` ولا يستعلم إلا عن الفهرس، لذا استخدم **مفتاح استعلام**, وليس مفتاح مسؤول. راجع [المتطلبات المسبقة للدرس 16](../16-deploying-scalable-agents/README.md#prerequisites) لحقول الفهرس.

تنطبق خطوات RBAC أدناه على دليل إنشاء الفهرس المنفصل وعلى التعليمات البرمجية الخاصة بك. تجاوزها في دفاتر الدروس؛ فهي لا تفعّل Search من دون مفتاح في الدرس 16.

1. **تفعيل الوصول المستند إلى الأدوار** على خدمة البحث لديك:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **عيّن الأدوار المطلوبة لنفسك** (للإنشاء/ولتحميل الفهارس والاستعلام عنها):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **أضف نقطة النهاية** إلى ملف `.env` الإعدادات:

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | مدخل Azure ← **مورد Azure AI Search** لديك ← **نظرة عامة** ← عنوان URL |
| `AZURE_SEARCH_API_KEY` | للتكامل الاختياري مع الدرس 16: مدخل Azure ← خدمة البحث ← **الإعدادات** → **المفاتيح** → **إدارة مفاتيح الاستعلام** |

> **لماذا استخدام المصادقة دون مفتاح؟?** تمنح مفاتيح المسؤول صلاحية الكتابة الكاملة إلى خدمة البحث لديك، وقد تتسرب عبر ملفات `.env` . مع RBAC، تُستخدم `az login` هويتك بدلًا من ذلك — وهو نمط Microsoft Entra ID نفسه الذي تستخدمه دفاتر الدورة دون مفتاح (عبر `AzureCliCredential` / `DefaultAzureCredential`). راجع [الاتصال بـ Azure AI Search باستخدام الأدوار](https://learn.microsoft.com/azure/search/search-security-rbac).

راجع [دليل إعداد Azure AI Search](./AzureSearch.md) للاطلاع على أمثلة كاملة لإنشاء الفهرس باستخدام Python و.NET.

## إعداد إضافي لدفاتر الملاحظات التي تستدعي Azure OpenAI مباشرةً

يستدعي متغير Azure OpenAI في الدرس 2 ودفتر ملاحظات رسالة النظام في الدرس 6 **Azure OpenAI** مباشرةً بدلًا من المرور عبر مشروع Foundry. عيّن المتغيرات التالية فقط للعينات التي تستخدمها؛ فهي غير مطلوبة من أجل `*-python-agent-framework.ipynb`.

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | بوابة Azure ← مورد **Azure OpenAI** ← **Keys and Endpoint** ← Endpoint (مثلًا `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | اسم النموذج الذي نشرته (مثلًا `gpt-5-mini`) الذي يدعم Responses API |
| `AZURE_OPENAI_API_KEY` | اختياري — فقط إذا كنت تستخدم المصادقة القائمة على مفتاح بدلًا من `az login` / Entra ID |

> تستخدم Responses API نقطة النهاية المستقرة `/openai/v1/` لذلك لا يلزم `api-version` سجّل الدخول باستخدام `az login` لاستخدام مصادقة Entra ID دون مفتاح.

## موفر بديل: MiniMax (متوافق مع OpenAI)

[يوفر MiniMax](https://platform.minimaxi.com/) نماذج ذات سياق كبير (حتى 204K من الرموز) عبر واجهة API متوافقة مع OpenAI. وبما أن `OpenAIChatClient` Microsoft Agent Framework يعمل مع أي نقطة نهاية متوافقة مع OpenAI، يمكنك استخدام MiniMax كبديل مباشر للدروس التي تستخدم `OpenAIChatClient`.

أضف هذه المتغيرات إلى ملف `.env` ：

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `MINIMAX_API_KEY` | [منصة MiniMax](https://platform.minimaxi.com/) ← API Keys |
| `MINIMAX_BASE_URL` | استخدم `https://api.minimax.io/v1` (القيمة الافتراضية) |
| `MINIMAX_MODEL_ID` | اسم النموذج المراد استخدامه (مثلًا، `MiniMax-M3`) |

**نماذج أمثلة**: `MiniMax-M3` (موصى به), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (استجابات أسرع). قد تتغير أسماء النماذج ومدى توفرها بمرور الوقت، وقد يعتمد الوصول إلى نموذج معين على حسابك.

ستكتشف أمثلة التعليمات البرمجية التي تستخدم `OpenAIChatClient` (مثلًا، سير عمل حجز فندق في الدرس 14) إعدادات MiniMax وتستخدمها تلقائيًا عند تعيين `MINIMAX_API_KEY` .

## موفر بديل: Novita AI (متوافق مع OpenAI)

[توفر Novita AI](https://novita.ai/llm-api) واجهة API متوافقة مع OpenAI للنماذج اللغوية مفتوحة المصدر والمتقدمة (مثل DeepSeek وLlama وQwen وغيرها). وبما أن `OpenAIChatClient` Microsoft Agent Framework يعمل مع أي نقطة نهاية متوافقة مع OpenAI، يمكنك استخدام Novita AI كبديل مباشر لـ Azure OpenAI أو OpenAI.

أضف هذه المتغيرات إلى ملف `.env` ：

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `NOVITA_API_KEY` | [لوحة معلومات Novita AI](https://novita.ai/settings/key-management) ← API Keys |
| `NOVITA_BASE_URL` | استخدم `https://api.novita.ai/openai/v1` (القيمة الافتراضية) |
| `NOVITA_MODEL_ID` | اسم النموذج المراد استخدامه (مثلًا، `moonshotai/kimi-k3`) |

**نماذج أمثلة**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. كما تستضيف Novita AI العديد من عائلات النماذج مفتوحة المصدر الأخرى (مثل Llama وQwen وGLM وغيرها) — راجع [مكتبة نماذج Novita AI](https://novita.ai/llm-api) للاطلاع على القائمة الحالية بالنماذج المتاحة ومعرّفاتها.

لا تستخدم العينات الحالية تلقائيًا متغيرات `NOVITA_*` . لاستخدام Novita AI، مرّر هذه القيم صراحةً عند إنشاء `OpenAIChatClient` في العينة التي تشغّلها.

## موفر بديل: Foundry Local (تشغيل النماذج على الجهاز)

[Foundry Local](https://foundrylocal.ai) بيئة تشغيل خفيفة تنزّل النماذج اللغوية وتديرها وتوفرها **بالكامل على جهازك** عبر واجهة API متوافقة مع OpenAI — دون الحاجة إلى السحابة.

وبما أن `OpenAIChatClient` Microsoft Agent Framework يعمل مع أي نقطة نهاية متوافقة مع OpenAI، فإن Foundry Local بديل محلي مباشر لـ Azure OpenAI.

**1. تثبيت Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. تنزيل نموذج وتشغيله** (يؤدي هذا أيضًا إلى بدء الخدمة المحلية):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. تثبيت Python SDK** المستخدم لتحميل النموذج وبدء نقطة النهاية المحلية:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. توجيه Microsoft Agent Framework إلى نموذجك المحلي:**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **ملاحظة:** يتيح Foundry Local نقطة نهاية متوافقة مع OpenAI من نوع **Chat Completions** استخدمها للتطوير المحلي والسيناريوهات غير المتصلة. للاستفادة من مجموعة ميزات **Responses API** الكاملة (مثل المحادثات ذات الحالة، وما إلى ذلك)، استخدم Azure OpenAI أو مشروع Microsoft Foundry.

## إعداد إضافي للدرس 8 (سير عمل Bing Grounding)

تستخدم عينة سير العمل الشرطي في الدرس 8 **Grounding with Bing Search**. تتطلب مورد Bing منفصلًا ومدفوعًا ومرتبطًا بمشروع Foundry، بالإضافة إلى نشر نموذج يدعم الأداة. اطلب من مسؤول المشروع توفير المورد وربطه؛ ولا يحتاج مستخدمو دفاتر الملاحظات اليومية سوى إلى إذن استخدام اتصال المشروع الحالي. راجع [إنشاء وكلاء Grounding باستخدام أدوات Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) للاطلاع على خطوات الإعداد الحالية.

عيّن هذا المتغير في `.env` إذا كنت تخطط لتشغيل العينة:

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `BING_CONNECTION_ID` | في مشروع Foundry، افتح **Connections**, وحدد اتصال Bing Search، ثم انسخ معرّف اتصال المشروع الكامل. راجع [دليل إعداد Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## استكشاف الأخطاء وإصلاحها

### «فشل التوثيق مقابل المستأجر» أو أخطاء AADSTS

تحقق من دليل المشروع، ثم شغّل `az login --tenant "<tenant-id>"` وأعد تحديد الاشتراك. إذا عيّنت `AZURE_TENANT_ID`، فيجب أن يتطابق. أكمل أي مطالبة تفاعلية للمصادقة متعددة العوامل أو الموافقة. إذا استمر الخطأ، فاستخدم رمز AADSTS المحدد لتشخيصه؛ إذ إن إنشاء دليل جديد لا يمنحك حق الوصول إلى المشروع الحالي.

### 401 أو 403 PermissionDenied

يشير الخطأ **401** عادةً إلى أن الخدمة لم تقبل الرمز المميز: تحقق من تسجيل الدخول والمستأجر ونقطة نهاية المشروع وجمهور الرمز المميز في [التحقق من الإعداد](#verify-your-setup). أما الخطأ **403** بعد الحصول على الرمز المميز بنجاح، فيعني عادةً أن الكيان الذي سجّل الدخول يفتقر إلى دور **Foundry User** في ذلك المشروع. تحقق من التعيين الفعلي ونطاقه ووقت انتشاره قبل إعادة المحاولة. نجاح استدعاء مباشر لنموذج Azure OpenAI لا يثبت امتلاك حق الوصول إلى Foundry Agent Service.

### تعمل الوحدة الطرفية، لكن دفتر الملاحظات لا يعمل

في VS Code، استخدم **Select Kernel** لاختيار بيئة Python التي ثبّت فيها `requirements.txt`. تحقق من `import sys; print(sys.executable)` في دفتر الملاحظات إن لم تكن متأكدًا. قد تختلف جلسات CLI بين الوحدة الطرفية المحلية والنواة البعيدة وCodespace. سجّل الدخول من البيئة التي تعمل فيها النواة، وتحقق من عدم وجود متغيرات صدفة قديمة تتجاوز `.env`، ثم أعد تشغيل النواة وأعد التشغيل بدءًا من الخلية الأولى. قد يختلف حساب Azure في VS Code عن `az account show`؛ إذ تستخدم دفاتر الملاحظات هذه الأخير عن قصد.

إذا كانت عينة أخرى تستخدم `DefaultAzureCredential`, [سلسلة بيانات الاعتماد الخاصة بها،](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) فقد تختار قبل CLI كيان خدمة مهيأً في البيئة أو هوية مُدارة أو هوية VS Code مخزنة مؤقتًا. تحقق من الهوية التي لديها دور المشروع. في تمرين محلي يعتمد على CLI، استخدم `AzureCliCredential` بدلًا من تعيين الأذونات لهوية غير مقصودة.

### تعذّر فتح نافذة تسجيل الدخول على Windows أو عن بُعد

في حال حدوث خطأ في Windows Web Account Manager (WAM) ، جرّب تسجيل الدخول عبر المتصفح: شغّل `az config set core.enable_broker_on_windows=false`، ثم `az login --tenant "<tenant-id>"`. أعد تعيين الخيار إلى `true` لاستعادة WAM. في Codespaces أو SSH أو أي بيئة أخرى لا يتوفر فيها متصفح، شغّل `az login --tenant "<tenant-id>" --use-device-code` **في الوحدة الطرفية البعيدة** واتبع التعليمات. راجع [تسجيل الدخول التفاعلي إلى Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### أخطاء التحقق من شهادات SSL على macOS

إذا كنت تستخدم macOS وواجهت خطأً مثل:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

هذه مشكلة معروفة في Python على macOS، إذ لا تثق شهادات SSL الخاصة بالنظام تلقائيًا. جرّب الحلول التالية بالترتيب:

**الخيار 1: تشغيل برنامج Install Certificates النصي الخاص بـ Python (موصى به)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**الخيار 2: تثبيت واستخدام `truststore`**

```bash
pip install truststore
```

ثم أضف ما يلي في أعلى دفتر الملاحظات أو البرنامج النصي قبل إجراء أي اتصالات بالشبكة:

```python
import truststore
truststore.inject_into_ssl()
```

## هل واجهت مشكلة؟

إذا واجهت أي مشكلات أثناء تشغيل هذا الإعداد، فانضم إلى <a href="https://discord.gg/kzRShWzttr" target="_blank">مجتمع Azure AI على Discord</a> أو <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">أنشئ مشكلة</a>.

## الدرس التالي

أنت الآن جاهز لتشغيل التعليمات البرمجية لهذه الدورة. نتمنى لك تعلمًا ممتعًا عن عالم وكلاء الذكاء الاصطناعي! 

[مقدمة إلى وكلاء الذكاء الاصطناعي وحالات استخدامهم](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->