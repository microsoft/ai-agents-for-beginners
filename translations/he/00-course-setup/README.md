# הגדרת הקורס

## מבוא

בשיעור הזה נלמד כיצד להריץ את דוגמאות הקוד של הקורס.

## הצטרפו ללומדים אחרים וקבלו עזרה

לפני שתתחילו לשכפל את המאגר שלכם, הצטרפו אל [ערוץ Discord של AI Agents For Beginners](https://aka.ms/ai-agents/discord) כדי לקבל עזרה בהגדרה, לשאול שאלות על הקורס או להתחבר ללומדים אחרים.

## שכפול או יצירת Fork של המאגר הזה

כדי להתחיל, שכפלו את מאגר GitHub או צרו ממנו Fork. כך תיצרו עותק משלכם של חומרי הקורס, שבו תוכלו להריץ את הקוד, לבדוק אותו ולשנות אותו!

אפשר לעשות זאת על ידי לחיצה על הקישור אל <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">יצירת Fork של המאגר</a>

כעת אמור להיות לכם עותק משלכם של הקורס בקישור הבא:

![מאגר ה-Fork](../../../translated_images/he/forked-repo.33f27ca1901baa6a.webp)

### שכפול רדוד (מומלץ לסדנה / Codespaces)

  >המאגר המלא עשוי להיות גדול (~3 GB) כאשר מורידים את כל ההיסטוריה ואת כל הקבצים. אם אתם משתתפים רק בסדנה או זקוקים לתיקיות של כמה שיעורים בלבד, שכפול רדוד (או שכפול דליל) מוריד הרבה פחות.

#### שכפול רדוד מהיר — היסטוריה מינימלית, כל הקבצים

החליפו את `<your-username>` בפקודות שלהלן בכתובת ה-Fork שלכם (או בכתובת המאגר המקורי, אם תעדיפו).

כדי לשכפל רק את היסטוריית ה-commit העדכנית (הורדה קטנה):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

כדי לשכפל ענף מסוים:

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### שכפול (דליל) — מינימום blobs ורק תיקיות נבחרות

בשיטה זו נעשה שימוש בשכפול חלקי וב-sparse-checkout (נדרשת Git 2.25 ומעלה; מומלץ להשתמש ב-Git מודרני עם תמיכה בשכפול חלקי):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

עברו לתיקיית המאגר:

```bash
cd ai-agents-for-beginners
```

לאחר מכן ציינו אילו תיקיות דרושות לכם (הדוגמה שלהלן מציגה שתי תיקיות):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

לאחר השכפול ואימות הקבצים, אם אתם זקוקים רק לקבצים ורוצים לפנות מקום (ללא היסטוריית Git), מחקו את המטא-נתונים של המאגר (💀 פעולה בלתי הפיכה — תאבדו את כל הפונקציונליות של Git):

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

- במסוף של ה-Codespace החדש שיצרתם, הריצו אחת מפקודות השכפול הרדוד או/השכפול הדליל שלמעלה כדי להביא לסביבת העבודה של Codespace רק את תיקיות השיעורים הדרושות לכם.
- אופציונלי: לאחר השכפול בתוך Codespaces, הסירו את .git כדי לפנות מקום נוסף (עיינו בפקודות ההסרה שלמעלה).
- הערה: אם אתם מעדיפים לפתוח את המאגר ישירות ב-Codespaces (ללא שכפול נוסף), שימו לב ש-Codespaces יבנה את סביבת ה-devcontainer ועשוי עדיין להקצות יותר משאבים מכפי שאתם צריכים.

#### טיפים

- אם ברצונכם לערוך ולבצע commit, החליפו תמיד את כתובת השכפול בכתובת ה-Fork שלכם./commit.
- אם בהמשך תזדקקו להיסטוריה או לקבצים נוספים, תוכלו להביא אותם או לשנות את הגדרות sparse-checkout כך שיכללו תיקיות נוספות.

## הרצת הקוד

הקורס מציע סדרה של מחברות Jupyter שאפשר להריץ כדי להתנסות באופן מעשי בבניית סוכני AI.

במחברות של Foundry נעשה שימוש ב- **Microsoft Agent Framework (MAF)**. `FoundryChatClient` שולח בקשות אל **Responses API בפרויקט Foundry שלכם**. הסוכן וכלי ה-Python שלו פועלים בקרנל; קריאה אל `as_agent()` אינה מפרסמת סוכן מתארח.

ההוראות שלהלן חלות על `*-python-agent-framework.ipynb` מחברות. לדוגמאות Python אחרות, כולל המחברות הנפרדות של Azure OpenAI ושל מודלים מקומיים, יש דרישות מוקדמות משלהן.

## דרישות

- Python 3.12 ומעלה
  - **הערה**: אם Python3.12 אינו מותקן אצלכם, הקפידו להתקין אותו. לאחר מכן צרו את סביבת ה-venv באמצעות python3.12 כדי לוודא שהגרסאות הנכונות יותקנו מתוך requirements.txt.
  
    >דוגמה

    יצירת תיקייה לסביבת venv של Python:

    ```bash
    python -m venv venv
    ```

    לאחר מכן הפעילו את סביבת ה-venv עבור:

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 ומעלה: עבור דוגמאות הקוד שמשתמשות ב-.NET, הקפידו להתקין את [ערכת הפיתוח .NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) או גרסה חדשה יותר. לאחר מכן בדקו איזו גרסה של .NET SDK מותקנת אצלכם:

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — נדרש לאימות. התקינו דרך [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **מינוי Azure** — נדרש כדי לגשת אל Microsoft Foundry ואל Microsoft Foundry Agent Service.
- **פרויקט Microsoft Foundry** — פרויקט עם מודל שנפרס (למשל, `gpt-5-mini`). עיינו ב- [שלב 1](#step-1-create-a-microsoft-foundry-project) להלן.

כללנו `requirements.txt` קובץ בשורש המאגר הזה, ובו כל חבילות Python הדרושות להרצת דוגמאות הקוד.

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

כדי להריץ את המחברות, דרוש לכם פרויקט Microsoft Foundry **פרויקט** עם מודל שנפרס. אם כבר יש לכם גישה לפרויקט כזה, דלגו לשלב 2. אחרת, צרו את הפרויקט בחוויית Microsoft Foundry הנוכחית; אין צורך ב-hub.

1. עברו אל [ai.azure.com](https://ai.azure.com) והיכנסו באמצעות חשבון Azure שלכם.
2. בחרו **Create project** ועקבו אחר ההנחיות ליצירת הפרויקט.
3. בפרויקט, עברו אל **Build** → **Models**, בחרו מודל נתמך ופרסו אותו.

### שלב 2: אחזור נקודת הקצה של הפרויקט ושם פריסת המודל

בפורטל Microsoft Foundry, מתוך הפרויקט שלכם:

- **נקודת הקצה של הפרויקט** — עברו אל דף **Overview** והעתיקו את כתובת ה-URL של נקודת הקצה.

![מחרוזת החיבור של הפרויקט](../../../translated_images/he/project-endpoint.8cf04c9975bbfbf1.webp)

- **שם פריסת המודל** — עברו אל **Build** → **Models**, בחרו את המודל שפרסתם ורשמו את שם הפריסה שלו.

### שלב 3: כניסה ל-Azure באמצעות `az login`

הריצו `az login` במסוף **במחשב או ב-Codespace שמריץ את קרנל Jupyter שלכם**. בחרו את המינוי שמכיל את הפרויקט משלב 1.

#### חשבונות Microsoft אישיים

חשבון Microsoft אישי (כמו `@hotmail.com` או `@outlook.com`) עם מינוי Azure בחינם או בתשלום לפי שימוש יכול לשמש אתכם לעבודה עם המחברות האלה. אינכם **צריכים** חשבון של מקום עבודה או מוסד לימודים, וגם לא דייר חדש. המינוי שלכם כבר משויך לדייר Microsoft Entra, המכונה לעיתים קרובות **Default Directory**. עדיין נדרשים פריסת מודל זמינה ומכסה; שימוש במודל עשוי להיות כרוך בתשלום.

בפורטל Azure, עברו לספרייה שמכילה את המינוי שלכם והעתיקו את **Microsoft Entra ID → Overview → Tenant ID**. אם המינוי הנכון כבר נבחר ב-CLI, `az account show --query tenantId -o tsv` מחזירה את אותו מזהה. החליפו את מצייני המיקום שלהלן (כולל הסוגריים הזוויתיים):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **למה `az login`?** המחברות האלה משתמשות ב- `AzureCliCredential` ולכן הן משתמשות בזהות שבחרתם ב-CLI, ולא בחשבון אחר שנשמר במטמון של עורך הקוד. אין צורך במפתח API של מודל. בדרך כלל אינכם **צריכים** להעביר `--scope`: ערכת ה-SDK מבקשת אסימון עבור השירות. אם ה-CLI מבקש במפורש להיכנס שוב עבור קהל היעד של Foundry, השתמשו ב- `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. השאירו את הקידומת `https://` כפי שהיא.

#### מתן גישה לפרויקט ללומד

כדי להריץ את המחברות האלה מול פריסה קיימת, השתמשו בתפקיד **Foundry User** (שנקרא בעבר **Azure AI User**) בפרויקט **Foundry**, או בהרשאות מקבילות של מישור הנתונים שעוברות בירושה ממשאב האב שלו. תפקיד זה תומך בהסקה בפרויקט ובבניית סוכנים. הרשאה לצפייה במשאב Azure או לניהולו אינה מעניקה כשלעצמה גישה למישור הנתונים. יצירת פרויקט ופריסת מודל בשלב 1 הן משימות ניהול נפרדות.

בפרויקט, תחת **בקרת גישה (IAM)**, בדקו את הגישה של הלומד לפני הוספת תפקיד. אם צריך, בקשו ממישהו בעל הרשאה להקצות תפקידים בהיקף הזה (למשל, **Owner** בהיקף הזה) להריץ את הפקודה הבאה. השתמשו ב- **מזהה האובייקט של המשתמש בדייר של הפרויקט**, ולא בכתובת האימייל, במזהה הדייר או במזהה המינוי שלו. הלומד יוכל לקבל אותו לאחר הכניסה באמצעות `az ad signed-in-user show --query id -o tsv`. העתיקו את מזהה משאב Azure המלא של הפרויקט, **resource ID** (שמסתיים ב- `/accounts/<account>/projects/<project>`) מתוך מאפייני הפורטל שלו; זה **לא** כתובת ה-HTTPS של נקודת הקצה.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

זהו מזהה התפקיד היציב המומלץ ב- [Microsoft Learn: בקרת גישה מבוססת תפקידים עבור Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). הקצו כמה דקות להחלת הקצאה חדשה.

### שלב 4: יצירת קובץ ה- `.env` שלכם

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
| `AZURE_TENANT_ID` (אופציונלי) | הגדירו את מזהה הדייר משלב 3 כדי להצמיד את בקשות האסימון לספרייה של הפרויקט. השאירו את השדה ריק כדי להשתמש בספריית ה-CLI הפעילה. |

זה כל מה שנדרש ברוב השיעורים! המחברות יבצעו אימות אוטומטי באמצעות הפעלת ה- `az login` שלכם.

### שלב 5: התקנת תלויות Python

```bash
pip install -r requirements.txt
```

הריצו זאת בתוך הסביבה הווירטואלית שיצרתם קודם, ולאחר מכן בחרו בסביבה הזו כקרנל Jupyter של המחברת.

### אימות ההגדרה

- [ ] הריצו `az account show` בסביבת הקרנל. בדקו ש- `tenantId` והמינוי `id` תואמים לספרייה ולמינוי שמוצגים עבור פרויקט Foundry בפורטל Azure.
- [ ] הריצו `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. חותמת זמן מציינת ש-Entra הנפיקה אסימון Foundry; השאילתה אינה מציגה את האסימון עצמו. בדיקה זו אינה **בודקת** הרשאות לפרויקט.
- [ ] פתחו את משאב Foundry והפרויקט של אותו מינוי. השוו את **Overview → Project endpoint** אל `AZURE_AI_PROJECT_ENDPOINT` בתוך `.env`שלכם, כולל שם המארח של החשבון ו- `/api/projects/<project-name>`. בדקו את שם הפריסה באותו פרויקט. כתובת ה-URL לבדה אינה מזהה את המינוי או את הדייר.
- [ ] לאחר `az login`, `az account set` או לאחר `.env` עריכה, הפעילו מחדש את קרנל Jupyter ואז הריצו את המחברת מהתא הראשון. בדיקות ההכנה המקדימות מוודאות את ההגדרות ואת קבלת האסימון; ההרצה הראשונה של הסוכן בודקת את הגישה לשירות. כשמבקשים עזרה, אל תשתפו אסימונים או פלט חשבון שלא הוסרו ממנו פרטים מזהים.

## הגדרה אופציונלית: Foundry IQ (Azure AI Search; שיעורים 5 ו-16)

בשיעורים 5 ו-16 נעשה שימוש ב- **מאגר ידע בזיכרון** כברירת מחדל. שיעור 5 אינו מתחבר כלל לשירות Search. שיעור 16 עובר להשתמש באינדקס קיים רק כאשר מוגדרים **שניהם** `AZURE_SEARCH_SERVICE_ENDPOINT` וגם `AZURE_SEARCH_API_KEY` . השיעור רק שולח שאילתות לאינדקס, לכן השתמשו ב- **מפתח שאילתה**, ולא במפתח מנהל. ראו את [הדרישות המוקדמות לשיעור 16](../16-deploying-scalable-agents/README.md#prerequisites) עבור שדות האינדקס.

שלבי RBAC שלהלן חלים על המדריך הנפרד ליצירת אינדקס ועל הקוד שלכם. דלגו עליהם עבור מחברות השיעור; הם אינם מאפשרים גישה ל-Search ללא מפתח בשיעור 16.

1. **הפעילו גישה מבוססת תפקידים** בשירות החיפוש שלכם:

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **הקצו לעצמכם את התפקידים הנדרשים** (ליצירה/וטעינה של אינדקסים ולשליחת שאילתות):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **הוסיפו את נקודת הקצה** אל `.env` שלכם:

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | פורטל Azure → משאב **Azure AI Search** שלכם → **Overview** → כתובת URL |
| `AZURE_SEARCH_API_KEY` | לשילוב האופציונלי בשיעור 16: פורטל Azure → שירות החיפוש שלכם → **Settings** → **Keys** → **Manage query keys** |

> **למה בלי מפתח?** מפתחות מנהל מעניקים גישת כתיבה מלאה לשירות החיפוש שלכם ועלולים לדלוף דרך `.env` קבצים. בשימוש ב-RBAC, נעשה שימוש בזהות שלכם במקום זאת — אותה שיטת Entra ID ללא מפתחות שבה משתמשות מחברות הקורס `az login` שלכם במקום זאת — אותה שיטת Entra ID ללא מפתחות שבה משתמשות מחברות הקורס (באמצעות `AzureCliCredential` / `DefaultAzureCredential`). ראו [התחברות ל-Azure AI Search באמצעות תפקידים](https://learn.microsoft.com/azure/search/search-security-rbac).

עיינו ב- [מדריך ההגדרה של Azure AI Search](./AzureSearch.md) לקבלת דוגמאות מלאות ליצירת אינדקס ב-Python וב-.NET.

## הגדרה נוספת למחברות שקוראות ישירות ל-Azure OpenAI

הגרסה של Azure OpenAI בשיעור 2 ומחברת הודעת המערכת בשיעור 6 קוראות ישירות ל-**Azure OpenAI** במקום לעבור דרך פרויקט Foundry. הגדירו את המשתנים הבאים רק עבור דוגמאות שמשתמשות בהם; הם אינם נדרשים עבור `*-python-agent-framework.ipynb`.

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | פורטל Azure → משאב **Azure OpenAI** שלכם → **מפתחות ונקודת קצה** → נקודת קצה (למשל `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | שם המודל שפרסתם (למשל `gpt-5-mini`), שתומך ב-Responses API |
| `AZURE_OPENAI_API_KEY` | אופציונלי — רק אם אתם משתמשים באימות מבוסס מפתח במקום ב-`az login` / Entra ID |

> ה-Responses API משתמש בנקודת הקצה היציבה `/openai/v1/`, לכן אין צורך ב-`api-version`. היכנסו באמצעות `az login` כדי להשתמש באימות Entra ID ללא מפתח.

## ספק חלופי: MiniMax (תואם OpenAI)

[MiniMax](https://platform.minimaxi.com/) מספקת מודלים בעלי הקשר גדול (עד 204K טוקנים) באמצעות API תואם OpenAI. מכיוון ש-`OpenAIChatClient` של Microsoft Agent Framework עובד עם כל נקודת קצה תואמת OpenAI, תוכלו להשתמש ב-MiniMax כחלופה ישירה לשיעורים המשתמשים ב-`OpenAIChatClient`.

הוסיפו את המשתנים האלה לקובץ `.env` שלכם:

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `MINIMAX_API_KEY` | [פלטפורמת MiniMax](https://platform.minimaxi.com/) → מפתחות API |
| `MINIMAX_BASE_URL` | השתמשו ב-`https://api.minimax.io/v1` (ערך ברירת המחדל) |
| `MINIMAX_MODEL_ID` | שם המודל לשימוש (למשל `MiniMax-M3`) |

**מודלים לדוגמה**: `MiniMax-M3` (מומלץ), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (תגובות מהירות יותר). שמות המודלים והזמינות שלהם עשויים להשתנות עם הזמן, והגישה למודל מסוים עשויה להיות תלויה בחשבון שלכם.

דוגמאות הקוד המשתמשות ב-`OpenAIChatClient` (למשל, תהליך העבודה להזמנת מלון בשיעור 14) יזהו את תצורת MiniMax שלכם וישתמשו בה באופן אוטומטי כאשר `MINIMAX_API_KEY` מוגדר.

## ספק חלופי: Novita AI (תואם OpenAI)

[Novita AI](https://novita.ai/llm-api) מספקת API תואם OpenAI עבור מודלים של LLM בקוד פתוח ומודלים מתקדמים (DeepSeek, Llama, Qwen ועוד). מכיוון ש-`OpenAIChatClient` של Microsoft Agent Framework עובד עם כל נקודת קצה תואמת OpenAI, תוכלו להשתמש ב-Novita AI כחלופה ישירה ל-Azure OpenAI או ל-OpenAI.

הוסיפו את המשתנים האלה לקובץ `.env` שלכם:

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `NOVITA_API_KEY` | [לוח הבקרה של Novita AI](https://novita.ai/settings/key-management) → מפתחות API |
| `NOVITA_BASE_URL` | השתמשו ב-`https://api.novita.ai/openai/v1` (ערך ברירת המחדל) |
| `NOVITA_MODEL_ID` | שם המודל לשימוש (למשל `moonshotai/kimi-k3`) |

**מודלים לדוגמה**: `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI מארחת גם משפחות רבות נוספות של מודלים בקוד פתוח (Llama, Qwen, GLM ועוד) — עיינו ב[ספריית המודלים של Novita AI](https://novita.ai/llm-api) כדי לראות את רשימת המודלים הזמינים ואת מזהי המודלים שלהם.

הדוגמאות הנוכחיות אינן משתמשות באופן אוטומטי במשתני `NOVITA_*`. כדי להשתמש ב-Novita AI, העבירו את הערכים האלה במפורש בעת יצירת `OpenAIChatClient` בדוגמה שאתם מריצים.

## ספק חלופי: Foundry Local (הרצת מודלים במכשיר)

[Foundry Local](https://foundrylocal.ai) היא סביבת הרצה קלת משקל שמורידה, מנהלת ומגישה מודלי שפה **כולה במחשב שלכם** באמצעות API תואם OpenAI — ללא צורך בענן.

מכיוון ש-`OpenAIChatClient` של Microsoft Agent Framework עובד עם כל נקודת קצה תואמת OpenAI, Foundry Local היא חלופה מקומית ישירה ל-Azure OpenAI.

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

**3. התקינו את Python SDK** המשמש לטעינת המודל ולהפעלת נקודת הקצה המקומית:

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. הפנו את Microsoft Agent Framework אל המודל המקומי שלכם:**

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

> **הערה:** Foundry Local חושפת נקודת קצה תואמת OpenAI מסוג **Chat Completions**. השתמשו בה לפיתוח מקומי ולתרחישים לא מקוונים. כדי להשתמש במלוא ערכת התכונות של **Responses API** (שיחות עם מצב, ועוד), השתמשו ב-Azure OpenAI או בפרויקט Microsoft Foundry.

## הגדרה נוספת לשיעור 8 (תהליך עבודה של Bing Grounding)

דוגמת תהליך העבודה המותנה בשיעור 8 משתמשת ב-**Grounding with Bing Search**. נדרש עבורה משאב Bing נפרד בתשלום, המחובר לפרויקט Foundry שלכם, וכן פריסת מודל שתומכת בכלי. בקשו ממנהל הפרויקט להקצות את המשאב ולחבר אותו; משתמשי המחברות בשגרה זקוקים רק להרשאה להשתמש בחיבור הקיים של הפרויקט. ראו [ביסוס סוכנים באמצעות כלי Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) לקבלת שלבי ההגדרה העדכניים.

הגדירו את המשתנה הזה ב-`.env` אם אתם מתכננים להריץ את הדוגמה:

| משתנה | היכן למצוא אותו |
|----------|-----------------|
| `BING_CONNECTION_ID` | בפרויקט Foundry שלכם, פתחו את **Connections**, בחרו את חיבור Bing Search והעתיקו את מזהה החיבור המלא של הפרויקט. ראו את [מדריך ההגדרה של Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## פתרון בעיות

### “האימות מול הדייר נכשל” או שגיאות AADSTS

בדקו את הספרייה של הפרויקט, ואז הריצו את `az login --tenant "<tenant-id>"` ובחרו שוב את המינוי שלו. אם הגדרתם את `AZURE_TENANT_ID`, הוא חייב להתאים. השלימו כל בקשת MFA אינטראקטיבית או בקשת הסכמה. אם השגיאה נמשכת, השתמשו בקוד AADSTS הספציפי כדי לאבחן אותה; יצירת ספרייה חדשה אינה מעניקה גישה לפרויקט הקיים.

### 401 או 403 PermissionDenied

**401** בדרך כלל פירושו שהשירות לא קיבל את האסימון: בדקו את הכניסה, הדייר, נקודת הקצה של הפרויקט וקהל האסימון ב[אימות ההגדרה](#verify-your-setup). **403** לאחר קבלת אסימון מוצלחת פירושו בדרך כלל שלזהות שנכנסה אין תפקיד **Foundry User** בפרויקט הזה. בדקו את ההקצאה בפועל, את ההיקף ואת זמן הפצת ההרשאה לפני ניסיון חוזר. קריאה מוצלחת ישירות למודל Azure OpenAI אינה מוכיחה שיש גישה ל-Foundry Agent Service.

### המסוף עובד אבל המחברת לא

ב-VS Code, השתמשו ב-**Select Kernel** כדי לבחור את סביבת Python שבה התקנתם את `requirements.txt`. אם אינכם בטוחים, בדקו את `import sys; print(sys.executable)` במחברת. למסוף מקומי, לליבה מרוחקת ול-Codespace עשויות להיות הפעלות CLI שונות. היכנסו במקום שבו הליבה פועלת, בדקו אם משתני מעטפת ישנים גוברים על `.env`, הפעילו מחדש את הליבה והתחילו להריץ שוב מהתא הראשון. חשבון Azure ב-VS Code עשוי להיות שונה מ-`az account show`; המחברות האלה משתמשות בכוונה באחרון.

אם דוגמה אחרת משתמשת ב-`DefaultAzureCredential`, [שרשרת האישורים שלה](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) עשויה לבחור מנהל שירות שהוגדר בסביבה, זהות מנוהלת או זהות שמורה של VS Code לפני ה-CLI. בדקו לאיזו זהות הוקצה תפקיד הפרויקט. לתרגיל מקומי המבוסס על CLI, השתמשו ב-`AzureCliCredential` במקום להקצות הרשאות לזהות הלא נכונה.

### חלון הכניסה נכשל ב-Windows או אינו נפתח מרחוק

במקרה של שגיאת Windows Web Account Manager (WAM), נסו להיכנס באמצעות הדפדפן: הריצו את `az config set core.enable_broker_on_windows=false` ולאחר מכן את `az login --tenant "<tenant-id>"`. הגדירו את האפשרות בחזרה ל-`true` כדי להפעיל מחדש את WAM. ב-Codespaces, ב-SSH או בסביבה אחרת ללא דפדפן, הריצו את `az login --tenant "<tenant-id>" --use-device-code` **במסוף המרוחק** ופעלו לפי ההוראות. ראו [כניסה אינטראקטיבית ל-Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### שגיאות אימות אישור SSL ב-macOS

אם אתם משתמשים ב-macOS ונתקלתם בשגיאה כמו:

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

זוהי בעיה מוכרת ב-Python ב-macOS, שבה אישורי ה-SSL של המערכת אינם מהימנים באופן אוטומטי. נסו את הפתרונות הבאים לפי הסדר:

**אפשרות 1: הריצו את הסקריפט Install Certificates של Python (מומלץ)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**אפשרות 2: התקינו את `truststore` והשתמשו בו**

```bash
pip install truststore
```

לאחר מכן, הוסיפו את השורה הבאה בראש המחברת או הסקריפט לפני ביצוע קריאות רשת:

```python
import truststore
truststore.inject_into_ssl()
```

## נתקעתם?

אם נתקלתם בבעיות בהרצת ההגדרה הזו, הצטרפו ל-<a href="https://discord.gg/kzRShWzttr" target="_blank">שרת Discord של קהילת Azure AI</a> שלנו או <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">פתחו בעיה</a>.

## השיעור הבא

כעת אתם מוכנים להריץ את הקוד של הקורס הזה. למידה מהנה על עולם סוכני הבינה המלאכותית!

[מבוא לסוכני בינה מלאכותית ולמקרי השימוש שלהם](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->