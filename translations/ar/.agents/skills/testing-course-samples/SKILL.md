---
name: testing-course-samples
---
# اختبار عينات الدورة التدريبية

تحقّق من أن دفاتر الدروس وعينات التعليمات البرمجية تعمل مباشرةً مع
Microsoft Foundry / إعداد Azure OpenAI. يتضمن المستودع مشغّلًا في
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) الذي
ينفّذ كل دفتر ملاحظات Python دون واجهة مستخدم ويطبع مصفوفة PASS/مصفوفة الإخفاقات.

## متى تستخدم
- "تحقّق من جميع دفاتر الملاحظات / والعينات مقابل اشتراكي في Azure."
- "أجرِ اختبارًا سريعًا للدورة بعد ترقية الحزم أو تغيير النماذج."
- "ما الدروس التي لا تزال تنجح / أو تفشل مباشرةً؟"

لا **تستخدم** هذا لإجراء AI Smoke Test في GitHub Action (الذي يتحقّق من *الوكلاء*
المستضافين — راجع [`tests/README.md`](../../../tests/README.md)). تشغّل هذه المهارة
دفاتر الملاحظات محليًا.

## المتطلبات الأساسية (تحقّق أولًا)
قبل بدء Python أو تثبيت التبعيات، راجع المشغّل و
محتويات كل دفتر ملاحظات تخطط لتنفيذه. استخدم `-List` لمعاينة التحديد
دون بدء Python. لا تنفّذ فروع PR لم تراجعها أو نسخًا مستنسخة تم العبث بها
في بيئة تحتوي على بيانات اعتماد.

1. **Python 3.12+** مع تبعيات الدورة التدريبية: `python -m pip install -r requirements.txt`
   بالإضافة إلى المنفّذ: `python -m pip install nbconvert ipykernel`.
2. **`.env` في جذر المستودع** (انسخ من [`.env.example`](../../../../../.env.example)) مع الحد الأدنى التالي:
   - `AZURE_AI_PROJECT_ENDPOINT` — نقطة نهاية مشروع Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — عملية نشر غير مهملة (مثل `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) و `AZURE_OPENAI_DEPLOYMENT`
     للدروس التي تستدعي Azure OpenAI مباشرةً (الدرس 06، و02-azure-openai، وتسليم 14/حلقة تدخل بشري).
3. **`az login`** مكتمل — تصادق العينات باستخدام `AzureCliCredential` (Entra ID، دون مفتاح).
4. تحقّق من وجود عملية نشر النموذج:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## تشغيل عملية التحقّق
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
يتوقف التنفيذ بأمان في غياب `-TrustSelectedNotebooks` ومحدد
(`-Filter`, `-Only`، أو `-All`). `-All` لا يمكن دمجهما مع عوامل تصفية التحديد.
عوامل التصفية محددات اختيار ملائمة، وليست حدودًا أمنية؛ إذ يمكن أن تؤدي أحرف البدل العامة إلى
تضمين دفاتر ملاحظات أُضيفت حديثًا. راجع المحتوى المحدد، لا أسماء الملفات فحسب.

إقرار الثقة **ليس بيئة معزولة**, أو فحصًا للتوقيع أو ضمانًا بأن
تشغيل تعليمات دفتر الملاحظات البرمجية يتم بصلاحيات المستخدم، ويمكنها الوصول إلى
الملفات القابلة للقراءة (بما في ذلك `.env`)ومتغيرات البيئة الموروثة وموارد الشبكة
وبيانات اعتماد Azure المتاحة. لا يثبت دفتر ملاحظات متعقّب أو شجرة Git نظيفة موثوقية المحتوى.
يمكن لمشغّل عُدّل على نحو ضار إزالة الحاجز الذي يفرضه بنفسه.
استخدم مشغّلًا موثوقًا وعزلًا مفروضًا بشكل منفصل، دون بيانات اعتماد أو
نقاط تحميل حساسة، إذا احتجت إلى فحص تعليمات برمجية غير موثوقة فعلًا أو تنفيذها.

يكتب البرنامج النصي نسخًا منفذة وسجلات لكل دفتر ملاحظات، و `results.json` إلى
`$env:TEMP\aiab-nbval` ويخرج برمز يساوي عدد حالات الإخفاق.

الإخفاقات المؤقتة (حدود معدل HTTP 429 في الاشتراكات المشتركة، أو تعثّر عابر في
`AzureCliCredential` الرمز المميز، أو انتهاء المهلة) تُعاد المحاولة تلقائيًا
(`-Retries`(القيمة الافتراضية 2)، مع `-RetryDelaySeconds` تأخير متزايد (القيمة الافتراضية 20))إذا كانت
عملية نشر النموذج تتعرض باستمرار لأخطاء 429، فتحقّق من حصة GlobalStandard
TPM للاشتراك (`az cognitiveservices usage list -l <region>`) — فزيادة سعة عملية نشر واحدة
لا تفيد عندما تكون *حصة الاشتراك* مستنفدة.

## تفسير النتائج
- `PASS` — اكتمل تشغيل دفتر الملاحظات من البداية إلى النهاية دون أخطاء في الخلايا.
- `FAIL` — يُعرض السطر `*Error` / `*Exception` الأول؛ افتح الملف المطابق
  `log_*.txt` في مجلد المخرجات للاطلاع على التتبّع الكامل للمكدس.
- يظل إخفاق دفتر ملاحظات واحد محدودًا بـ `-Timeout` (كل خلية)لذا فإن تعلّق خلية
  ضمن حلقة تدخل بشري يظهر على شكل `StdinNotImplementedError` بدلًا من أن يعلّق التنفيذ.

## الدروس التي تتطلب موارد إضافية (يُتوقع أن تفشل دونها)
| الدرس | المتطلب الإضافي |
|--------|-------------------|
| 05 الاسترجاع المعزّز التوليدي الوكيلي | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`، مفتاح) — يتضمن مسارًا احتياطيًا يعمل في الذاكرة |
| 11 MCP / GitHub | خادم GitHub MCP + PAT |
| 13 الذاكرة (cognee) | `cognee` تم إعداده باستخدام موفّر نموذج |
| 15 استخدام المتصفح | متصفحات Playwright مثبتة (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 الوكيل المحلي | بيئة تشغيل Foundry Local + نموذج Qwen تم تنزيله (على الجهاز، دون سحابة) |
| `*-dotnet-*` دفاتر الملاحظات | نواة .NET Interactive (مستبعدة افتراضيًا؛ استخدم `-IncludeDotnet`) |

## إعداد التقرير
لخّص النتائج في جدول PASS//FAIL مجمّع حسب الدرس. افصل حالات التراجع الحقيقية
(البرمجية/وأخطاء الإعدادات الواجب إصلاحها) عن نواقص البيئة (غياب Search/Foundry Local/PAT),
واستشهد بدفتر الملاحظات الذي أخفق `log_*.txt` لكل إخفاق حقيقي.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->