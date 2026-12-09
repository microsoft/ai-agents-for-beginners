# إعداد الدورة

## مقدمة

يتناول هذا الدرس كيفية تشغيل نماذج التعليمات البرمجية في هذه الدورة.

## انضم إلى المتعلمين الآخرين واحصل على المساعدة

قبل البدء في استنساخ مستودعك، انضم إلى [قناة AI Agents For Beginners على Discord](https://aka.ms/ai-agents/discord) للحصول على المساعدة في الإعداد، أو طرح أسئلة حول الدورة، أو التواصل مع متعلمين آخرين.

## استنساخ هذا المستودع أو إنشاء نسخة متفرعة منه

للبدء، يرجى استنساخ مستودع GitHub أو إنشاء نسخة متفرعة منه. سيمنحك ذلك نسختك الخاصة من مواد الدورة لتتمكن من تشغيل التعليمات البرمجية واختبارها وتعديلها!

يمكنك فعل ذلك بالنقر على رابط <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">إنشاء نسخة متفرعة من المستودع</a>

من المفترض أن تجد الآن نسختك المتفرعة من هذه الدورة على الرابط التالي:

![المستودع المتفرع](../../../translated_images/ar/forked-repo.33f27ca1901baa6a.webp)

### الاستنساخ السطحي (موصى به لورشة العمل / Codespaces)

  >قد يكون المستودع الكامل كبيرًا (~3 غيغابايت) عند تنزيل السجل الكامل وجميع الملفات. إذا كنت تحضر ورشة العمل فقط أو تحتاج إلى بضعة مجلدات دروس فقط، فإن الاستنساخ السطحي (أو الاستنساخ المتفرق) ينزّل بيانات أقل بكثير.

#### استنساخ سطحي سريع — الحد الأدنى من السجل وجميع الملفات

استبدل `<your-username>` في الأوامر أدناه بعنوان URL الخاص بنسختك المتفرعة (أو عنوان URL للمستودع الأصلي إن كنت تفضل ذلك).

لاستنساخ أحدث سجل للتثبيتات فقط (تنزيل صغير):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

لاستنساخ فرع محدد:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### استنساخ جزئي (متفرق) — الحد الأدنى من كائنات الملفات والمجلدات المحددة فقط

يستخدم هذا الاستنساخ الجزئي وsparse-checkout (يتطلب Git 2.25+، ويُوصى بإصدار حديث من Git يدعم الاستنساخ الجزئي):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

انتقل إلى مجلد المستودع:

```bash
cd ai-agents-for-beginners
```

ثم حدد المجلدات التي تريدها (يوضح المثال أدناه مجلدين):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

بعد الاستنساخ والتحقق من الملفات، إذا كنت تحتاج إلى الملفات فقط وتريد تحرير مساحة (من دون سجل git)، يرجى حذف بيانات المستودع الوصفية (💀إجراء لا رجعة فيه — ستفقد جميع وظائف Git):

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

- في الطرفية داخل codespace الذي أنشأته حديثًا، شغّل أحد أوامر الاستنساخ السطحي/أو المتفرق أعلاه لجلب مجلدات الدروس التي تحتاج إليها فقط إلى مساحة عمل Codespace.
- اختياري: بعد الاستنساخ داخل Codespaces، احذف .git لاستعادة مساحة إضافية (راجع أوامر الحذف أعلاه).
- ملاحظة: إذا كنت تفضل فتح المستودع مباشرةً في Codespaces (من دون استنساخ إضافي)، فاعلم أن Codespaces سيُنشئ بيئة devcontainer وقد يخصص موارد أكثر مما تحتاج إليه.

#### نصائح

- استبدل دائمًا عنوان URL للاستنساخ بعنوان نسختك المتفرعة إذا أردت التعديل/أو تثبيت التغييرات.
- إذا احتجت لاحقًا إلى مزيد من السجل أو الملفات، يمكنك جلبها أو تعديل sparse-checkout ليشمل مجلدات إضافية.

## تشغيل التعليمات البرمجية

تقدم هذه الدورة مجموعة من دفاتر Jupyter التي يمكنك تشغيلها لاكتساب خبرة عملية في بناء وكلاء الذكاء الاصطناعي.

تستخدم دفاتر Foundry **Microsoft Agent Framework (MAF)**. `FoundryChatClient` يرسل الطلبات إلى **Responses API في مشروع Foundry الخاص بك**. يعمل الوكيل وأدوات Python الخاصة به داخل النواة؛ واستدعاء `as_agent()` لا ينشر وكيلاً مستضافًا.

تنطبق التعليمات أدناه على دفاتر `*-python-agent-framework.ipynb` . أما نماذج Python الأخرى، بما فيها دفاتر Azure OpenAI المنفصلة ودفاتر النماذج المحلية، فلها متطلباتها الخاصة.

## المتطلبات

- Python 3.12 أو أحدث
  - **ملاحظة**: إذا لم يكن Python3.12 مثبتًا لديك، فتأكد من تثبيته. ثم أنشئ بيئة venv باستخدام python3.12 لضمان تثبيت الإصدارات الصحيحة من ملف requirements.txt.
  
    >مثال

    أنشئ دليل بيئة venv لـ Python:

    ```bash
    python -m venv venv
    ```

    ثم فعّل بيئة venv لنظام:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 أو أحدث: لتشغيل نماذج التعليمات البرمجية التي تستخدم .NET، تأكد من تثبيت [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) أو إصدار أحدث. ثم تحقق من إصدار .NET SDK المثبت لديك:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — مطلوب للمصادقة. ثبّته من [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **اشتراك Azure** — للوصول إلى Microsoft Foundry وMicrosoft Foundry Agent Service.
- **مشروع Microsoft Foundry** — مشروع يتضمن نموذجًا منشورًا (مثل `gpt-5-mini`). راجع [الخطوة 1](#step-1-create-a-microsoft-foundry-project) أدناه.

أدرجنا ملف `requirements.txt` في المجلد الجذر لهذا المستودع، ويحتوي على جميع حزم Python المطلوبة لتشغيل نماذج التعليمات البرمجية.

يمكنك تثبيتها بتشغيل الأمر التالي في الطرفية من المجلد الجذر للمستودع:

```bash
pip install -r requirements.txt
```

نوصي بإنشاء بيئة Python افتراضية لتجنب أي تعارضات ومشكلات.

## إعداد VSCode

تأكد من استخدام الإصدار الصحيح من Python في VSCode.

![صورة](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## إعداد Microsoft Foundry وMicrosoft Foundry Agent Service

### الخطوة 1: إنشاء مشروع Microsoft Foundry

تحتاج إلى **مشروع** في Microsoft Foundry يتضمن نموذجًا منشورًا لتشغيل الدفاتر. إذا كان لديك حق الوصول إلى مشروع بالفعل، فانتقل إلى الخطوة 2. وإلا، فأنشئ المشروع في واجهة Microsoft Foundry الحالية؛ لا حاجة إلى مركز.

1. انتقل إلى [ai.azure.com](https://ai.azure.com) وسجّل الدخول باستخدام حساب Azure الخاص بك.
2. حدد **Create project** واتبع التعليمات لإنشاء مشروعك.
3. في المشروع، انتقل إلى **Build** → **Models**, ثم حدد نموذجًا مدعومًا وانشره.

### الخطوة 2: الحصول على نقطة نهاية المشروع واسم توزيع النموذج

من مشروعك في بوابة Microsoft Foundry:

- **نقطة نهاية المشروع** — انتقل إلى صفحة **Overview** وانسخ عنوان URL لنقطة النهاية.

![سلسلة اتصال المشروع](../../../translated_images/ar/project-endpoint.8cf04c9975bbfbf1.webp)

- **اسم توزيع النموذج** — انتقل إلى **Build** → **Models**, ثم حدد النموذج المنشور ودوّن اسم توزيعه.

### الخطوة 3: تسجيل الدخول إلى Azure باستخدام `az login`

شغّل `az login` في طرفية **على الجهاز أو في Codespace الذي يشغّل نواة Jupyter**. اختر الاشتراك الذي يحتوي على المشروع من الخطوة 1.

#### حسابات Microsoft الشخصية

يمكن لحساب Microsoft شخصي (مثل `@hotmail.com` أو `@outlook.com`) مرتبط باشتراك Azure مجاني أو بنظام الدفع حسب الاستخدام استخدام هذه الدفاتر. أنت **لا** تحتاج إلى حساب عمل أو مؤسسة تعليمية أو مستأجر جديد. اشتراكك مرتبط بالفعل بمستأجر Microsoft Entra، يُسمى غالبًا **Default Directory**. ما زلت بحاجة إلى توزيع نموذج وحصة متاحين؛ وقد تترتب رسوم على استدعاءات النموذج.

في بوابة Azure، انتقل إلى الدليل الذي يحتوي على اشتراكك وانسخ **Microsoft Entra ID → Overview → Tenant ID**. إذا كان الاشتراك الصحيح محددًا بالفعل في CLI، فإن `az account show --query tenantId -o tsv` يعرض المعرّف نفسه. استبدل العناصر النائبة أدناه (بما فيها الأقواس الزاوية):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **لماذا `az login`?** تستخدم هذه الدفاتر `AzureCliCredential` لذلك تستخدم هوية CLI التي اخترتها، لا حسابًا آخر مخزنًا مؤقتًا في محررك. لا يلزم مفتاح API للنموذج. في العادة **لا** تُمرّر `--scope`: تطلب SDK رمزًا مميزًا للخدمة. إذا طلب منك CLI صراحةً تسجيل الدخول مجددًا لجمهور Foundry، فاستخدم `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. احتفظ بالبادئة `https://` .

#### منح المتعلم حق الوصول إلى المشروع

لتشغيل هذه الدفاتر على توزيع موجود، استخدم دور **Foundry User** (المسمى سابقًا **Azure AI User**) في **مشروع Foundry**, أو أذونات مستوى البيانات المكافئة الموروثة من المورد الأصلي. يدعم هذا الدور استدلال المشروع وبناء الوكلاء. لا يمنح إذن عرض مورد Azure أو إدارته وحده حق الوصول إلى مستوى البيانات. يُعد إنشاء مشروع ونشر نموذج في الخطوة 1 مهمتين إداريتين منفصلتين.

في **Access control (IAM)**, بالمشروع، تحقق من صلاحية وصول المتعلم قبل إضافة دور. إذا لزم الأمر، اطلب من شخص لديه إذن تعيين الأدوار في ذلك النطاق (مثل **Owner** في ذلك النطاق) تشغيل الأمر التالي. استخدم **معرّف كائن المستخدم الخاص بالمتعلم في مستأجر المشروع**, وليس بريده الإلكتروني أو معرّف المستأجر أو معرّف الاشتراك. يمكن للمتعلم الحصول عليه بعد تسجيل الدخول باستخدام `az ad signed-in-user show --query id -o tsv`. انسخ **معرّف مورد** (الذي ينتهي بـ `/accounts/<account>/projects/<project>`) الكامل للمشروع في Azure من خصائصه في البوابة؛ وهو **ليس** نقطة نهاية HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

هذا هو معرّف الدور الثابت الموصى به في [Microsoft Learn: التحكم في الوصول المستند إلى الأدوار لـ Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). انتظر بضع دقائق حتى يسري تعيين الدور الجديد.

### الخطوة 4: إنشاء ملف `.env` الخاص بك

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
| `AZURE_AI_PROJECT_ENDPOINT` | بوابة Foundry → مشروعك → صفحة **Overview** في المشروع |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | بوابة Foundry → **Build** → **Models** → اسم توزيع النموذج المنشور |
| `AZURE_TENANT_ID` (اختياري) | اضبطه على معرّف المستأجر من الخطوة 3 لتقييد طلبات الرموز المميزة بدليل المشروع. اتركه غير مضبوط لاستخدام دليل CLI النشط. |

هذا كل ما يلزم لمعظم الدروس! ستجري الدفاتر المصادقة تلقائيًا عبر جلسة `az login` الخاصة بك.

### الخطوة 5: تثبيت تبعيات Python

```bash
pip install -r requirements.txt
```

شغّل هذا داخل البيئة الافتراضية التي أنشأتها سابقًا، ثم حدد تلك البيئة كنواة Jupyter للدفتر.

### التحقق من الإعداد

- [ ] شغّل `az account show` في بيئة النواة. تحقق من `tenantId` والاشتراك `id` بمقارنتهما بالدليل والاشتراك المعروضين لمشروع Foundry في بوابة Azure.
- [ ] شغّل `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. ظهور طابع زمني يعني أن Entra أصدر رمزًا مميزًا لـ Foundry؛ ويتجنب الاستعلام طباعة الرمز نفسه. هذا **لا** يختبر أذونات المشروع.
- [ ] افتح مورد Foundry ومشروعه في ذلك الاشتراك. قارن **Overview → Project endpoint** مع `AZURE_AI_PROJECT_ENDPOINT` في ملف `.env`الخاص بك، بما في ذلك اسم مضيف الحساب و `/api/projects/<project-name>`. تحقق من اسم التوزيع في المشروع نفسه. لا يحدد عنوان URL وحده الاشتراك أو المستأجر.
- [ ] بعد تشغيل `az login`, `az account set` أو تعديل `.env` ، أعد تشغيل نواة Jupyter، ثم شغّل الدفتر بدءًا من الخلية الأولى. تتحقق الفحوصات الأولية من التكوين والحصول على الرمز المميز؛ ويتحقق التشغيل الأول للوكيل من الوصول إلى الخدمة. لا تشارك الرموز المميزة أو مخرجات الحساب غير المحجوبة عند طلب المساعدة.

## إعداد اختياري: Foundry IQ (Azure AI Search؛ الدرسان 5 و16)

يستخدم الدرسان 5 و16 **قاعدة معرفة في الذاكرة** افتراضيًا. لا يتصل الدرس 5 بخدمة Search مطلقًا. ينتقل الدرس 16 إلى فهرس موجود فقط عند ضبط **كل من** `AZURE_SEARCH_SERVICE_ENDPOINT` و `AZURE_SEARCH_API_KEY` . وهو يستعلم عن الفهرس فقط، لذا استخدم **مفتاح استعلام**, وليس مفتاح مسؤول. راجع [المتطلبات الأساسية للدرس 16](../16-deploying-scalable-agents/README.md#prerequisites) للاطلاع على حقول الفهرس.

تنطبق خطوات RBAC أدناه على دليل إنشاء الفهرس المنفصل والتعليمات البرمجية الخاصة بك. تخطّها لدفاتر الدروس؛ فهي لا تفعّل Search بلا مفاتيح في الدرس 16.

1. **فعّل التحكم في الوصول المستند إلى الأدوار** على خدمة البحث الخاصة بك:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **عيّن لنفسك الأدوار المطلوبة** (إنشاء الفهارس/تحميل الفهارس والاستعلام عنها):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **أضف نقطة النهاية** إلى ملف `.env` الخاص بك:

| المتغير | مكان العثور عليه |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | بوابة Azure → مورد **Azure AI Search** الخاص بك → **Overview** → URL |
| `AZURE_SEARCH_API_KEY` | لتكامل الدرس 16 الاختياري: بوابة Azure → خدمة البحث الخاصة بك → **Settings** → **Keys** → **Manage query keys** |

> **لماذا نستخدم الوصول بلا مفاتيح?** تمنح مفاتيح المسؤول حق الكتابة الكامل إلى خدمة البحث وقد تتسرب عبر ملفات `.env` . مع RBAC، تُستخدم هوية `az login` بدلاً منها — وهو نمط Entra ID نفسه للوصول بلا مفاتيح الذي تستخدمه دفاتر الدورة (عبر `AzureCliCredential` / `DefaultAzureCredential`). راجع [الاتصال بـ Azure AI Search باستخدام الأدوار](https://learn.microsoft.com/azure/search/search-security-rbac).

راجع [دليل إعداد Azure AI Search](./AzureSearch.md) للاطلاع على نماذج كاملة لإنشاء الفهارس باستخدام Python و.NET.

## إعداد إضافي للدفاتر التي تستدعي Azure OpenAI مباشرةً

يستخدم متغير Azure OpenAI في الدرس 2 ودفتر ملاحظات رسالة النظام في الدرس 6 **Azure OpenAI** مباشرةً بدلًا من المرور عبر مشروع Foundry. عيّن المتغيرات التالية للعينات التي تستخدمها فقط؛ فهي غير مطلوبة لـ `*-python-agent-framework.ipynb`.

| المتغير | أين تجده |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | مدخل Azure → مورد **Azure OpenAI** الخاص بك → **Keys and Endpoint** → Endpoint (مثلًا `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | اسم النموذج الذي نشرتَه (مثلًا `gpt-5-mini`) والذي يدعم Responses API |
| `AZURE_OPENAI_API_KEY` | اختياري — فقط إذا كنت تستخدم المصادقة المستندة إلى مفتاح بدلًا من `az login` / Entra ID |

> تستخدم Responses API نقطة النهاية المستقرة `/openai/v1/`، لذلك لا يلزم `api-version`. سجّل الدخول باستخدام `az login` لاستخدام مصادقة Entra ID بدون مفتاح.

## موفّر بديل: MiniMax (متوافق مع OpenAI)

توفّر [MiniMax](https://platform.minimaxi.com/) نماذج ذات سياق كبير (حتى 204K رمزًا) عبر واجهة API متوافقة مع OpenAI. وبما أن `OpenAIChatClient` الخاص بـ Microsoft Agent Framework يعمل مع أي نقطة نهاية متوافقة مع OpenAI، يمكنك استخدام MiniMax كبديل مباشر للدروس التي تستخدم `OpenAIChatClient`.

أضف هذه المتغيرات إلى ملف `.env`:

| المتغير | أين تجده |
|----------|-----------------|
| `MINIMAX_API_KEY` | [منصة MiniMax](https://platform.minimaxi.com/) → API Keys |
| `MINIMAX_BASE_URL` | استخدم `https://api.minimax.io/v1` (القيمة الافتراضية) |
| `MINIMAX_MODEL_ID` | اسم النموذج المراد استخدامه (مثلًا `MiniMax-M3`) |

**نماذج مثال**: `MiniMax-M3` (موصى به)، `MiniMax-M2.7`، `MiniMax-M2.7-highspeed` (استجابات أسرع). قد تتغير أسماء النماذج وتوفّرها بمرور الوقت، وقد يعتمد الوصول إلى نموذج معين على حسابك.

ستكتشف عينات التعليمات البرمجية التي تستخدم `OpenAIChatClient` (مثل سير عمل حجز الفندق في الدرس 14) إعداد MiniMax الخاص بك تلقائيًا وتستخدمه عند تعيين `MINIMAX_API_KEY`.

## موفّر بديل: Novita AI (متوافق مع OpenAI)

توفّر [Novita AI](https://novita.ai/llm-api) واجهة API متوافقة مع OpenAI لنماذج LLM مفتوحة المصدر ونماذج الحدود (DeepSeek وLlama وQwen وغيرها). وبما أن `OpenAIChatClient` الخاص بـ Microsoft Agent Framework يعمل مع أي نقطة نهاية متوافقة مع OpenAI، يمكنك استخدام Novita AI كبديل مباشر لـ Azure OpenAI أو OpenAI.

أضف هذه المتغيرات إلى ملف `.env`:

| المتغير | أين تجده |
|----------|-----------------|
| `NOVITA_API_KEY` | [لوحة معلومات Novita AI](https://novita.ai/settings/key-management) → API Keys |
| `NOVITA_BASE_URL` | استخدم `https://api.novita.ai/openai/v1` (القيمة الافتراضية) |
| `NOVITA_MODEL_ID` | اسم النموذج المراد استخدامه (مثلًا `moonshotai/kimi-k3`) |

**نماذج مثال**: `moonshotai/kimi-k3`، `zai-org/glm-5.2`، `deepseek/deepseek-v4-flash-0731`. تستضيف Novita AI أيضًا العديد من عائلات النماذج الأخرى مفتوحة المصدر (Llama وQwen وGLM وغيرها) — راجع [مكتبة نماذج Novita AI](https://novita.ai/llm-api) للاطلاع على القائمة الحالية للنماذج المتاحة ومعرّفاتها.

لا تستهلك العينات الحالية متغيرات `NOVITA_*` تلقائيًا. لاستخدام Novita AI، مرّر هذه القيم صراحةً عند إنشاء `OpenAIChatClient` في العينة التي تشغّلها.

## موفّر بديل: Foundry Local (تشغيل النماذج على الجهاز)

[Foundry Local](https://foundrylocal.ai) بيئة تشغيل خفيفة تنزّل نماذج اللغة وتديرها وتقدّمها **بالكامل على جهازك** من خلال واجهة API متوافقة مع OpenAI — دون الحاجة إلى السحابة.

وبما أن `OpenAIChatClient` الخاص بـ Microsoft Agent Framework يعمل مع أي نقطة نهاية متوافقة مع OpenAI، فإن Foundry Local بديل محلي مباشر لـ Azure OpenAI.

**1. تثبيت Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. تنزيل نموذج وتشغيله** (يبدأ هذا أيضًا الخدمة المحلية):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. تثبيت حزمة Python SDK** المستخدمة لتحميل النموذج وبدء نقطة النهاية المحلية:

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

> **ملاحظة:** يوفّر Foundry Local نقطة نهاية **Chat Completions** متوافقة مع OpenAI. استخدمها للتطوير المحلي والسيناريوهات غير المتصلة بالإنترنت. للاستفادة من مجموعة ميزات **Responses API** الكاملة (المحادثات ذات الحالة وغيرها)، استخدم Azure OpenAI أو مشروع Microsoft Foundry.

## إعداد إضافي للدرس 8 (سير عمل Bing Grounding)

تستخدم عينة سير العمل الشرطي في الدرس 8 **Grounding with Bing Search**. وتتطلب مورد Bing منفصلًا ومدفوعًا ومتصلًا بمشروع Foundry، بالإضافة إلى نشر نموذج يدعم الأداة. اطلب من مسؤول المشروع توفير المورد وتوصيله؛ ولا يحتاج مستخدمو دفاتر الملاحظات في الاستخدام اليومي إلا إلى الإذن باستخدام اتصال المشروع الموجود. راجع [إرساء الوكلاء باستخدام أدوات Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) لمعرفة خطوات الإعداد الحالية.

عيّن هذا المتغير في `.env` إذا كنت تخطط لتشغيل العينة:

| المتغير | أين تجده |
|----------|-----------------|
| `BING_CONNECTION_ID` | في مشروع Foundry، افتح **Connections**، وحدد اتصال Bing Search، وانسخ معرّف اتصال المشروع الكامل. راجع [دليل إعداد Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## استكشاف الأخطاء وإصلاحها

### «فشلت المصادقة مقابل المستأجر» أو أخطاء AADSTS

تحقق من دليل المشروع، ثم شغّل `az login --tenant "<tenant-id>"` وحدد اشتراكه مرة أخرى. إذا عيّنت `AZURE_TENANT_ID`، فيجب أن تكون قيمته مطابقة. أكمل أي مطالبة تفاعلية للمصادقة متعددة العوامل أو الموافقة. إذا استمر الخطأ، فاستخدم رمز AADSTS المحدد لتشخيصه؛ إذ إن إنشاء دليل جديد لا يمنحك إمكانية الوصول إلى المشروع الموجود.

### 401 أو 403 PermissionDenied

يعني الخطأ **401** عادةً أن الخدمة لم تقبل الرمز المميز: تحقق من تسجيل الدخول والمستأجر ونقطة نهاية المشروع والجمهور المستهدف للرمز في [التحقق من إعدادك](#verify-your-setup). أما الخطأ **403** بعد الحصول على الرمز المميز بنجاح، فيعني عادةً أن الكيان الأساسي الذي سجّل الدخول يفتقر إلى دور **Foundry User** في ذلك المشروع. تحقّق من التعيين الفعلي والنطاق ووقت انتشار التغييرات قبل إعادة المحاولة. لا يثبت نجاح استدعاء مباشر لنموذج Azure OpenAI إمكانية الوصول إلى Foundry Agent Service.

### تعمل الوحدة الطرفية لكن دفتر الملاحظات لا يعمل

في VS Code، استخدم **Select Kernel** لاختيار بيئة Python التي ثبّت فيها `requirements.txt`. تحقّق من `import sys; print(sys.executable)` في دفتر الملاحظات إذا لم تكن متأكدًا. قد تختلف جلسات CLI في الوحدة الطرفية المحلية والنواة البعيدة وCodespace. سجّل الدخول في البيئة التي تعمل فيها النواة، وتحقق من وجود متغيرات صدفة قديمة تتجاوز `.env`، ثم أعد تشغيل النواة وأعِد التشغيل بدءًا من الخلية الأولى. قد يختلف حساب Azure في VS Code عن `az account show`؛ إذ تستخدم دفاتر الملاحظات هذه الأخير عمدًا.

إذا كانت عينة أخرى تستخدم `DefaultAzureCredential`، فقد تختار [سلسلة بيانات الاعتماد الخاصة بها](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) كيانًا أساسيًا للخدمة مُعدًّا في البيئة أو هوية مُدارة أو هوية VS Code مخزّنة مؤقتًا قبل CLI. تحقق من الهوية التي لديها دور المشروع. وفي تمرين محلي قائم على CLI، استخدم `AzureCliCredential` بدلًا من تعيين الأذونات لهوية غير مقصودة.

### تعذّر فتح نافذة تسجيل الدخول على Windows أو عن بُعد

عند حدوث خطأ في Windows Web Account Manager (WAM)، جرّب تسجيل الدخول عبر المتصفح: شغّل `az config set core.enable_broker_on_windows=false`، ثم `az login --tenant "<tenant-id>"`. أعد تعيين الخيار إلى `true` لاستعادة WAM. بالنسبة إلى Codespaces أو SSH أو أي بيئة أخرى لا يتوفر فيها متصفح، شغّل `az login --tenant "<tenant-id>" --use-device-code` **في الوحدة الطرفية البعيدة** واتبع تعليماته. راجع [تسجيل الدخول التفاعلي إلى Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### أخطاء التحقق من شهادة SSL على macOS

إذا كنت تستخدم macOS وواجهت خطأً مثل:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

هذه مشكلة معروفة في Python على macOS، حيث لا تُوثق شهادات SSL للنظام تلقائيًا. جرّب الحلول التالية بالترتيب:

**الخيار 1: تشغيل برنامج تثبيت الشهادات في Python (موصى به)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**الخيار 2: تثبيت `truststore` واستخدامه**

```bash
pip install truststore
```

ثم أضف ما يلي في أعلى دفتر الملاحظات أو البرنامج النصي قبل إجراء أي استدعاءات للشبكة:

```python
import truststore
truststore.inject_into_ssl()
```

## هل تعثرت في مكان ما؟

إذا واجهت أي مشكلات أثناء تشغيل هذا الإعداد، فانضم إلى <a href="https://discord.gg/kzRShWzttr" target="_blank">مجتمع Azure AI على Discord</a> أو <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">أرسل بلاغًا عن مشكلة</a>.

## الدرس التالي

أنت الآن جاهز لتشغيل التعليمات البرمجية لهذه الدورة. نتمنى لك تعلّم المزيد عن عالم وكلاء الذكاء الاصطناعي!

[مقدمة إلى وكلاء الذكاء الاصطناعي وحالات استخدام الوكلاء](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->