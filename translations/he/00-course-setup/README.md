# הגדרת הקורס

## מבוא

בשיעור הזה נלמד כיצד להריץ את דוגמאות הקוד של הקורס.

## הצטרפו ללומדים אחרים וקבלו עזרה

לפני שתתחילו לשכפל את המאגר שלכם, הצטרפו לערוץ [AI Agents For Beginners ב-Discord](https://aka.ms/ai-agents/discord) כדי לקבל עזרה בהגדרה, לשאול שאלות על הקורס או ליצור קשר עם לומדים אחרים.

## שכפול או יצירת Fork למאגר הזה

כדי להתחיל, שכפלו את מאגר GitHub או צרו לו Fork. כך תהיה לכם גרסה משלכם של חומרי הקורס, שתוכלו להריץ, לבדוק ולשנות!

אפשר לעשות זאת בלחיצה על הקישור אל <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">יצירת Fork למאגר</a>

כעת אמורה להיות לכם גרסת Fork משלכם של הקורס בקישור הבא:

![מאגר לאחר יצירת Fork](../../../translated_images/he/forked-repo.33f27ca1901baa6a.webp)

### שכפול רדוד (מומלץ לסדנה / Codespaces)

  >המאגר המלא עשוי להיות גדול (~3 GB) כשמורידים את כל ההיסטוריה ואת כל הקבצים. אם אתם משתתפים רק בסדנה או זקוקים רק לתיקיות של כמה שיעורים, שכפול רדוד (או שכפול דליל) מורידים הרבה פחות.

#### שכפול רדוד מהיר — היסטוריה מינימלית, כל הקבצים

החליפו את `<your-username>` בפקודות שלהלן בכתובת ה-URL של ה-Fork שלכם (או בכתובת ה-URL של המאגר המקורי, אם תעדיפו).

כדי לשכפל רק את היסטוריית ה-commit העדכנית ביותר (הורדה קטנה):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

כדי לשכפל ענף מסוים:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### חלקי (דליל) שכפול — אובייקטים בינאריים מינימליים ותיקיות נבחרות בלבד

הפעולה משתמשת בשכפול חלקי וב-sparse-checkout (נדרשת Git 2.25 ואילך; מומלץ להשתמש ב-Git מודרני עם תמיכה בשכפול חלקי):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

עברו לתיקיית המאגר:

```bash
cd ai-agents-for-beginners
```

לאחר מכן ציינו אילו תיקיות תרצו (בדוגמה שלהלן מוצגות שתי תיקיות):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

לאחר השכפול ואימות הקבצים, אם אתם זקוקים רק לקבצים ורוצים לפנות מקום (ללא היסטוריית Git), מחקו את המטא-נתונים של המאגר (💀 בלתי הפיך — תאבדו את כל הפונקציונליות של Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### שימוש ב-GitHub Codespaces (מומלץ כדי להימנע מהורדות גדולות למחשב המקומי)

- צרו Codespace חדש עבור המאגר הזה דרך [ממשק המשתמש של GitHub](https://github.com/codespaces).  

- במסוף של ה-Codespace החדש שנוצר, הריצו אחת מפקודות השכפול הרדוד או/השכפול הדליל שלמעלה כדי להביא לסביבת העבודה של Codespace רק את תיקיות השיעורים הדרושות לכם.
- אופציונלי: לאחר השכפול בתוך Codespaces, הסירו את .git כדי לפנות מקום נוסף (עיינו בפקודות ההסרה שלמעלה).
- הערה: אם תעדיפו לפתוח את המאגר ישירות ב-Codespaces (ללא שכפול נוסף), שימו לב ש-Codespaces תגדיר את סביבת ה-devcontainer, וייתכן שעדיין תקצה יותר משאבים ממה שאתם צריכים.

#### טיפים

- החליפו תמיד את כתובת ה-URL של השכפול בכתובת ה-Fork שלכם אם תרצו לערוך ולבצע/commit.
- אם תזדקקו בהמשך להיסטוריה או לקבצים נוספים, תוכלו להביא אותם או לשנות את sparse-checkout כך שיכלול תיקיות נוספות.

## הרצת הקוד

הקורס כולל סדרת מחברות Jupyter שאפשר להריץ כדי להתנסות מעשית בבניית סוכני AI.

מחברות Foundry משתמשות ב- **Microsoft Agent Framework (MAF)**. `FoundryChatClient` שולח בקשות אל **Responses API בפרויקט Foundry שלכם**. הסוכן וכלי Python שלו פועלים בליבה; קריאה אל `as_agent()` אינה מפרסמת סוכן מתארח.

ההנחיות שלהלן חלות על מחברות `*-python-agent-framework.ipynb` . לדוגמאות Python אחרות, לרבות המחברות הנפרדות של Azure OpenAI ושל מודלים מקומיים, יש דרישות מקדימות משלהן.

## דרישות

- Python 3.12 ומעלה
  - **הערה**: אם Python 3.12 אינו מותקן אצלכם, הקפידו להתקין אותו. לאחר מכן צרו את סביבת ה-venv באמצעות python3.12 כדי לוודא שמותקנות הגרסאות הנכונות מתוך requirements.txt.
  
    >דוגמה

    יצירת תיקייה לסביבת venv של Python:

    ```bash
    python -m venv venv
    ```

    לאחר מכן הפעילו את סביבת venv עבור:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 ומעלה: עבור דוגמאות הקוד המשתמשות ב-.NET, הקפידו להתקין את [‎.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) או גרסה מאוחרת יותר. לאחר מכן בדקו את גרסת ה-.NET SDK המותקנת:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — נדרש לצורך אימות. התקינו מ- [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **מינוי Azure** — לצורך גישה אל Microsoft Foundry ואל Microsoft Foundry Agent Service.
- **פרויקט Microsoft Foundry** — פרויקט שבו נפרס מודל (למשל, `gpt-5-mini`). ראו את [שלב 1](#step-1-create-a-microsoft-foundry-project) בהמשך.

כללנו קובץ `requirements.txt` בשורש המאגר הזה, המכיל את כל חבילות Python הנדרשות להרצת דוגמאות הקוד.

אפשר להתקין אותן באמצעות הרצת הפקודה הבאה במסוף, בשורש המאגר:

```bash
pip install -r requirements.txt
```

מומלץ ליצור סביבה וירטואלית של Python כדי למנוע התנגשויות ובעיות.

## הגדרת VSCode

ודאו שאתם משתמשים בגרסה הנכונה של Python ב-VSCode.

![תמונה](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## הגדרת Microsoft Foundry ו-Microsoft Foundry Agent Service

### שלב 1: יצירת פרויקט Microsoft Foundry

כדי להריץ את המחברות דרוש לכם פרויקט Microsoft Foundry **פרויקט** שבו נפרס מודל. אם כבר יש לכם גישה לפרויקט כזה, דלגו לשלב 2. אחרת, צרו את הפרויקט בחוויית Microsoft Foundry הנוכחית; אין צורך ב-hub.

1. עברו אל [ai.azure.com](https://ai.azure.com) והתחברו באמצעות חשבון Azure שלכם.
2. בחרו **Create project** ופעלו לפי ההנחיות ליצירת הפרויקט.
3. בפרויקט, עברו אל **Build** → **Models**, בחרו מודל נתמך ופרסו אותו.

### שלב 2: אחזור נקודת הקצה של הפרויקט ושם פריסת המודל

בפרויקט שלכם בפורטל Microsoft Foundry:

- **נקודת הקצה של הפרויקט** — עברו אל הדף **Overview** והעתיקו את כתובת ה-URL של נקודת הקצה.

![מחרוזת החיבור של הפרויקט](../../../translated_images/he/project-endpoint.8cf04c9975bbfbf1.webp)

- **שם פריסת המודל** — עברו אל **Build** → **Models**, בחרו את המודל שפרסתם ורשמו את שם הפריסה שלו.

### שלב 3: התחברות ל-Azure באמצעות `az login`

הריצו `az login` במסוף **במחשב או ב-Codespace שמריץ את ליבת Jupyter שלכם**. בחרו את המינוי שמכיל את הפרויקט משלב 1.

#### חשבונות Microsoft אישיים

חשבון Microsoft אישי (כגון `@hotmail.com` או `@outlook.com`) עם מינוי Azure חינמי או בתשלום לפי שימוש יכול להשתמש במחברות האלה. לא **נדרש** חשבון עבודה או לימודים, וגם לא דייר חדש. המינוי שלכם כבר משויך לדייר Microsoft Entra, המכונה לעיתים **Default Directory**. עדיין דרושים פריסת מודל זמינה ומכסת שימוש; קריאות למודל עשויות להיות כרוכות בתשלום.

בפורטל Azure, עברו לספרייה שמכילה את המינוי שלכם והעתיקו את **Microsoft Entra ID → Overview → Tenant ID**. אם כבר נבחר המינוי הנכון ב-CLI, הפקודה `az account show --query tenantId -o tsv` תחזיר את אותו מזהה. החליפו את מצייני המיקום שלהלן (כולל הסוגריים הזוויתיים):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **למה `az login`?** המחברות האלה משתמשות ב- `AzureCliCredential` ולכן הן משתמשות בזהות ה-CLI שבחרתם, ולא בחשבון אחר שנשמר במטמון של עורך הקוד. אין צורך במפתח API של המודל. בדרך כלל אין **צורך** להעביר `--scope`: ה-SDK מבקש אסימון עבור השירות. אם ה-CLI מבקש במפורש להתחבר מחדש עבור קהל היעד של Foundry, השתמשו ב- `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. השאירו את הקידומת `https://` כפי שהיא.

#### הענקת גישה לפרויקט ללומד

כדי להריץ את המחברות האלה מול פריסה קיימת, השתמשו בתפקיד **Foundry User** (שנקרא בעבר **Azure AI User**) ב- **פרויקט Foundry**, או בהרשאות שקולות למישור הנתונים, שעוברות בירושה ממשאב האב שלו. תפקיד זה תומך בהסקה בפרויקט ובבניית סוכנים. הרשאה לצפייה במשאב Azure או לניהולו אינה מעניקה כשלעצמה גישה למישור הנתונים. יצירת פרויקט ופריסת מודל בשלב 1 הן משימות ניהול נפרדות.

בפרויקט, פתחו את **בקרת הגישה (IAM)**, ובדקו את הגישה של הלומד לפני הוספת תפקיד. במידת הצורך, בקשו ממישהו שיש לו הרשאה להקצות תפקידים בהיקף הזה (למשל, **Owner** בהיקף הזה) להריץ את הפקודה הבאה. השתמשו ב- **מזהה אובייקט המשתמש של הלומד בדייר של הפרויקט**, ולא בכתובת הדוא״ל שלו, במזהה הדייר או במזהה המינוי. הלומד יכול לקבל אותו לאחר ההתחברות באמצעות `az ad signed-in-user show --query id -o tsv`. העתיקו את מזהה משאב Azure המלא של הפרויקט **מזהה המשאב** (שמסתיים ב- `/accounts/<account>/projects/<project>`) מתוך מאפייני הפורטל שלו; זה **אינו** נקודת הקצה מסוג HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

זהו מזהה התפקיד היציב המומלץ ב- [Microsoft Learn: בקרת גישה מבוססת תפקידים עבור Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). הקצאה חדשה עשויה להיכנס לתוקף רק לאחר כמה דקות.

### שלב 4: יצירת קובץ `.env` קובץ

העתיקו את קובץ הדוגמה:

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

פתחו את `.env` ומלאו את שני הערכים האלה:

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | פורטל Foundry → הפרויקט שלכם → **Overview** דף |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | פורטל Foundry → **Build** → **Models** → שם הפריסה של המודל שפרסתם |
| `AZURE_TENANT_ID` (אופציונלי) | הגדירו את מזהה הדייר משלב 3 כדי להצמיד את בקשות האסימונים לספריית הפרויקט. השאירו ללא ערך כדי להשתמש בספריית ה-CLI הפעילה. |

זה הכול עבור רוב השיעורים! המחברות יאמתו את זהותכם באופן אוטומטי דרך הפעלת ה- `az login` שלכם.

### שלב 5: התקנת יחסי התלות של Python

```bash
pip install -r requirements.txt
```

הריצו זאת בתוך הסביבה הווירטואלית שיצרתם קודם, ואז בחרו בסביבה הזאת כליבת Jupyter של המחברת.

### אימות ההגדרה

- [ ] הריצו `az account show` בסביבה של הליבה. בדקו את `tenantId` ואת המינוי `id` מול הספרייה והמינוי המוצגים עבור פרויקט Foundry בפורטל Azure.
- [ ] הריצו `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. חותמת זמן מעידה ש-Entra הנפיקה אסימון Foundry; השאילתה נמנעת מהדפסת האסימון עצמו. פעולה זו אינה **בודקת** הרשאות לפרויקט.
- [ ] פתחו את משאב Foundry ואת הפרויקט של אותו מינוי. השוו את **Overview → Project endpoint** אל `AZURE_AI_PROJECT_ENDPOINT` ב- `.env`, כולל שם המארח של החשבון ו- `/api/projects/<project-name>`. בדקו את שם הפריסה באותו פרויקט. כתובת ה-URL לבדה אינה מזהה את המינוי או את הדייר.
- [ ] לאחר `az login`, `az account set` או `.env` עריכה, הפעילו מחדש את ליבת Jupyter, ואז הריצו את המחברת מהתא הראשון. בדיקות הקדם מאמתות את התצורה ואת קבלת האסימון; הרצת הסוכן הראשונה בודקת את הגישה לשירות. אל תשתפו אסימונים או פלט חשבון שלא הוסרו ממנו פרטים מזהים כשאתם מבקשים עזרה.

## הגדרה אופציונלית: Foundry IQ (Azure AI Search; שיעורים 5 ו-16)

בשיעורים 5 ו-16 נעשה שימוש כברירת מחדל ב- **מאגר ידע בזיכרון** . שיעור 5 אינו מתחבר כלל לשירות Search. שיעור 16 משתמש באינדקס קיים רק כאשר **שניהם** `AZURE_SEARCH_SERVICE_ENDPOINT` וגם `AZURE_SEARCH_API_KEY` מוגדרים. הוא רק שולח שאילתות לאינדקס, לכן השתמשו ב- **מפתח שאילתות**, ולא במפתח מנהל מערכת. עיינו ב- [דרישות המקדימות של שיעור 16](../16-deploying-scalable-agents/README.md#prerequisites) עבור השדות של האינדקס.

שלבי RBAC שלהלן מיועדים למדריך הנפרד ליצירת אינדקס ולקוד שלכם. דלגו עליהם עבור מחברות השיעור; הם אינם מאפשרים גישה ל-Search ללא מפתח בשיעור 16.

1. **הפעילו גישה מבוססת תפקידים** בשירות החיפוש שלכם:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **הקצו לעצמכם את התפקידים הנדרשים** (ליצירה/ולטעינה של אינדקסים ולשליחת שאילתות):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **הוסיפו את נקודת הקצה** אל `.env` הקובץ שלכם:

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | פורטל Azure → ה- **Azure AI Search** שלכם → משאב → **Overview** → כתובת URL |
| `AZURE_SEARCH_API_KEY` | לשילוב האופציונלי של שיעור 16: פורטל Azure → שירות החיפוש שלכם → **Settings** → **Keys** → **Manage query keys** |

> **למה להשתמש ללא מפתח?** מפתחות מנהל מעניקים גישת כתיבה מלאה לשירות החיפוש שלכם, ועלולים לדלוף דרך קובצי `.env` . עם RBAC, נעשה שימוש בזהות שלכם במקום זאת — אותה שיטת Entra ID ללא מפתח שבה משתמשות מחברות הקורס `az login` שלכם (באמצעות `AzureCliCredential` / `DefaultAzureCredential`). עיינו ב- [התחברות ל-Azure AI Search באמצעות תפקידים](https://learn.microsoft.com/azure/search/search-security-rbac).

עיינו ב- [מדריך ההגדרה של Azure AI Search](./AzureSearch.md) לקבלת דוגמאות מלאות ליצירת אינדקס ב-Python וב-.NET.

## הגדרה נוספת למחברות שקוראות ישירות ל-Azure OpenAI

הווריאנט של Azure OpenAI בשיעור 2 ומחברת הודעת המערכת בשיעור 6 קוראים **Azure OpenAI** ישירות במקום לעבור דרך פרויקט Foundry. הגדירו את המשתנים הבאים רק עבור דוגמאות שמשתמשות בהם; הם אינם נדרשים עבור `*-python-agent-framework.ipynb`.

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | פורטל Azure ← משאב **Azure OpenAI** ← **מפתחות ונקודת קצה** ← נקודת קצה (למשל `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | שם המודל שפרסתם (למשל `gpt-5-mini`) שתומך ב־Responses API |
| `AZURE_OPENAI_API_KEY` | אופציונלי — רק אם אתם משתמשים באימות באמצעות מפתח במקום ב־ `az login` / Entra ID |

> ה־Responses API משתמש בכתובת נקודת הקצה היציבה `/openai/v1/` נקודת קצה, ולכן אין צורך ב־ `api-version` נדרש. היכנסו באמצעות `az login` כדי להשתמש באימות Entra ID ללא מפתח.

## ספק חלופי: MiniMax (תואם ל־OpenAI)

[MiniMax](https://platform.minimaxi.com/) מספק מודלים עם הקשר גדול (עד 204K אסימונים) דרך API תואם ל־OpenAI. מכיוון ש־ `OpenAIChatClient` של Microsoft Agent Framework `OpenAIChatClient`.

הוסיפו את המשתנים האלה לקובץ `.env` :

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `MINIMAX_API_KEY` | [פלטפורמת MiniMax](https://platform.minimaxi.com/) ← מפתחות API |
| `MINIMAX_BASE_URL` | השתמשו בערך ברירת המחדל `https://api.minimax.io/v1` (ערך ברירת המחדל) |
| `MINIMAX_MODEL_ID` | שם המודל שבו יש להשתמש (למשל, `MiniMax-M3`) |

**מודלים לדוגמה**: `MiniMax-M3` (מומלצים), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (תגובות מהירות יותר). שמות המודלים והזמינות שלהם עשויים להשתנות עם הזמן, והגישה למודל מסוים עשויה להיות תלויה בחשבון שלכם.

דוגמאות הקוד שמשתמשות ב־ `OpenAIChatClient` (למשל, תהליך העבודה להזמנת מלון בשיעור 14) יזהו וישתמשו אוטומטית בהגדרות MiniMax שלכם כאשר `MINIMAX_API_KEY` מוגדר.

## ספק חלופי: Novita AI (תואם ל־OpenAI)

[Novita AI](https://novita.ai/llm-api) מספקת API תואם ל־OpenAI עבור מודלי LLM בקוד פתוח ומודלים מתקדמים (DeepSeek, Llama, Qwen ועוד). מכיוון ש־ `OpenAIChatClient` של Microsoft Agent Framework פועל עם כל נקודת קצה תואמת ל־OpenAI, אפשר להשתמש ב־Novita AI כחלופה ישירה ל־Azure OpenAI או ל־OpenAI.

הוסיפו את המשתנים האלה לקובץ `.env` :

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `NOVITA_API_KEY` | [לוח הבקרה של Novita AI](https://novita.ai/settings/key-management) ← מפתחות API |
| `NOVITA_BASE_URL` | השתמשו בערך `https://api.novita.ai/openai/v1` (ברירת המחדל) |
| `NOVITA_MODEL_ID` | שם המודל שבו יש להשתמש (למשל, `moonshotai/kimi-k3`) |

**מודלים לדוגמה**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI מארחת גם משפחות מודלים רבות אחרות בקוד פתוח (Llama, Qwen, GLM ועוד) — עיינו ב־ [ספריית המודלים של Novita AI](https://novita.ai/llm-api) כדי לראות את רשימת המודלים הזמינים ואת מזהי המודלים שלהם.

הדוגמאות הנוכחיות אינן משתמשות אוטומטית במשתני `NOVITA_*` . כדי להשתמש ב־Novita AI, העבירו את הערכים האלה במפורש בעת יצירת `OpenAIChatClient` בדוגמה שאתם מריצים.

## ספק חלופי: Foundry Local (הריצו מודלים במכשיר)

[Foundry Local](https://foundrylocal.ai) היא סביבת ריצה קלת משקל שמורידה, מנהלת ומספקת מודלים של שפה **כולה במחשב שלכם** דרך API תואם ל־OpenAI — ללא צורך בענן.

מכיוון ש־ `OpenAIChatClient` של Microsoft Agent Framework פועל עם כל נקודת קצה תואמת ל־OpenAI, Foundry Local היא חלופה מקומית ישירה ל־Azure OpenAI.

**1. התקנת Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. הורידו והפעילו מודל** (פעולה זו גם מפעילה את השירות המקומי):

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. התקינו את ערכת ה־SDK של Python** שמשמשת לטעינת המודל ולהפעלת נקודת הקצה המקומית:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. הגדירו את Microsoft Agent Framework כך שיתחבר למודל המקומי שלכם:**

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

> **הערה:** Foundry Local חושפת נקודת קצה תואמת ל־OpenAI מסוג **Chat Completions** השתמשו בה לפיתוח מקומי ולתרחישים לא מקוונים. עבור מלוא התכונות של **Responses API** השתמשו ב־ (שיחות עם מצב, וכן הלאה), ב־Azure OpenAI או בפרויקט Microsoft Foundry.

## הגדרות נוספות לשיעור 8 (תהליך עבודה של Bing Grounding)

דוגמת תהליך העבודה המותנה בשיעור 8 משתמשת ב־ **Grounding עם Bing Search**. היא דורשת משאב Bing נפרד ובתשלום, המחובר לפרויקט Foundry שלכם, וכן פריסת מודל שתומכת בכלי. בקשו ממנהל הפרויקט להקצות ולחבר את המשאב; משתמשי מחברת רגילים זקוקים רק להרשאה להשתמש בחיבור הקיים של הפרויקט. ראו [סוכני Grounding עם כלי Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) לקבלת שלבי ההגדרה העדכניים.

הגדירו את המשתנה הזה ב־ `.env` אם אתם מתכננים להריץ את הדוגמה:

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `BING_CONNECTION_ID` | בפרויקט Foundry שלכם, פתחו את **חיבורים**, בחרו את חיבור Bing Search והעתיקו את מזהה החיבור המלא של הפרויקט. ראו את [מדריך ההגדרה של Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## פתרון בעיות

### ״האימות מול הדייר נכשל״ או שגיאות AADSTS

בדקו את הספרייה של הפרויקט, ואז הריצו `az login --tenant "<tenant-id>"` ובחרו שוב את המינוי שלו. אם הגדרתם את `AZURE_TENANT_ID`, הערך חייב להתאים. השלימו כל בקשת MFA אינטראקטיבית או בקשת הסכמה. אם השגיאה נמשכת, השתמשו בקוד AADSTS המסוים כדי לאבחן אותה; יצירת ספרייה חדשה אינה מעניקה גישה לפרויקט הקיים.

### 401 או 403 PermissionDenied

שגיאת **401** בדרך כלל פירושה שהשירות לא קיבל את האסימון: בדקו את הכניסה, הדייר, נקודת הקצה של הפרויקט וקהל האסימון תחת [אימות ההגדרה שלכם](#verify-your-setup). שגיאת **403** לאחר רכישה מוצלחת של אסימון פירושה בדרך כלל שלזהות שנכנסה אין את התפקיד **Foundry User** בפרויקט הזה. בדקו את ההקצאה האפקטיבית, את היקף ההרשאה ואת זמן ההפצה לפני ניסיון חוזר. הצלחה בקריאה ישירה למודל Azure OpenAI אינה מוכיחה שיש גישה ל־Foundry Agent Service.

### המסוף פועל, אבל המחברת לא

ב־VS Code, השתמשו באפשרות **בחירת Kernel** כדי לבחור את סביבת Python שבה התקנתם את `requirements.txt`. אם אינכם בטוחים, בדקו `import sys; print(sys.executable)` במחברת. למסוף מקומי, ל־kernel מרוחק ול־Codespace עשויות להיות הפעלות CLI שונות. היכנסו במקום שבו ה־kernel פועל, בדקו אם יש משתני מעטפת ישנים שדורסים את `.env`, הפעילו מחדש את ה־kernel והריצו שוב מהתא הראשון. חשבון Azure ב־VS Code עשוי להיות שונה מ־ `az account show`; המחברות האלה משתמשות במכוון באחרון.

אם דוגמה אחרת משתמשת ב־ `DefaultAzureCredential`, [שרשרת האישורים שלה](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) עשויה לבחור זהות של service principal שהוגדרה בסביבה, זהות מנוהלת או זהות VS Code שמורה לפני ה־CLI. בדקו לאיזו זהות הוקצה התפקיד בפרויקט. עבור תרגיל מקומי המבוסס על CLI, השתמשו ב־ `AzureCliCredential` במקום להקצות הרשאות לזהות הלא נכונה.

### חלון הכניסה נכשל ב־Windows או לא נפתח בסביבה מרוחקת

במקרה של שגיאה ב־Windows Web Account Manager (WAM) נסו להיכנס באמצעות דפדפן: הריצו `az config set core.enable_broker_on_windows=false`ואז הריצו `az login --tenant "<tenant-id>"`כדי להחזיר את האפשרות ל־ `true` במסוף המרוחק `az login --tenant "<tenant-id>" --use-device-code` **ופעלו לפי ההוראות. ראו** את [כניסה אינטראקטיבית באמצעות Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### שגיאות אימות אישור SSL ב־macOS

אם אתם משתמשים ב־macOS ונתקלים בשגיאה כגון:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

זוהי בעיה מוכרת ב־Python ב־macOS, שבה אישורי ה־SSL של המערכת אינם מקבלים אמון באופן אוטומטי. נסו את הפתרונות הבאים לפי הסדר:

**אפשרות 1: הריצו את הסקריפט Install Certificates של Python (מומלץ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**אפשרות 2: התקינו והשתמשו ב־ `truststore`**

```bash
pip install truststore
```

לאחר מכן הוסיפו את הקטע הבא בראש המחברת או הסקריפט, לפני ביצוע קריאות רשת כלשהן:

```python
import truststore
truststore.inject_into_ssl()
```

## נתקעתם?

אם נתקלתם בבעיות בהרצת ההגדרה הזו, הצטרפו אלינו לשרת ה־ <a href="https://discord.gg/kzRShWzttr" target="_blank">Discord של קהילת Azure AI</a> או <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">פתחו issue</a>.

## השיעור הבא

כעת אתם מוכנים להריץ את הקוד של הקורס. למידה מהנה נוספת על עולם סוכני הבינה המלאכותית! 

[מבוא לסוכני בינה מלאכותית ולמקרי השימוש שלהם](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->