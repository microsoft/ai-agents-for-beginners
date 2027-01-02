# דוגמה לשרת MCP של Github

## תיאור

זוהי הדגמה שנוצרה עבור האקתון סוכני הבינה המלאכותית, שנערך במסגרת Microsoft Reactor.

הכלים משמשים להמלצה על פרויקטים להאקתון על סמך מאגרי ה-Github של המשתמש.
הדבר מתבצע כך:

1. **סוכן Github** - משתמש בשרת MCP של Github כדי לאחזר מאגרים ומידע עליהם.
2. **סוכן ההאקתון** - מקבל את הנתונים מסוכן Github ומציע רעיונות יצירתיים לפרויקטים להאקתון, על סמך הפרויקטים, שפות התכנות שבהן המשתמש משתמש והמסלולים של האקתון סוכני הבינה המלאכותית.
3. **סוכן האירועים** - על סמך ההצעות של סוכן ההאקתון, סוכן האירועים ימליץ על אירועים רלוונטיים מסדרת האקתון סוכני הבינה המלאכותית.
## הפעלת הקוד 

### התקנת התלויות

ממשק המשתמש האופציונלי הזה של Chainlit משתמש בשילוב המובנה של Chainlit עם MCP. Chainlit
2.12.0 דורשת כעת `mcp<2`, בעוד שבדוגמאות MCP האחרות של הקורס נעשה שימוש ב-
יש להשאיר את ההדגמה הזו בסביבה וירטואלית משלה:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### משתני סביבה

בהדגמה הזו נעשה שימוש ב-Microsoft Agent Framework, ב-Azure OpenAI Service, בשרת MCP של Github וב-Azure AI Search.

ודאו שמשתני הסביבה המתאימים מוגדרים לשימוש בכלים האלה:

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## הפעלת שרת Chainlit

כדי להתחבר לשרת MCP, ההדגמה הזו משתמשת ב-Chainlit כממשק צ'אט. 

כדי להפעיל את השרת, השתמשו בפקודה הבאה במסוף:

```bash
chainlit run app.py -w
```

פעולה זו אמורה להפעיל את שרת Chainlit בכתובת `localhost:8000` וגם לאכלס את אינדקס Azure AI Search שלכם בתוכן של `event-descriptions.md` תוכן. 

## התחברות לשרת MCP

כדי להתחבר לשרת MCP של Github, בחרו בסמל ה"תקע" שמתחת לתיבת הצ'אט "הקלידו את הודעתכם כאן..":

![התחברות ל-MCP](../../../../../translated_images/he/mcp-chainlit-1.7ed66d648e3cfb28.webp)

משם תוכלו ללחוץ על "Connect an MCP" כדי להוסיף את הפקודה להתחברות לשרת MCP של Github:

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

החליפו את "[YOUR PERSONAL ACCESS TOKEN]" באסימון הגישה האישי שלכם. 

לאחר ההתחברות, אמור להופיע סימן (1) ליד סמל התקע, כדי לאשר שהחיבור פעיל. אם לא, נסו להפעיל מחדש את שרת chainlit באמצעות `chainlit run app.py -w`.

## שימוש בהדגמה 

כדי להתחיל את תהליך העבודה של הסוכן להמלצה על פרויקטים להאקתון, אפשר לכתוב הודעה כגון: 

"המלץ על פרויקטים להאקתון עבור משתמש Github בשם koreyspace"

סוכן הניתוב ינתח את בקשתכם ויקבע איזה שילוב של סוכנים (GitHub, Hackathon ו-Events) מתאים ביותר לטיפול בשאילתה שלכם. הסוכנים פועלים יחד כדי לספק המלצות מקיפות, המבוססות על ניתוח מאגרי GitHub, גיבוש רעיונות לפרויקטים ואירועי טכנולוגיה רלוונטיים.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->