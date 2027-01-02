# AGENTS.md

## סקירת הפרויקט

מאגר זה מכיל את "AI Agents for Beginners" — קורס לימודי מקיף המלמד את כל הדרוש לבניית סוכני AI. הקורס כולל 18 שיעורים (הממוספרים 00-18) העוסקים ביסודות, בתבניות תכנון, במסגרות עבודה, בפריסה בסביבת ייצור, בסוכנים מקומיים/במכשיר ובאבטחת סוכני AI.

**טכנולוגיות מרכזיות:**
- Python 3.12 ומעלה
- מחברות Jupyter ללמידה אינטראקטיבית
- מסגרות AI: Microsoft Agent Framework (MAF)
- פלטפורמת ענן: Microsoft Foundry ו-Microsoft Foundry Agent Service

**ארכיטקטורה:**
- מבנה המבוסס על שיעורים (ספריות 00-18)
- כל שיעור כולל: תיעוד README, דוגמאות קוד (מחברות Jupyter)ותמונות
- תמיכה בשפות רבות באמצעות מערכת תרגום אוטומטית
- מחברות Python לאורך השיעורים, המשתמשות בעיקר ב-Microsoft Agent Framework עבור דוגמאות ענן, לצד חריגים ייעודיים לספקים ולסביבות ריצה מקומיות

## פקודות להגדרה

### דרישות מוקדמות
- Python 3.12 ומעלה
- מינוי Azure (עבור Microsoft Foundry)
- Azure CLI מותקן ומאומת (`az login`)

### הגדרה ראשונית

