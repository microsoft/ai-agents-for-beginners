# קובצי קבלה לדוגמה

ארבעה קובצי קבלה שנוצרו מראש, לעיון בלי להריץ את המחברת.

| קובץ | מהו |
|---|---|
| `01_valid_receipt.json` | קבלה חתומה תקפה עבור `lookup_flights` קריאה לכלי. האימות מחזיר True. |
| `02_tampered_receipt.json` | אותה קבלה, עם שדה אחד ששונה לאחר החתימה. האימות מחזיר False. |
| `03_chain_three_receipts.json` | שרשרת של שלוש קבלות תקפות (חיפוש, החזקה, הזמנה) עם `previous_receipt_hash` קישור של כל אחת לקודמתה. |
| `04_resigned_receipt.json` | אותה קבלה לאחר שחובלה ונחתמה מחדש על ידי תוקף, כאשר המפתח הציבורי שלו מוטמע בה. האימות מצליח מול המפתח שבתוכה, אך נכשל מול מפתח המנפיק. |

קובצי הדוגמה חותמים ישירות על בתים קנוניים של המטען בפורמט JCS באמצעות Ed25519.
SHA-256 עדיין משמש לסיכומי תוכן ולקישורים בשרשרת הקבלות, ולא בתור
גיבוב מקדים נוסף לפני החתימה.

## אימות הדוגמאות

ב־ `18-signed-receipts.ipynb`, הריצו תחילה את Setup ואת Sections 1 עד 3.
Section 3 מגדיר את `verify_chain`; Sections 1 ו־2 לבדם אינם מספיקים.
לאחר מכן הריצו את הבלוק הבא בתא חדש, כאשר ספריית העבודה של המחברת
מוגדרת ל־ `18-securing-ai-agents/code_samples`. הנתיבים לקובצי הדוגמה שלהלן הם יחסיים
לספרייה זו.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### בדיקת הדוגמה ללא Jupyter

משורש המאגר, התקינו את התלויות של השיעור והריצו:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

בדיקות אלה מריצות את דוגמאות Python שבמחברת ואת קטע README המדויק
שלמעלה. הן גם מוודאות שתוכנות האימות דוחות שינויים זדוניים ומפתחות שלא הוצמדו מראש. הבדיקות מדלגות על תא
ההגדרה של המחברת, משום שהתלויות `%pip` מותקנות בנפרד. הן אינן משנות את המחברת או את קובצי הדוגמה.
אלה הבדיקות מריצות את קוד המחברת ואת קטע ה־README המדויק שלמעלה. הן גם מוודאות שתוכנות האימות דוחות שינויים זדוניים ומפתחות שלא הוצמדו מראש. הבדיקות מדלגות על תא ההגדרה של המחברת, משום שהתלויות מותקנות בנפרד. הן אינן משנות את המחברת או את קובצי הדוגמה.

## כיצד נוצרו אלה

קובצי הדוגמה משתמשים באותו נתיב קוד כמו המחברת, עם מפתח חתימה קבוע אחד וחותמות זמן קבועות, כדי להבטיח שחזור זהה של הבתים. כדי ליצור אותם מחדש:
כדי ליצור מחדש:

```bash
python3 generate_fixtures.py
```

(הסקריפט נמצא ב־ `generate_fixtures.py` בתיקייה זו.)

`../test_signed_receipts.py` בודק את כל אלה באופן אוטומטי: הוא מריץ את
הקוד של המחברת, מאמת את ארבעת קובצי הדוגמה האלה באמצעות
`verify_receipt` וגם `verify_chain`, ומוודא שיצירה מחדש של קובצי הדוגמה מפיקה בתים זהים. מתוך
משורש המאגר, `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## מה התלמידים לומדים מעיון ב־JSON הגולמי

קריאת פורמט הקבלה הגולמי עוזרת לפתח הבנה אינטואיטיבית, שלא תמיד מתקבלת מהתאים במחברת.
תלמידים שמעיינים במהירות ב־JSON מבחינים לעיתים קרובות בדברים הבאים:

1. החתימה היא מחרוזת אטומה בקידוד base64url, אבל כל שאר השדות הם JSON קריא
   לאדם. החתימה אינה מצפינה את התוכן, אלא מעידה על אמיתותו.
2. ה־ `public_key` מוטמע בקבלה, מה שהופך את הקובץ ל־
   עצמאי, אך אינו המפתח שמבקר מאמת מולו. השוו
   `02_tampered_receipt.json` ל־ `04_resigned_receipt.json`: שניהם
   שונו לאחר החתימה, אך השני נחתם מחדש באמצעות המפתח של התוקף
   עצמו, ולכן האימות מצליח מול המפתח שהוא מכיל. המפתח המוטמע
   מראה שהקובץ עקבי מבחינה פנימית. רק מפתח שהתקבל
   ממקור אחר מגלה מי הנפיק אותו.
3. שינוי תו יחיד בכל שדה שמחוץ ל־ `signature`, ואז
   השוואה מחדש של הקובץ הזה ל־ `02_tampered_receipt.json`, הופכים את
   המנגנון ברמת הבתים למוחשי.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->