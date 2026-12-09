# AGENTS.md

## סקירת הפרויקט

המאגר הזה מכיל את "AI Agents for Beginners" — קורס לימודי מקיף שמלמד את כל הדרוש לבניית סוכני AI. הקורס כולל 18 שיעורים (הממוספרים 00-18) העוסקים ביסודות, בתבניות עיצוב, במסגרות עבודה, בפריסה לסביבת ייצור, בסוכנים מקומיים/במכשיר ובאבטחה של סוכני AI.

**טכנולוגיות מרכזיות:**
- Python 3.12+
- מחברות Jupyter ללמידה אינטראקטיבית
- מסגרות AI: Microsoft Agent Framework (MAF)
- פלטפורמת ענן: Microsoft Foundry ו-Microsoft Foundry Agent Service

**ארכיטקטורה:**
- מבנה המבוסס על שיעורים (ספריות 00-18)
- כל שיעור מכיל: תיעוד README, דוגמאות קוד (מחברות Jupyter)ותמונות
- תמיכה בריבוי שפות באמצעות מערכת תרגום אוטומטית
- מחברות Python לאורך השיעורים, שמשתמשות בעיקר ב-Microsoft Agent Framework לדוגמאות בענן, עם חריגים ספציפיים לספק ולסביבת ריצה מקומית

## פקודות הגדרה

### דרישות מוקדמות
- Python 3.12 ואילך
- מינוי Azure (עבור Microsoft Foundry)
- Azure CLI מותקן ומאומת (`az login`)

### הגדרה ראשונית

1. **שכפלו או פצלו את המאגר:**
   ```bash
   gh repo fork microsoft/ai-agents-for-beginners --clone
   # OR
   git clone https://github.com/microsoft/ai-agents-for-beginners.git
   cd ai-agents-for-beginners
   ```

2. **צרו והפעילו סביבה וירטואלית של Python:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **התקינו את התלויות:**
   ```bash
   pip install -r requirements.txt
   ```

4. **הגדירו משתני סביבה:**
   ```bash
   cp .env.example .env
   # Add the endpoints and deployment names needed by the sample you are running.
   # Add API keys only for samples that explicitly use key-based authentication.
   ```

### משתני סביבה נדרשים

עבור **Microsoft Foundry** (נדרש):
- `AZURE_AI_PROJECT_ENDPOINT` - נקודת הקצה של פרויקט Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - שם פריסת המודל (למשל, gpt-5-mini)

עבור **שילוב החיפוש האופציונלי בשיעור 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) נקודת הקצה של השירות
- `AZURE_SEARCH_API_KEY` - מפתח שאילתה עבור אינדקס קיים. מחברת Python של שיעור 05 משתמשת בנתונים בזיכרון.

אימות: הריצו `az login` לפני הרצת המחברות (משתמש ב- `AzureCliCredential`).

## תהליך העבודה לפיתוח

### הרצת מחברות Jupyter

כל שיעור מכיל כמה מחברות Jupyter למסגרות עבודה שונות:

1. **הפעילו את Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **עברו לספריית השיעור** (למשל, `01-intro-to-ai-agents/code_samples/`)

3. **פתחו והריצו את המחברות:**
   - `*-python-agent-framework.ipynb` - באמצעות Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - באמצעות Microsoft Agent Framework (.NET)

### עבודה עם Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- נדרש מינוי Azure
- משתמש ב- `FoundryChatClient` עבור Responses API של הפרויקט; `as_agent()` יוצר סוכן בתוך התהליך, לא משאב בפורטל.
- מוכן לסביבת ייצור וכולל יכולות תצפית מובנות
- תבנית קובץ: `*-python-agent-framework.ipynb`

## הנחיות לבדיקה

זהו מאגר לימודי עם קוד לדוגמה, ולא קוד ייצור עם בדיקות אוטומטיות. כדי לוודא שההגדרה והשינויים שלכם תקינים:

### בדיקה ידנית

1. **בדקו את סביבת Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **בדקו את הרצת המחברות:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ודאו את משתני הסביבה:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### הרצת מחברות בודדות

פתחו את המחברות ב-Jupyter והפעילו את התאים לפי הסדר. כל מחברת עצמאית וכוללת:
- הוראות ייבוא
- טעינת תצורה
- מימושים לדוגמה של סוכנים
- פלטים צפויים בתאי Markdown

### בדיקות עשן לסוכנים שנפרסו