1. **שכפלו את המאגר או צרו ממנו מזלג:**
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
- `AZURE_AI_PROJECT_ENDPOINT` - נקודת קצה של פרויקט Microsoft Foundry
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` - שם פריסת המודל (למשל, gpt-5-mini)

עבור **שילוב חיפוש אופציונלי בשיעור 16**:
- `AZURE_SEARCH_SERVICE_ENDPOINT` - Foundry IQ (Azure AI Search) נקודת קצה של השירות
- `AZURE_SEARCH_API_KEY` - מפתח שאילתה עבור אינדקס קיים. מחברת Python של שיעור 05 משתמשת בנתונים בזיכרון.

אימות: הפעילו `az login` לפני הפעלת המחברות (משתמש ב- `AzureCliCredential`).

## תהליך העבודה לפיתוח

### הפעלת מחברות Jupyter

כל שיעור כולל כמה מחברות Jupyter עבור מסגרות עבודה שונות:

1. **הפעילו את Jupyter:**
   ```bash
   jupyter notebook
   ```

2. **נווטו לספריית שיעור** (למשל, `01-intro-to-ai-agents/code_samples/`)

3. **פתחו והפעילו את המחברות:**
   - `*-python-agent-framework.ipynb` - שימוש ב-Microsoft Agent Framework (Python)
   - `*-dotnet-agent-framework.ipynb` - שימוש ב-Microsoft Agent Framework (.NET)

### עבודה עם Microsoft Agent Framework

**Microsoft Agent Framework + Microsoft Foundry:**
- נדרש מינוי Azure
- משתמש ב- `FoundryChatClient` עבור Responses API של הפרויקט; `as_agent()` יוצר סוכן בתהליך, ולא משאב בפורטל.
- מוכן לשימוש בסביבת ייצור וכולל יכולות תצפית מובנות
- תבנית הקובץ: `*-python-agent-framework.ipynb`

## הוראות לבדיקה

זהו מאגר לימודי הכולל קוד לדוגמה, ולא קוד ייצור עם בדיקות אוטומטיות. כדי לוודא שההגדרה והשינויים שלכם תקינים:

### בדיקות ידניות

1. **בדקו את סביבת Python:**
   ```bash
   python --version  # Should be 3.12+
   pip list | grep -E "(agent-framework|azure-ai|azure-identity)"
   ```

2. **בדקו את הפעלת המחברת:**
   ```bash
   # Convert notebook to script and run (tests imports)
   jupyter nbconvert --to script <lesson-folder>/code_samples/<notebook>.ipynb --stdout | python
   ```

3. **ודאו שמשתני הסביבה מוגדרים:**
   ```bash
   python -c "import os; from dotenv import load_dotenv; load_dotenv(); print('✓ AZURE_AI_PROJECT_ENDPOINT' if os.getenv('AZURE_AI_PROJECT_ENDPOINT') else '✗ AZURE_AI_PROJECT_ENDPOINT missing')"
   ```

### הפעלת מחברות בודדות

פתחו מחברות ב-Jupyter והפעילו את התאים לפי הסדר. כל מחברת עומדת בפני עצמה וכוללת:
- פקודות ייבוא
- טעינת תצורה
- מימושים לדוגמה של סוכנים
- פלטים צפויים בתאי Markdown

### בדיקת עשן לסוכנים שנפרסו

בשיעורים שבהם סוכן נפרס כסוכן מתארח ב-Microsoft Foundry (01, 04, 05, 16)המאגר כולל קטלוגים לבדיקות עשן תחת `tests/` שמופעלים על ידי `.github/workflows/smoke-test.yml` תהליך העבודה באמצעות [הפעולה AI Smoke Test. אלה משמשים כשער קל משקל לאחר הפריסה](https://github.com/marketplace/actions/ai-smoke-test) האם הסוכן זמין ומציית לציפיות בסיסיות מההנחיות? (הם משלימים)את צינור ההערכה בשיעורים 10 ו-16. ראו [את/README.md](./tests/README.md) למיפוי בין הקטלוגים, השיעורים והסוכנים. שיעור 17 פועל מקומית עם Foundry Local ואין לו נקודת קצה מתארחת, ולכן בודקים אותו באמצעות הפעלה ישירה של המחברת שלו.

## סגנון קוד

### מוסכמות Python

- **גרסת Python**: 3.12+
- **סגנון קוד**: פעלו לפי מוסכמות Python PEP 8 המקובלות
- **מחברות**: השתמשו בתאי Markdown ברורים להסברת מושגים
- **ייבואים**: קבצו ייבואים של הספרייה הסטנדרטית, ספריות צד שלישי וייבואים מקומיים

### מוסכמות למחברות Jupyter

- הוסיפו תאי Markdown תיאוריים לפני תאי הקוד
- הוסיפו למחברות דוגמאות פלט לעיון
- השתמשו בשמות משתנים ברורים התואמים למושגים שבשיעור
- שמרו על סדר הרצה ליניארי של המחברת (תא 1 → 2 → 3...)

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

מאגר זה משתמש ב-Markdown לתיעוד:
- קובצי README בכל תיקיית שיעור
- קובץ README.md ראשי בשורש המאגר
- מערכת תרגום אוטומטית באמצעות GitHub Actions

### צינור/CI/CD

נמצא ב- `.github/workflows/`:

1. **co-op-translator.yml** - תרגום אוטומטי ליותר מ-50 שפות
2. **welcome-issue.yml** - קבלת פנים ליוצרים של בעיות חדשות
3. **welcome-pr.yml** - קבלת פנים לתורמים חדשים של בקשות משיכה

### פריסה

זהו מאגר לימודי — אין תהליך פריסה. המשתמשים יכולים:
1. לשכפל את המאגר או ליצור ממנו מזלג
2. להריץ מחברות מקומית או ב-GitHub Codespaces
3. ללמוד על ידי שינוי והתנסות בדוגמאות

## הנחיות לבקשות משיכה

### לפני השליחה

1. **בדקו את השינויים שלכם:**
   - הריצו במלואן את המחברות שהושפעו
   - ודאו שכל התאים פועלים ללא שגיאות
   - בדקו שהפלטים מתאימים

2. **עדכוני תיעוד:**
   - עדכנו את README.md אם מוסיפים מושגים חדשים
   - הוסיפו הערות במחברות עבור קוד מורכב
   - ודאו שתאי Markdown מסבירים את המטרה

3. **שינויים בקבצים:**
   - הימנעו מהכללת `.env` קובצי (השתמשו ב- `.env.example`)
   - אל תכללו `venv/` או `__pycache__/` ספריות
   - השאירו פלטים במחברות כשהם מדגימים מושגים
   - הסירו קבצים זמניים ומחברות גיבוי (`*-backup.ipynb`)

### תבנית לכותרת PR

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

### תקלות נפוצות

1. **אי-התאמה בגרסת Python:**
   - ודאו שמשתמשים ב-Python 3.12 ומעלה
   - ייתכן שחלק מהחבילות לא יעבדו בגרסאות ישנות יותר
   - השתמשו ב- `python3 -m venv` כדי לציין במפורש את גרסת Python

2. **משתני סביבה:**
   - הקפידו ליצור תמיד `.env` מתוך `.env.example`
   - אל תכללו `.env` קובץ (הוא נמצא ב- `.gitignore`)
   - התחברו באמצעות `az login` לאימות Entra ID ללא מפתח

3. **התנגשויות בין חבילות:**
   - השתמשו בסביבה וירטואלית חדשה
   - התקינו מתוך `requirements.txt` במקום להתקין חבילות בנפרד
   - ייתכן שחלק מהמחברות ידרשו חבילות נוספות המוזכרות בתאי Markdown שלהן

4. **שירותי Azure:**
   - שירותי Azure AI דורשים מינוי פעיל
   - חלק מהתכונות זמינות באזורים מסוימים בלבד
   - ודאו שפריסת מודל Azure OpenAI שלכם תומכת ב-Responses API

### מסלול למידה

התקדמות מומלצת לאורך השיעורים:
1. **00-course-setup** - התחילו כאן כדי להגדיר את הסביבה
2. **01-intro-to-ai-agents** - הכירו את יסודות סוכני ה-AI
3. **02-explore-agentic-frameworks** - למדו על מסגרות עבודה שונות
4. **03-agentic-design-patterns** - תבניות תכנון מרכזיות
5. המשיכו לפי הסדר בשיעורים הממוספרים

### בחירת מסגרת עבודה

בחרו מסגרת עבודה וסביבת ריצה בהתאם למטרות שלכם:
- **רוב דוגמאות Python בענן**: Microsoft Agent Framework (MAF) עם `FoundryChatClient`; `as_agent()` יוצר סוכן בתהליך.
- **חריגים**: חלק מהדוגמאות קוראות ישירות ל-Azure OpenAI, ושיעור 17 משתמש ב-Foundry Local. בדקו את קובץ README של השיעור לקבלת מידע על הדרישות המוקדמות שלו.
- **סוכני הנחיות בצד השרת** דורשים קריאה מפורשת ליצירת גרסת סוכן. אירוח קוד של מסגרת עבודה הוא שלב פריסה נפרד; ראו שיעורים 02 ו-16.

### קבלת עזרה

- הצטרפו אל [שרת Discord של קהילת Microsoft Foundry](https://aka.ms/ai-agents/discord)
- עיינו בקובצי README של השיעורים לקבלת הנחיות ספציפיות
- בדקו את [README.md](./README.md) הראשי לקבלת סקירה כללית של הקורס
- עיינו ב- [הגדרת הקורס](./00-course-setup/README.md) לקבלת הוראות מפורטות להגדרה

### תרומה

זהו פרויקט לימודי פתוח. נשמח לקבל תרומות:
- שיפור דוגמאות קוד
- תיקון שגיאות הקלדה או שגיאות אחרות
- הוספת הערות הבהרה
- הצעת נושאים חדשים לשיעורים
- תרגום לשפות נוספות

ראו [בעיות ב-GitHub](https://github.com/microsoft/ai-agents-for-beginners/issues) לקבלת מידע על צרכים עדכניים.

## הקשר ייחודי לפרויקט

### תמיכה בריבוי שפות

מאגר זה משתמש במערכת תרגום אוטומטית:
- נתמכות יותר מ-50 שפות
- התרגומים נמצאים בספריות `/translations/<lang-code>/` ייעודיות
- תהליך העבודה של GitHub Actions מטפל בעדכוני התרגום
- קובצי המקור באנגלית נמצאים בשורש המאגר

### מבנה השיעורים

כל שיעור פועל לפי מבנה אחיד:
1. תמונה ממוזערת של סרטון עם קישור
2. תוכן כתוב של השיעור (README.md)
3. דוגמאות קוד בכמה מסגרות עבודה
4. יעדי למידה ודרישות מוקדמות
5. קישורים למשאבי למידה נוספים

### מתן שמות לדוגמאות קוד

תבנית: `<lesson-number>-python-agent-framework.ipynb`
- `01-python-agent-framework.ipynb` - שיעור 1, MAF Python
- `14-sequential.ipynb` - שיעור 14, תבניות מתקדמות של MAF
- `16-python-agent-framework.ipynb` - שיעור 16, סוכן תמיכה בלקוחות בסביבת ייצור
- `17-local-agent-foundry-local.ipynb` - שיעור 17, סוכן מקומי עם Foundry Local + Qwen

### ספריות מיוחדות

- `translated_images/` - תמונות מותאמות לשפות עבור תרגומים
- `images/` - תמונות מקור לתוכן באנגלית
- `.devcontainer/` - תצורת מכל הפיתוח של VS Code
- `.github/` - תהליכי עבודה ותבניות של GitHub Actions

### תלויות

חבילות מרכזיות מתוך `requirements.txt`:
- `agent-framework-core`, `agent-framework-foundry`, `agent-framework-openai`, `agent-framework-orchestrations` - Microsoft Agent Framework ושילובי הקורס
- `azure-ai-projects` - פרויקטים של Microsoft Foundry וגרסאות סוכנים
- `azure-identity` - אימות Azure (AzureCliCredential)
- `azure-search-documents` - שילוב עם Azure AI Search
- `mcp[cli]` - תמיכה ב-Model Context Protocol

לקוחות A2A מרוחקים אופציונליים משתמשים ב- `agent-framework-a2a` וב- `a2a-sdk`המוצמדים בנפרד ב- `11-agentic-protocols/code_samples/requirements-a2a.txt`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->