בשיעורים שבהם סוכן נפרס כסוכן מתארח של Microsoft Foundry (01, 04, 05, 16)המאגר כולל קטלוגים לבדיקות עשן שנמצאים תחת `tests/` ומופעלים באמצעות תהליך העבודה של `.github/workflows/smoke-test.yml` דרך הפעולה [בדיקת עשן של AI](https://github.com/marketplace/actions/ai-smoke-test) פעולה. אלה משמשות כשער קל משקל לאחר פריסה (האם ניתן להגיע לסוכן והאם הוא עומד בציפיות הבסיסיות מההנחיות?)ומשלימות את צינור ההערכה בשיעורים 10 ו-16. ראו [את/README.md](./tests/README.md) למיפוי בין הקטלוג, השיעור והסוכן. שיעור 17 פועל מקומית עם Foundry Local ואין לו נקודת קצה מתארחת, ולכן מאמתים אותו באמצעות הרצה ישירה של המחברת.

## סגנון קוד

### מוסכמות Python

- **גרסת Python**: 3.12+
- **סגנון קוד**: פעלו לפי מוסכמות PEP 8 המקובלות של Python
- **מחברות**: השתמשו בתאי Markdown ברורים להסברת המושגים
- **ייבוא**: קבצו לפי ספרייה סטנדרטית, ספריות צד שלישי וייבוא מקומי

### מוסכמות למחברות Jupyter

- הוסיפו תאי Markdown תיאוריים לפני תאי הקוד
- הוסיפו למחברות דוגמאות פלט לעיון
- השתמשו בשמות משתנים ברורים שתואמים למושגי השיעור
- שמרו על סדר הרצה ליניארי של המחברת (תא 1 ← 2 ← 3...)

### ארגון קבצים

```
<lesson-number>-<lesson-name>/
├── README.md                     # Lesson documentation
├── code_samples/
│   ├── <number>-python-agent-framework.ipynb
│   └── <number>-dotnet-agent-framework.ipynb  (optional)
└── images/
    └── *.png
```

## בנייה ופריסה

### בניית התיעוד

המאגר הזה משתמש ב-Markdown לתיעוד:
- קובצי README.md בכל תיקיית שיעור
- README.md הראשי בשורש המאגר
- מערכת תרגום אוטומטית באמצעות GitHub Actions

### צינור/CI/CD

נמצא ב- `.github/workflows/`:

1. **co-op-translator.yml** - תרגום אוטומטי ליותר מ-50 שפות
2. **welcome-issue.yml** - קבלת פנים ליוצרי גיליונות חדשים
3. **welcome-pr.yml** - קבלת פנים לתורמים של בקשות משיכה חדשות

### פריסה

זהו מאגר לימודי — אין תהליך פריסה. המשתמשים יכולים:
1. לפצל או לשכפל את המאגר
2. להריץ מחברות באופן מקומי או ב-GitHub Codespaces
3. ללמוד באמצעות שינוי הדוגמאות וניסוי בהן

## הנחיות לבקשות משיכה

### לפני השליחה

1. **בדקו את השינויים שלכם:**
   - הריצו במלואן את המחברות שהושפעו
   - ודאו שכל התאים פועלים ללא שגיאות
   - בדקו שהפלטים מתאימים

2. **עדכוני תיעוד:**
   - עדכנו את README.md אם הוספתם מושגים חדשים
   - הוסיפו הערות במחברות עבור קוד מורכב
   - ודאו שתאי Markdown מסבירים את המטרה

3. **שינויים בקבצים:**
   - הימנעו מהכללת `.env` קובצי (השתמשו ב- `.env.example`)
   - אל תכללו `venv/` או `__pycache__/` ספריות
   - השאירו פלטים במחברות כשהם מדגימים מושגים
   - הסירו קבצים זמניים ומחברות גיבוי (`*-backup.ipynb`)

### תבנית כותרת ל-PR

השתמשו בכותרות תיאוריות:
- `[Lesson-XX] Add new example for <concept>`
- `[Fix] Correct typo in lesson-XX README`
- `[Update] Improve code sample in lesson-XX`
- `[Docs] Update setup instructions`

### בדיקות נדרשות

- המחברות צריכות לפעול ללא שגיאות
- קובצי README צריכים להיות ברורים ומדויקים
- פעלו לפי דפוסי הקוד הקיימים במאגר
- שמרו על עקביות עם שיעורים אחרים

## הערות נוספות

### מכשולים נפוצים

1. **אי-התאמה בגרסת Python:**
   - ודאו שמשתמשים ב-Python 3.12 ומעלה
   - ייתכן שחבילות מסוימות לא יפעלו בגרסאות ישנות יותר
   - השתמשו ב- `python3 -m venv` כדי לציין במפורש את גרסת Python

2. **משתני סביבה:**
   - צרו תמיד את `.env` מתוך `.env.example`
   - אל תכללו `.env` קובץ (הוא נמצא ב- `.gitignore`)
   - התחברו באמצעות `az login` לאימות Entra ID ללא מפתח

3. **התנגשויות בין חבילות:**
   - השתמשו בסביבה וירטואלית חדשה
   - התקינו מתוך `requirements.txt` במקום להתקין חבילות בנפרד
   - ייתכן שמחברות מסוימות ידרשו חבילות נוספות שמוזכרות בתאי ה-Markdown שלהן

4. **שירותי Azure:**
   - שירותי Azure AI דורשים מינוי פעיל
   - חלק מהתכונות זמינות רק באזורים מסוימים
   - ודאו שפריסת מודל Azure OpenAI שלכם תומכת ב-Responses API

### מסלול הלמידה

התקדמות מומלצת בין השיעורים:
1. **00-course-setup** - התחילו כאן להגדרת הסביבה
2. **01-intro-to-ai-agents** - הבינו את יסודות סוכני ה-AI
3. **02-explore-agentic-frameworks** - למדו על מסגרות עבודה שונות
4. **03-agentic-design-patterns** - תבניות עיצוב מרכזיות
5. המשיכו ברצף בשיעורים הממוספרים

### בחירת מסגרת עבודה

בחרו מסגרת עבודה וסביבת ריצה בהתאם למטרות שלכם:
- **רוב דוגמאות הענן ב-Python**: Microsoft Agent Framework (MAF) עם `FoundryChatClient`; `as_agent()` יוצר סוכן בתוך התהליך.
- **חריגים**: חלק מהדוגמאות קוראות ישירות ל-Azure OpenAI, ושיעור 17 משתמש ב-Foundry Local. בדקו את קובץ README של השיעור כדי לעיין בדרישות המוקדמות.
- **סוכני הנחיות בצד השרת** מחייבים קריאה מפורשת ליצירת גרסת סוכן. אירוח קוד של מסגרת עבודה הוא שלב פריסה נפרד; ראו שיעורים 02 ו-16.

### קבלת עזרה

- הצטרפו ל- [שרת Discord של קהילת Microsoft Foundry](https://aka.ms/ai-agents/discord)
- עיינו בקובצי README של השיעורים לקבלת הנחיות ספציפיות
- בדקו את [README.md](./README.md) הראשי לסקירה כללית של הקורס
- עיינו ב- [הגדרת הקורס](./00-course-setup/README.md) לקבלת הוראות הגדרה מפורטות

### תרומה לפרויקט

זהו פרויקט לימודי פתוח. תרומות יתקבלו בברכה:
- שפרו דוגמאות קוד
- תקנו שגיאות כתיב או טעויות
- הוסיפו הערות להבהרה
- הציעו נושאים חדשים לשיעורים
- תרגמו לשפות נוספות

ראו את [Issues ב-GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) לצרכים הנוכחיים.

## הקשר ספציפי לפרויקט

### תמיכה בריבוי שפות

המאגר הזה משתמש במערכת תרגום אוטומטית:
- תמיכה ביותר מ-50 שפות
- תרגומים בספריות `/translations/<lang-code>/` שפה
- תהליך העבודה של GitHub Actions מטפל בעדכוני תרגום
- קובצי המקור באנגלית נמצאים בשורש המאגר

### מבנה השיעורים

כל שיעור פועל לפי תבנית עקבית:
1. תמונה ממוזערת של הסרטון עם קישור
2. תוכן השיעור הכתוב (README.md)
3. דוגמאות קוד בכמה מסגרות עבודה
4. יעדי למידה ודרישות מוקדמות
5. קישורים למשאבי למידה נוספים

### שמות של דוגמאות קוד

תבנית: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - שיעור 1, MAF Python
- `14-sequential.ipynb` - שיעור 14, תבניות מתקדמות של MAF
- `16-python-agent-framework.ipynb` - שיעור 16, סוכן ייצור לתמיכת לקוחות
- `17-local-agent-foundry-local.ipynb` - שיעור 17, סוכן מקומי עם Foundry Local + Qwen

### ספריות מיוחדות

- `translated_images/` - תמונות שעברו התאמה לשפות מתורגמות
- `images/` - תמונות מקור לתוכן באנגלית
- `.devcontainer/` - תצורת מכולת פיתוח של VS Code
- `.github/` - תהליכי עבודה ותבניות של GitHub Actions

### תלויות

חבילות מרכזיות מתוך `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ושילובים של הקורס
- `azure-ai-projects` - פרויקטים של Microsoft Foundry וגרסאות סוכנים
- `azure-identity` - אימות Azure (AzureCliCredential)
- `azure-search-documents` - שילוב עם Azure AI Search
- `mcp[cli]` - תמיכה ב-Model Context Protocol

לקוחות A2A מרוחקים אופציונליים משתמשים ב- `agent-framework-a2a` וב- `a2a-sdk`שננעלים בנפרד ב- `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->