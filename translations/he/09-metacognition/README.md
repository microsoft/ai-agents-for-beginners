[![תכנון רב-סוכני](../../../translated_images/he/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור)_
# מטא-קוגניציה בסוכני AI

## מבוא

[מחברת Python](./code_samples/09-python-agent-framework.ipynb) פועלת בפרויקט Foundry באמצעות הכניסה שלכם ל-CLI. פעלו לפי [הגדרת הקורס](../00-course-setup/README.md#verify-your-setup); אין צורך במפתח ה-API שמוצג בדוגמה נפרדת למטה כדי להשתמש במחברת.

ברוכים הבאים לשיעור על מטא-קוגניציה בסוכני AI! פרק זה מיועד למתחילים שמתעניינים באופן שבו סוכני AI יכולים לחשוב על תהליכי החשיבה של עצמם. בסוף השיעור תבינו מושגים מרכזיים ותכירו דוגמאות מעשיות ליישום מטא-קוגניציה בתכנון סוכני AI.

## מטרות הלמידה

לאחר השלמת השיעור תוכלו:

1. להבין את ההשלכות של לולאות חשיבה בהגדרות של סוכנים.
2. להשתמש בטכניקות תכנון והערכה כדי לסייע לסוכנים שמתקנים את עצמם.
3. ליצור סוכנים משלכם שמסוגלים לשנות קוד כדי לבצע משימות.

## מבוא למטא-קוגניציה

מטא-קוגניציה מתייחסת לתהליכים קוגניטיביים מסדר גבוה, הכוללים חשיבה על תהליכי החשיבה של האדם עצמו. עבור סוכני AI, פירוש הדבר הוא היכולת להעריך ולשנות את פעולותיהם על סמך מודעות עצמית וחוויות קודמות. מטא-קוגניציה, או "חשיבה על חשיבה", היא מושג חשוב בפיתוח מערכות AI סוכניות. היא כוללת מודעות של מערכות AI לתהליכים הפנימיים של עצמן, ואת יכולתן לנטר, לווסת ולהתאים את התנהגותן בהתאם. בדומה למה שאנחנו עושים כשאנחנו קוראים את המצב או מתבוננים בבעיה. מודעות עצמית זו יכולה לעזור למערכות AI לקבל החלטות טובות יותר, לזהות שגיאות ולשפר את ביצועיהן לאורך זמן — ושוב, לקשור זאת למבחן טיורינג ולוויכוח בשאלה אם AI עומד להשתלט.

בהקשר של מערכות AI סוכניות, מטא-קוגניציה יכולה לסייע בהתמודדות עם כמה אתגרים, כגון:
- שקיפות: הבטחה שמערכות AI יוכלו להסביר את ההיגיון ואת ההחלטות שלהן.
- חשיבה: שיפור היכולת של מערכות AI לסנתז מידע ולקבל החלטות מושכלות.
- הסתגלות: מתן אפשרות למערכות AI להסתגל לסביבות חדשות ולתנאים משתנים.
- תפיסה: שיפור הדיוק של מערכות AI בזיהוי ובפירוש נתונים מהסביבה שלהן.

### מהי מטא-קוגניציה?

מטא-קוגניציה, או "חשיבה על חשיבה", היא תהליך קוגניטיבי מסדר גבוה הכולל מודעות עצמית וויסות עצמי של התהליכים הקוגניטיביים של האדם. בתחום ה-AI, מטא-קוגניציה מאפשרת לסוכנים להעריך ולהתאים את האסטרטגיות והפעולות שלהם, וכך לשפר את יכולות פתרון הבעיות וקבלת ההחלטות. הבנת המטא-קוגניציה תאפשר לכם לתכנן סוכני AI שהם לא רק אינטליגנטיים יותר, אלא גם מסתגלים ויעילים יותר. במטא-קוגניציה אמיתית, הייתם רואים את ה-AI מסיק במפורש מסקנות על תהליך ההסקה של עצמו.

דוגמה: "תעדפתי טיסות זולות יותר כי… אולי אני מפספס טיסות ישירות, אז כדאי לי לבדוק שוב.".
מעקב אחר האופן שבו או הסיבה שבגללה נבחר מסלול מסוים.
- ציון הטעויות שנעשו בגלל הסתמכות יתר על העדפות המשתמש מהפעם הקודמת, ושינוי אסטרטגיית קבלת ההחלטות — ולא רק ההמלצה הסופית.
- אבחון דפוסים כמו: "בכל פעם שאני רואה שהמשתמש אומר 'צפוף מדי', עליי לא רק להסיר אטרקציות מסוימות, אלא גם להבין ששיטת בחירת 'האטרקציות המובילות' שלי לקויה אם אני מדרג תמיד לפי פופולריות."

### חשיבות המטא-קוגניציה בסוכני AI

למטא-קוגניציה תפקיד מכריע בתכנון סוכני AI מכמה סיבות:

![חשיבות המטא-קוגניציה](../../../translated_images/he/importance-of-metacognition.b381afe9aae352f7.webp)

- התבוננות עצמית: סוכנים יכולים להעריך את הביצועים שלהם ולזהות תחומים לשיפור.
- יכולת הסתגלות: סוכנים יכולים לשנות את האסטרטגיות שלהם על סמך חוויות קודמות וסביבות משתנות.
- תיקון שגיאות: סוכנים יכולים לזהות ולתקן שגיאות באופן אוטונומי, וכך להגיע לתוצאות מדויקות יותר.
- ניהול משאבים: סוכנים יכולים לייעל את השימוש במשאבים, כגון זמן וכוח חישוב, באמצעות תכנון והערכה של פעולותיהם.

## רכיבים של סוכן AI

לפני שנצלול לתהליכים מטא-קוגניטיביים, חשוב להבין את הרכיבים הבסיסיים של סוכן AI. סוכן AI מורכב בדרך כלל מאלה:

- פרסונה: האישיות והמאפיינים של הסוכן, שמגדירים כיצד הוא מתקשר עם משתמשים.
- כלים: היכולות והפונקציות שהסוכן יכול לבצע.
- מיומנויות: הידע והמומחיות של הסוכן.

רכיבים אלה פועלים יחד כדי ליצור "יחידת מומחיות" שמסוגלת לבצע משימות מסוימות.

**דוגמה**:
חשבו על סוכן נסיעות — שירותי סוכנים שלא רק מתכננים את החופשה שלכם, אלא גם מתאימים את המסלול שלהם על סמך נתונים בזמן אמת וחוויות קודמות של מסעות לקוחות.

### דוגמה: מטא-קוגניציה בשירות של סוכן נסיעות

דמיינו שאתם מתכננים שירות של סוכן נסיעות המופעל באמצעות AI. סוכן זה, "סוכן הנסיעות", מסייע למשתמשים בתכנון החופשות שלהם. כדי לשלב מטא-קוגניציה, סוכני נסיעות צריכים להעריך ולשנות את פעולותיהם על סמך מודעות עצמית וחוויות קודמות. כך מטא-קוגניציה יכולה לבוא לידי ביטוי:

#### המשימה הנוכחית

המשימה הנוכחית היא לעזור למשתמש לתכנן נסיעה לפריז.

#### שלבים לביצוע המשימה

1. **איסוף העדפות המשתמש**: שאלו את המשתמש על תאריכי הנסיעה, התקציב, תחומי העניין שלו (למשל, מוזיאונים, מטבח, קניות) וכל דרישה מיוחדת.
2. **אחזור מידע**: חפשו אפשרויות טיסה, מקומות לינה, אטרקציות ומסעדות התואמים להעדפות המשתמש.
3. **יצירת המלצות**: ספקו מסלול אישי הכולל פרטי טיסות, הזמנות מלון ופעילויות מומלצות.
4. **התאמה על סמך משוב**: בקשו מהמשתמש משוב על ההמלצות ובצעו את ההתאמות הנדרשות.

#### משאבים נדרשים

- גישה למאגרי מידע של הזמנת טיסות ומלונות.
- מידע על אטרקציות ומסעדות בפריז.
- נתוני משוב משתמשים מאינטראקציות קודמות.

#### ניסיון והתבוננות עצמית

סוכן הנסיעות משתמש במטא-קוגניציה כדי להעריך את ביצועיו וללמוד מחוויות קודמות. לדוגמה:

1. **ניתוח משוב משתמשים**: סוכן הנסיעות בוחן את משוב המשתמשים כדי לקבוע אילו המלצות התקבלו היטב ואילו לא. בהתאם לכך הוא מתאים את הצעותיו העתידיות.
2. **יכולת הסתגלות**: אם משתמש ציין בעבר שהוא לא אוהב מקומות צפופים, סוכן הנסיעות יימנע בעתיד מהמלצה על אתרי תיירות פופולריים בשעות העומס.
3. **תיקון שגיאות**: אם סוכן הנסיעות טעה בהזמנה קודמת, למשל המליץ על מלון שהיה בתפוסה מלאה, הוא לומד לבדוק את הזמינות בקפדנות רבה יותר לפני מתן המלצות.

#### דוגמה מעשית למפתחים

הנה דוגמה פשוטה לאופן שבו הקוד של סוכן הנסיעות עשוי להיראות כאשר משלבים בו מטא-קוגניציה:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        # Search for flights, hotels, and attractions based on preferences
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        # Analyze feedback and adjust future recommendations
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

#### למה מטא-קוגניציה חשובה

- **התבוננות עצמית**: סוכנים יכולים לנתח את הביצועים שלהם ולזהות תחומים לשיפור.
- **יכולת הסתגלות**: סוכנים יכולים לשנות אסטרטגיות על סמך משוב ותנאים משתנים.
- **תיקון שגיאות**: סוכנים יכולים לזהות ולתקן טעויות באופן אוטונומי.
- **ניהול משאבים**: סוכנים יכולים לייעל את השימוש במשאבים, כגון זמן וכוח חישוב.

באמצעות שילוב מטא-קוגניציה, סוכן הנסיעות יכול לספק המלצות נסיעה אישיות ומדויקות יותר, ובכך לשפר את חוויית המשתמש הכוללת.

---

## 2. תכנון בסוכנים

תכנון הוא רכיב קריטי בהתנהגות של סוכן AI. הוא כולל מתווה של השלבים הנדרשים להשגת מטרה, תוך התחשבות במצב הנוכחי, במשאבים ובמכשולים אפשריים.

### מרכיבי התכנון

- **המשימה הנוכחית**: הגדירו את המשימה בבירור.
- **שלבים לביצוע המשימה**: חלקו את המשימה לשלבים שניתן לנהל.
- **משאבים נדרשים**: זהו את המשאבים הנחוצים.
- **ניסיון**: השתמשו בחוויות קודמות כדי להנחות את התכנון.

**דוגמה**:
אלה השלבים שסוכן הנסיעות צריך לבצע כדי לסייע למשתמש לתכנן את נסיעתו ביעילות:

### שלבים עבור סוכן הנסיעות

1. **איסוף העדפות המשתמש**
   - בקשו מהמשתמש פרטים על תאריכי הנסיעה, התקציב, תחומי העניין וכל דרישה מיוחדת.
   - דוגמאות: "מתי אתם מתכננים לנסוע?" "מה טווח התקציב שלכם?" "אילו פעילויות אתם אוהבים לעשות בחופשה?"

2. **אחזור מידע**
   - חפשו אפשרויות נסיעה רלוונטיות על סמך העדפות המשתמש.
   - **טיסות**: חפשו טיסות זמינות במסגרת התקציב של המשתמש ובתאריכי הנסיעה המועדפים עליו.
   - **מקומות לינה**: מצאו מלונות או נכסים להשכרה התואמים להעדפות המשתמש בנוגע למיקום, למחיר ולשירותים.
   - **אטרקציות ומסעדות**: זהו אטרקציות פופולריות, פעילויות ואפשרויות לסעודה התואמות לתחומי העניין של המשתמש.

3. **יצירת המלצות**
   - רכזו את המידע שאוחזר למסלול אישי.
   - ספקו פרטים כגון אפשרויות טיסה, הזמנות מלון ופעילויות מומלצות, תוך הקפדה להתאים את ההמלצות להעדפות המשתמש.

4. **הצגת המסלול למשתמש**
   - שתפו את המשתמש במסלול המוצע כדי שיוכל לעיין בו.
   - דוגמה: "הנה מסלול מוצע לנסיעה שלכם לפריז. הוא כולל פרטי טיסות, הזמנות מלון ורשימה של פעילויות ומסעדות מומלצות. אשמח לשמוע מה דעתכם!"

5. **איסוף משוב**
   - בקשו מהמשתמש משוב על המסלול המוצע.
   - דוגמאות: "האם אפשרויות הטיסה מוצאות חן בעיניכם?" "האם המלון מתאים לצרכים שלכם?" "האם יש פעילויות שתרצו להוסיף או להסיר?"

6. **התאמה על סמך משוב**
   - שנו את המסלול בהתאם למשוב המשתמש.
   - בצעו את השינויים הנדרשים בהמלצות על טיסות, מקומות לינה ופעילויות כדי להתאים אותן טוב יותר להעדפות המשתמש.

7. **אישור סופי**
   - הציגו למשתמש את המסלול המעודכן לקבלת אישור סופי.
   - דוגמה: "ביצעתי את ההתאמות בהתאם למשוב שלכם. הנה המסלול המעודכן. הכול נראה לכם טוב?"

8. **הזמנת מקומות ואישורם**
   - לאחר שהמשתמש מאשר את המסלול, המשיכו להזמנת טיסות, מקומות לינה וכל פעילות שתוכננה מראש.
   - שלחו למשתמש את פרטי האישור.

9. **מתן תמיכה שוטפת**
   - הישארו זמינים לסייע למשתמש בכל שינוי או בקשה נוספת לפני הנסיעה ובמהלכה.
   - דוגמה: "אם תזדקקו לסיוע נוסף במהלך הנסיעה, אתם מוזמנים לפנות אליי בכל עת!"

### דוגמה לאינטראקציה

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)

# Example usage within a booing request
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
travel_agent.adjust_based_on_feedback(feedback)
```

## 3. מערכת RAG מתקנת

ראשית, נתחיל בהבנת ההבדל בין כלי RAG לבין טעינת הקשר מקדימה

![RAG לעומת טעינת הקשר](../../../translated_images/he/rag-vs-context.9eae588520c00921.webp)

### יצירה מועשרת באחזור (RAG)

RAG משלבת מערכת אחזור עם מודל גנרטיבי. כאשר מתבצעת שאילתה, מערכת האחזור מביאה מסמכים או נתונים רלוונטיים ממקור חיצוני, ומשתמשת במידע שאוחזר כדי להעשיר את הקלט למודל הגנרטיבי. הדבר עוזר למודל ליצור תגובות מדויקות ורלוונטיות יותר להקשר.

במערכת RAG, הסוכן מאחזר מידע רלוונטי ממאגר ידע ומשתמש בו כדי ליצור תגובות או פעולות מתאימות.

### גישת RAG מתקנת

גישת RAG המתקנת מתמקדת בשימוש בטכניקות RAG כדי לתקן שגיאות ולשפר את הדיוק של סוכני AI. היא כוללת:

1. **טכניקת הנחיה**: שימוש בהנחיות ספציפיות כדי לכוון את הסוכן לאחזור מידע רלוונטי.
2. **כלי**: הטמעת אלגוריתמים ומנגנונים שמאפשרים לסוכן להעריך את הרלוונטיות של המידע שאוחזר וליצור תגובות מדויקות.
3. **הערכה**: הערכה מתמשכת של ביצועי הסוכן וביצוע התאמות לשיפור הדיוק והיעילות שלו.

#### דוגמה: RAG מתקנת בסוכן חיפוש

חשבו על סוכן חיפוש שמאחזר מידע מהאינטרנט כדי לענות על שאילתות משתמשים. גישת RAG מתקנת עשויה לכלול:

1. **טכניקת הנחיה**: ניסוח שאילתות חיפוש על סמך קלט המשתמש.
2. **כלי**: שימוש בעיבוד שפה טבעית ובאלגוריתמים של למידת מכונה כדי לדרג ולסנן תוצאות חיפוש.
3. **הערכה**: ניתוח משוב משתמשים כדי לזהות אי-דיוקים במידע שאוחזר ולתקן אותם.

### RAG מתקנת בסוכן הנסיעות

RAG מתקנת (יצירה מועשרת באחזור) משפרת את יכולתו של AI לאחזר וליצור מידע תוך תיקון אי-דיוקים. נראה כיצד סוכן הנסיעות יכול להשתמש בגישת RAG מתקנת כדי לספק המלצות נסיעה מדויקות ורלוונטיות יותר.

התהליך כולל:

- **טכניקת הנחיה:** שימוש בהנחיות ספציפיות כדי לכוון את הסוכן לאחזור מידע רלוונטי.
- **כלי:** הטמעת אלגוריתמים ומנגנונים שמאפשרים לסוכן להעריך את הרלוונטיות של המידע שאוחזר וליצור תגובות מדויקות.
- **הערכה:** הערכה מתמשכת של ביצועי הסוכן וביצוע התאמות לשיפור הדיוק והיעילות שלו.

#### שלבים ליישום RAG מתקנת בסוכן הנסיעות

1. **אינטראקציה ראשונית עם המשתמש**
   - סוכן הנסיעות אוסף מהמשתמש העדפות ראשוניות, כגון היעד, תאריכי הנסיעה, התקציב ותחומי העניין.
   - דוגמה:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **אחזור מידע**
   - סוכן הנסיעות מאחזר מידע על טיסות, מקומות לינה, אטרקציות ומסעדות על סמך העדפות המשתמש.
   - דוגמה:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **יצירת המלצות ראשוניות**
   - סוכן הנסיעות משתמש במידע שאוחזר כדי ליצור מסלול אישי.
   - דוגמה:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **איסוף משוב מהמשתמש**
   - סוכן הנסיעות מבקש מהמשתמש משוב על ההמלצות הראשוניות.
   - דוגמה:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **תהליך RAG מתקן**
   - **טכניקת הנחיה**: סוכן הנסיעות מנסח שאילתות חיפוש חדשות על סמך משוב המשתמש.
     - דוגמה:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **כלי**: סוכן הנסיעות משתמש באלגוריתמים כדי לדרג ולסנן תוצאות חיפוש חדשות, תוך הדגשת הרלוונטיות על סמך משוב המשתמש.
     - דוגמה:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **הערכה**: סוכן הנסיעות מעריך באופן מתמשך את הרלוונטיות והדיוק של המלצותיו באמצעות ניתוח משוב המשתמש וביצוע ההתאמות הנדרשות.
     - דוגמה:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### דוגמה מעשית

הנה דוגמת קוד Python פשוטה המשלבת את גישת RAG המתקנת בסוכן הנסיעות:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        itinerary = create_itinerary(flights, hotels, attractions)
        return itinerary

    def adjust_based_on_feedback(self, feedback):
        self.experience_data.append(feedback)
        self.user_preferences = adjust_preferences(self.user_preferences, feedback)
        new_itinerary = self.generate_recommendations()
        return new_itinerary

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
new_itinerary = travel_agent.adjust_based_on_feedback(feedback)
print("Updated Itinerary:", new_itinerary)
```

### טעינת הקשר מראש

טעינת הקשר מראש כוללת טעינה של הקשר רלוונטי או מידע רקע למודל לפני עיבוד שאילתה. פירוש הדבר הוא שלמודל יש גישה למידע הזה כבר מההתחלה, והדבר יכול לעזור לו ליצור תגובות מושכלות יותר בלי צורך לאחזר נתונים נוספים במהלך התהליך.

הנה דוגמה פשוטה לאופן שבו טעינת הקשר מראש עשויה להיראות ביישום של סוכן נסיעות ב-Python:

```python
class TravelAgent:
    def __init__(self):
        # Pre-load popular destinations and their information
        self.context = {
            "Paris": {"country": "France", "currency": "Euro", "language": "French", "attractions": ["Eiffel Tower", "Louvre Museum"]},
            "Tokyo": {"country": "Japan", "currency": "Yen", "language": "Japanese", "attractions": ["Tokyo Tower", "Shibuya Crossing"]},
            "New York": {"country": "USA", "currency": "Dollar", "language": "English", "attractions": ["Statue of Liberty", "Times Square"]},
            "Sydney": {"country": "Australia", "currency": "Dollar", "language": "English", "attractions": ["Sydney Opera House", "Bondi Beach"]}
        }

    def get_destination_info(self, destination):
        # Fetch destination information from pre-loaded context
        info = self.context.get(destination)
        if info:
            return f"{destination}:\nCountry: {info['country']}\nCurrency: {info['currency']}\nLanguage: {info['language']}\nAttractions: {', '.join(info['attractions'])}"
        else:
            return f"Sorry, we don't have information on {destination}."

# Example usage
travel_agent = TravelAgent()
print(travel_agent.get_destination_info("Paris"))
print(travel_agent.get_destination_info("Tokyo"))
```

#### הסבר

1. **אתחול (המתודה `__init__`)**: המחלקה `TravelAgent` טוענת מראש מילון המכיל מידע על יעדים פופולריים כגון פריז, טוקיו, ניו יורק וסידני. המילון כולל פרטים כגון המדינה, המטבע, השפה והאטרקציות המרכזיות של כל יעד.

2. **אחזור מידע (המתודה `get_destination_info`)**: כאשר משתמש שואל על יעד מסוים, המתודה `get_destination_info` מאחזרת את המידע הרלוונטי ממילון ההקשר שנטען מראש.

באמצעות טעינת ההקשר מראש, יישום סוכן הנסיעות יכול להשיב במהירות לשאילתות משתמשים, בלי צורך לאחזר את המידע הזה ממקור חיצוני בזמן אמת. כך היישום נעשה יעיל ותגובתי יותר.

### אתחול התוכנית באמצעות הגדרת יעד לפני ביצוע איטרציות

אתחול תוכנית באמצעות הגדרת יעד כרוך בהתחלה עם מטרה ברורה או תוצאה רצויה לנגד עינינו. הגדרה מוקדמת של היעד מאפשרת למודל להשתמש בו כעיקרון מנחה לאורך התהליך האיטרטיבי. כך אפשר להבטיח שכל איטרציה מקרבת להשגת התוצאה הרצויה, והתהליך נעשה יעיל וממוקד יותר.

הנה דוגמה לאופן שבו אפשר לאתחל תוכנית נסיעה עם יעד מוגדר לפני ביצוע איטרציות עבור סוכן נסיעות ב-Python:

### תרחיש

סוכן נסיעות רוצה לתכנן חופשה מותאמת אישית ללקוח. המטרה היא ליצור מסלול נסיעה שימקסם את שביעות רצונו של הלקוח בהתאם להעדפותיו ולתקציב שלו.

### שלבים

1. הגדרת העדפות הלקוח והתקציב שלו.
2. אתחול התוכנית הראשונית על סמך ההעדפות האלה.
3. ביצוע איטרציות לשיפור התוכנית, תוך מיטוב שביעות רצונו של הלקוח.

#### קוד Python

```python
class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def bootstrap_plan(self, preferences, budget):
        plan = []
        total_cost = 0

        for destination in self.destinations:
            if total_cost + destination['cost'] <= budget and self.match_preferences(destination, preferences):
                plan.append(destination)
                total_cost += destination['cost']

        return plan

    def match_preferences(self, destination, preferences):
        for key, value in preferences.items():
            if destination.get(key) != value:
                return False
        return True

    def iterate_plan(self, plan, preferences, budget):
        for i in range(len(plan)):
            for destination in self.destinations:
                if destination not in plan and self.match_preferences(destination, preferences) and self.calculate_cost(plan, destination) <= budget:
                    plan[i] = destination
                    break
        return plan

    def calculate_cost(self, plan, new_destination):
        return sum(destination['cost'] for destination in plan) + new_destination['cost']

# Example usage
destinations = [
    {"name": "Paris", "cost": 1000, "activity": "sightseeing"},
    {"name": "Tokyo", "cost": 1200, "activity": "shopping"},
    {"name": "New York", "cost": 900, "activity": "sightseeing"},
    {"name": "Sydney", "cost": 1100, "activity": "beach"},
]

preferences = {"activity": "sightseeing"}
budget = 2000

travel_agent = TravelAgent(destinations)
initial_plan = travel_agent.bootstrap_plan(preferences, budget)
print("Initial Plan:", initial_plan)

refined_plan = travel_agent.iterate_plan(initial_plan, preferences, budget)
print("Refined Plan:", refined_plan)
```

#### הסבר על הקוד

1. **אתחול (המתודה `__init__`)**: המחלקה `TravelAgent` מאותחלת עם רשימה של יעדים אפשריים, שלכל אחד מהם מאפיינים כגון שם, עלות וסוג פעילות.

2. **אתחול התוכנית (המתודה `bootstrap_plan`)**: מתודה זו יוצרת תוכנית נסיעה ראשונית על סמך העדפות הלקוח והתקציב שלו. היא עוברת על רשימת היעדים ומוסיפה אותם לתוכנית אם הם תואמים להעדפות הלקוח ונכללים בתקציב.

3. **התאמה להעדפות (המתודה `match_preferences`)**: מתודה זו בודקת אם יעד תואם להעדפות הלקוח.

4. **ביצוע איטרציות בתוכנית (המתודה `iterate_plan`)**: מתודה זו משפרת את התוכנית הראשונית באמצעות ניסיון להחליף כל יעד בתוכנית בהתאמה טובה יותר, תוך התחשבות בהעדפות הלקוח ובמגבלות התקציב.

5. **חישוב עלות (המתודה `calculate_cost`)**: מתודה זו מחשבת את העלות הכוללת של התוכנית הנוכחית, כולל יעד חדש אפשרי.

#### שימוש לדוגמה

- **תוכנית ראשונית**: סוכן הנסיעות יוצר תוכנית ראשונית על סמך העדפת הלקוח לביקור באתרי תיירות ותקציב של $2000.
- **תוכנית משופרת**: סוכן הנסיעות מבצע איטרציות בתוכנית וממטב אותה בהתאם להעדפות הלקוח ולתקציב שלו.

באמצעות אתחול התוכנית עם יעד ברור (למשל, מקסום שביעות רצון הלקוח) וביצוע איטרציות לשיפורה, סוכן הנסיעות יכול ליצור מסלול נסיעה מותאם אישית ומיטבי עבור הלקוח. גישה זו מבטיחה שתוכנית הנסיעה תואמת להעדפות הלקוח ולתקציב שלו כבר מההתחלה, ומשתפרת בכל איטרציה.

### ניצול LLM לדירוג מחדש ולניקוד

אפשר להשתמש במודלי שפה גדולים (LLMs) לדירוג מחדש ולניקוד, באמצעות הערכת הרלוונטיות והאיכות של מסמכים שאוחזרו או תגובות שנוצרו. כך התהליך עובד:

**אחזור:** שלב האחזור הראשוני שולף קבוצת מסמכים או תגובות מועמדים על סמך השאילתה.

**דירוג מחדש:** ה-LLM מעריך את המועמדים האלה ומדרג אותם מחדש על סמך הרלוונטיות והאיכות שלהם. שלב זה מבטיח שהמידע הרלוונטי והאיכותי ביותר יוצג ראשון.

**ניקוד:** ה-LLM מעניק ציון לכל מועמד, המשקף את הרלוונטיות והאיכות שלו. כך אפשר לבחור את התגובה או המסמך הטובים ביותר עבור המשתמש.

באמצעות ניצול LLMs לדירוג מחדש ולניקוד, המערכת יכולה לספק מידע מדויק ורלוונטי יותר מבחינה הקשרית, וכך לשפר את חוויית המשתמש הכוללת.

הנה דוגמה לאופן שבו סוכן נסיעות עשוי להשתמש במודל שפה גדול (LLM) כדי לדרג מחדש ולנקד יעדי נסיעה על סמך העדפות המשתמש ב-Python:

#### תרחיש - נסיעה בהתאם להעדפות

סוכן נסיעות רוצה להמליץ ללקוח על יעדי הנסיעה הטובים ביותר בהתאם להעדפותיו. ה-LLM יסייע בדירוג מחדש ובניקוד של היעדים, כדי להבטיח שיוצגו האפשרויות הרלוונטיות ביותר.

#### שלבים:

1. איסוף העדפות המשתמש.
2. אחזור רשימה של יעדי נסיעה אפשריים.
3. שימוש ב-LLM כדי לדרג מחדש ולנקד את היעדים בהתאם להעדפות המשתמש.

כך אפשר לעדכן את הדוגמה הקודמת כדי להשתמש בשירותי Azure OpenAI:

#### דרישות

1. יש צורך במינוי Azure.
2. יש ליצור משאב Azure OpenAI ולקבל את מפתח ה-API.

#### קוד Python לדוגמה

```python
import requests
import json

class TravelAgent:
    def __init__(self, destinations):
        self.destinations = destinations

    def get_recommendations(self, preferences, api_key, endpoint):
        # Generate a prompt for the Azure OpenAI
        prompt = self.generate_prompt(preferences)
        
        # Define headers and payload for the request
        headers = {
            'Content-Type': 'application/json',
            'Authorization': f'Bearer {api_key}'
        }
        payload = {
            "prompt": prompt,
            "max_tokens": 150,
            "temperature": 0.7
        }
        
        # Call the Azure OpenAI API to get the re-ranked and scored destinations
        response = requests.post(endpoint, headers=headers, json=payload)
        response_data = response.json()
        
        # Extract and return the recommendations
        recommendations = response_data['choices'][0]['text'].strip().split('\n')
        return recommendations

    def generate_prompt(self, preferences):
        prompt = "Here are the travel destinations ranked and scored based on the following user preferences:\n"
        for key, value in preferences.items():
            prompt += f"{key}: {value}\n"
        prompt += "\nDestinations:\n"
        for destination in self.destinations:
            prompt += f"- {destination['name']}: {destination['description']}\n"
        return prompt

# Example usage
destinations = [
    {"name": "Paris", "description": "City of lights, known for its art, fashion, and culture."},
    {"name": "Tokyo", "description": "Vibrant city, famous for its modernity and traditional temples."},
    {"name": "New York", "description": "The city that never sleeps, with iconic landmarks and diverse culture."},
    {"name": "Sydney", "description": "Beautiful harbour city, known for its opera house and stunning beaches."},
]

preferences = {"activity": "sightseeing", "culture": "diverse"}
api_key = 'your_azure_openai_api_key'
endpoint = 'https://your-endpoint.com/openai/deployments/your-deployment-name/completions?api-version=2022-12-01'

travel_agent = TravelAgent(destinations)
recommendations = travel_agent.get_recommendations(preferences, api_key, endpoint)
print("Recommended Destinations:")
for rec in recommendations:
    print(rec)
```

#### הסבר על הקוד - מדרג ההעדפות

1. **אתחול**: המחלקה `TravelAgent` מאותחלת עם רשימה של יעדי נסיעה אפשריים, שלכל אחד מהם מאפיינים כגון שם ותיאור.

2. **קבלת המלצות (המתודה `get_recommendations`)**: מתודה זו יוצרת הנחיה עבור שירות Azure OpenAI על סמך העדפות המשתמש, ושולחת בקשת HTTP POST ל-API של Azure OpenAI כדי לקבל יעדים שדורגו מחדש ונוקדו.

3. **יצירת הנחיה (המתודה `generate_prompt`)**: מתודה זו בונה הנחיה עבור Azure OpenAI, הכוללת את העדפות המשתמש ואת רשימת היעדים. ההנחיה מכוונת את המודל לדרג מחדש ולנקד את היעדים בהתאם להעדפות שסופקו.

4. **קריאה ל-API**: הספרייה `requests` משמשת לשליחת בקשת HTTP POST לנקודת הקצה של ה-API של Azure OpenAI. התגובה מכילה את היעדים שדורגו מחדש ונוקדו.

5. **שימוש לדוגמה**: סוכן הנסיעות אוסף את העדפות המשתמש (למשל, עניין בביקור באתרי תיירות ובתרבות מגוונת) ומשתמש בשירות Azure OpenAI כדי לקבל המלצות ליעדי נסיעה שדורגו מחדש ונוקדו.

יש להחליף את `your_azure_openai_api_key` במפתח ה-API האמיתי שלכם של Azure OpenAI, ואת `https://your-endpoint.com/...` בכתובת ה-URL האמיתית של נקודת הקצה של פריסת Azure OpenAI שלכם.

באמצעות ניצול ה-LLM לדירוג מחדש ולניקוד, סוכן הנסיעות יכול לספק ללקוחות המלצות נסיעה מותאמות אישית ורלוונטיות יותר, ולשפר את החוויה הכוללת שלהם.

### RAG: טכניקת הנחיה לעומת כלי

יצירה מועשרת באחזור (RAG) יכולה לשמש הן כטכניקת הנחיה והן ככלי בפיתוח סוכני AI. הבנת ההבדל בין השניים יכולה לעזור לכם לנצל את RAG בצורה יעילה יותר בפרויקטים שלכם.

#### RAG כטכניקת הנחיה

**מה זה?**

- כטכניקת הנחיה, RAG כרוך בניסוח שאילתות או הנחיות ספציפיות כדי לכוון את אחזור המידע הרלוונטי מתוך מאגר גדול או מסד נתונים. לאחר מכן משתמשים במידע הזה ליצירת תגובות או לביצוע פעולות.

**איך זה עובד:**

1. **ניסוח הנחיות**: יוצרים הנחיות או שאילתות מובנות היטב, המבוססות על המשימה הנדרשת או על קלט המשתמש.
2. **אחזור מידע**: משתמשים בהנחיות כדי לחפש נתונים רלוונטיים ממאגר ידע או ממערך נתונים קיימים.
3. **יצירת תגובה**: משלבים את המידע שאוחזר עם מודלים של AI גנרטיבי כדי ליצור תגובה מקיפה וקוהרנטית.

**דוגמה בסוכן נסיעות**:

- קלט המשתמש: "אני רוצה לבקר במוזיאונים בפריז."
- הנחיה: "מצא את המוזיאונים המובילים בפריז."
- מידע שאוחזר: פרטים על מוזיאון הלובר, מוזיאון ד'אורסה וכו'.
- תגובה שנוצרה: "הנה כמה מהמוזיאונים המובילים בפריז: מוזיאון הלובר, מוזיאון ד'אורסה ומרכז פומפידו."

#### RAG ככלי

**מה זה?**

- ככלי, RAG היא מערכת משולבת שמבצעת אוטומציה של תהליך האחזור והיצירה, וכך מקלה על מפתחים לממש יכולות AI מורכבות בלי לנסח ידנית הנחיות עבור כל שאילתה.

**איך זה עובד:**

1. **שילוב**: מטמיעים את RAG בארכיטקטורה של סוכן ה-AI, ומאפשרים לו לטפל באופן אוטומטי במשימות האחזור והיצירה.
2. **אוטומציה**: הכלי מנהל את התהליך כולו, מקבלת קלט המשתמש ועד ליצירת התגובה הסופית, בלי צורך בהנחיות מפורשות לכל שלב.
3. **יעילות**: משפר את ביצועי הסוכן באמצעות ייעול תהליך האחזור והיצירה, ומאפשר תגובות מהירות ומדויקות יותר.

**דוגמה בסוכן נסיעות**:

- קלט המשתמש: "אני רוצה לבקר במוזיאונים בפריז."
- כלי RAG: מאחזר אוטומטית מידע על מוזיאונים ויוצר תגובה.
- תגובה שנוצרה: "הנה כמה מהמוזיאונים המובילים בפריז: מוזיאון הלובר, מוזיאון ד'אורסה ומרכז פומפידו."

### השוואה

| היבט                   | טכניקת הנחיה                                              | כלי                                                   |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **ידני לעומת אוטומטי**| ניסוח ידני של הנחיות עבור כל שאילתה.                       | תהליך אוטומטי לאחזור וליצירה.                         |
| **שליטה**              | מעניקה שליטה רבה יותר בתהליך האחזור.                       | מייעלת ומבצעת אוטומציה של האחזור והיצירה.             |
| **גמישות**              | מאפשרת הנחיות מותאמות אישית בהתאם לצרכים ספציפיים.         | יעילה יותר למימושים בקנה מידה גדול.                   |
| **מורכבות**             | דורשת ניסוח והתאמה של הנחיות.                              | קלה יותר לשילוב בארכיטקטורה של סוכן AI.               |

### דוגמאות מעשיות

**דוגמה לטכניקת הנחיה:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**דוגמה לכלי:**

```python
class Travel_Agent:
    def __init__(self):
        self.rag_tool = RAGTool()

    def get_museums_in_paris(self):
        user_input = "I want to visit museums in Paris."
        response = self.rag_tool.retrieve_and_generate(user_input)
        return response

travel_agent = Travel_Agent()
museums = travel_agent.get_museums_in_paris()
print("Top Museums in Paris:", museums)
```

### הערכת רלוונטיות

הערכת רלוונטיות היא היבט מכריע בביצועי סוכני AI. היא מבטיחה שהמידע שהסוכן מאחזר ויוצר מתאים, מדויק ושימושי למשתמש. נבחן כיצד להעריך רלוונטיות בסוכני AI, כולל דוגמאות מעשיות וטכניקות.

#### מושגי מפתח בהערכת רלוונטיות

1. **מודעות להקשר**:
   - על הסוכן להבין את ההקשר של שאילתת המשתמש כדי לאחזר וליצור מידע רלוונטי.
   - דוגמה: אם משתמש מבקש "את המסעדות הטובות ביותר בפריז", על הסוכן להתחשב בהעדפות המשתמש, כגון סוג המטבח והתקציב.

2. **דיוק**:
   - המידע שהסוכן מספק צריך להיות נכון מבחינה עובדתית ועדכני.
   - דוגמה: המלצה על מסעדות שפתוחות כרגע וזכו לביקורות טובות, במקום אפשרויות מיושנות או סגורות.

3. **כוונת המשתמש**:
   - על הסוכן להסיק את כוונת המשתמש מאחורי השאילתה כדי לספק את המידע הרלוונטי ביותר.
   - דוגמה: אם משתמש מבקש "מלונות בתקציב נמוך", על הסוכן לתת עדיפות לאפשרויות זולות.

4. **לולאת משוב**:
   - איסוף וניתוח רציפים של משוב המשתמשים מסייעים לסוכן לשפר את תהליך הערכת הרלוונטיות שלו.
   - דוגמה: שילוב דירוגי משתמשים ומשוב על המלצות קודמות כדי לשפר תגובות עתידיות.

#### טכניקות מעשיות להערכת רלוונטיות

1. **ניקוד רלוונטיות**:
   - יש להקצות ציון רלוונטיות לכל פריט שאוחזר, על סמך מידת ההתאמה שלו לשאילתה ולהעדפות המשתמש.
   - דוגמה:

     ```python
     def relevance_score(item, query):
         score = 0
         if item['category'] in query['interests']:
             score += 1
         if item['price'] <= query['budget']:
             score += 1
         if item['location'] == query['destination']:
             score += 1
         return score
     ```

2. **סינון ודירוג**:
   - יש לסנן פריטים לא רלוונטיים ולדרג את הפריטים הנותרים על סמך ציוני הרלוונטיות שלהם.
   - דוגמה:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **עיבוד שפה טבעית (NLP)**:
   - יש להשתמש בטכניקות NLP כדי להבין את שאילתת המשתמש ולאחזר מידע רלוונטי.
   - דוגמה:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **שילוב משוב משתמשים**:
   - יש לאסוף משוב משתמשים על ההמלצות שסופקו ולהשתמש בו כדי להתאים הערכות רלוונטיות עתידיות.
   - דוגמה:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### דוגמה: הערכת רלוונטיות בסוכן נסיעות

הנה דוגמה מעשית לאופן שבו סוכן נסיעות יכול להעריך את הרלוונטיות של המלצות נסיעה:

```python
class Travel_Agent:
    def __init__(self):
        self.user_preferences = {}
        self.experience_data = []

    def gather_preferences(self, preferences):
        self.user_preferences = preferences

    def retrieve_information(self):
        flights = search_flights(self.user_preferences)
        hotels = search_hotels(self.user_preferences)
        attractions = search_attractions(self.user_preferences)
        return flights, hotels, attractions

    def generate_recommendations(self):
        flights, hotels, attractions = self.retrieve_information()
        ranked_hotels = self.filter_and_rank(hotels, self.user_preferences)
        itinerary = create_itinerary(flights, ranked_hotels, attractions)
        return itinerary

    def filter_and_rank(self, items, query):
        ranked_items = sorted(items, key=lambda item: self.relevance_score(item, query), reverse=True)
        return ranked_items[:10]  # Return top 10 relevant items

    def relevance_score(self, item, query):
        score = 0
        if item['category'] in query['interests']:
            score += 1
        if item['price'] <= query['budget']:
            score += 1
        if item['location'] == query['destination']:
            score += 1
        return score

    def adjust_based_on_feedback(self, feedback, items):
        for item in items:
            if item['name'] in feedback['liked']:
                item['relevance'] += 1
            if item['name'] in feedback['disliked']:
                item['relevance'] -= 1
        return items

# Example usage
travel_agent = Travel_Agent()
preferences = {
    "destination": "Paris",
    "dates": "2025-04-01 to 2025-04-10",
    "budget": "moderate",
    "interests": ["museums", "cuisine"]
}
travel_agent.gather_preferences(preferences)
itinerary = travel_agent.generate_recommendations()
print("Suggested Itinerary:", itinerary)
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_items = travel_agent.adjust_based_on_feedback(feedback, itinerary['hotels'])
print("Updated Itinerary with Feedback:", updated_items)
```

### חיפוש לפי כוונה

חיפוש לפי כוונה כרוך בהבנה ובפירוש של המטרה או התכלית שמאחורי שאילתת המשתמש, כדי לאחזר וליצור את המידע הרלוונטי והשימושי ביותר. גישה זו חורגת מהתאמה פשוטה של מילות מפתח ומתמקדת בהבנת הצרכים וההקשר האמיתיים של המשתמש.

#### מושגי מפתח בחיפוש לפי כוונה

1. **הבנת כוונת המשתמש**:
   - אפשר לסווג את כוונת המשתמש לשלושה סוגים עיקריים: מידעית, ניווטית ועסקית.
     - **כוונה מידעית**: המשתמש מחפש מידע בנושא מסוים (למשל, "מהם המוזיאונים הטובים ביותר בפריז?").
     - **כוונה ניווטית**: המשתמש רוצה לנווט לאתר אינטרנט או לדף מסוימים (למשל, "האתר הרשמי של מוזיאון הלובר").
     - **כוונה עסקית**: המשתמש מבקש לבצע עסקה, כגון הזמנת טיסה או ביצוע רכישה (למשל, "הזמן טיסה לפריז").

2. **מודעות להקשר**:
   - ניתוח ההקשר של שאילתת המשתמש מסייע בזיהוי מדויק של כוונתו. הדבר כולל התחשבות באינטראקציות קודמות, בהעדפות המשתמש ובפרטים הספציפיים של השאילתה הנוכחית.

3. **עיבוד שפה טבעית (NLP)**:
   - משתמשים בטכניקות NLP כדי להבין ולפרש את השאילתות בשפה טבעית שהמשתמשים מספקים. הדבר כולל משימות כגון זיהוי ישויות, ניתוח סנטימנט ופענוח שאילתות.

4. **התאמה אישית**:
   - התאמת תוצאות החיפוש על סמך היסטוריית המשתמש, העדפותיו ומשובו משפרת את הרלוונטיות של המידע שאוחזר.

#### דוגמה מעשית: חיפוש לפי כוונה בסוכן נסיעות

נשתמש בסוכן נסיעות כדוגמה כדי לראות כיצד אפשר לממש חיפוש לפי כוונה.

1. **איסוף העדפות המשתמש**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **הבנת כוונת המשתמש**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **מודעות להקשר**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **חיפוש והתאמה אישית של תוצאות**

   ```python
   def search_with_intent(query, preferences, user_history):
       intent = identify_intent(query)
       context = analyze_context(query, user_history)
       if intent == "informational":
           search_results = search_information(query, preferences)
       elif intent == "navigational":
           search_results = search_navigation(query)
       elif intent == "transactional":
           search_results = search_transaction(query, preferences)
       personalized_results = personalize_results(search_results, user_history)
       return personalized_results

   def search_information(query, preferences):
       # Example search logic for informational intent
       results = search_web(f"best {preferences['interests']} in {preferences['destination']}")
       return results

   def search_navigation(query):
       # Example search logic for navigational intent
       results = search_web(query)
       return results

   def search_transaction(query, preferences):
       # Example search logic for transactional intent
       results = search_web(f"book {query} to {preferences['destination']}")
       return results

   def personalize_results(results, user_history):
       # Example personalization logic
       personalized = [result for result in results if result not in user_history]
       return personalized[:10]  # Return top 10 personalized results
   ```

5. **דוגמה לשימוש**

   ```python
   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   user_history = ["Louvre Museum website", "Book flight to Paris"]
   query = "best museums in Paris"
   results = search_with_intent(query, preferences, user_history)
   print("Search Results:", results)
   ```

---

## 4. יצירת קוד ככלי

סוכנים ליצירת קוד משתמשים במודלים של בינה מלאכותית כדי לכתוב ולהריץ קוד, לפתור בעיות מורכבות ולהפוך משימות לאוטומטיות.

### סוכנים ליצירת קוד

סוכנים ליצירת קוד משתמשים במודלים של בינה מלאכותית גנרטיבית כדי לכתוב ולהריץ קוד. סוכנים אלה יכולים לפתור בעיות מורכבות, להפוך משימות לאוטומטיות ולספק תובנות בעלות ערך באמצעות יצירה והרצה של קוד בשפות תכנות שונות.

#### יישומים מעשיים

1. **יצירת קוד אוטומטית**: יצירת קטעי קוד עבור משימות מסוימות, כגון ניתוח נתונים, איסוף נתונים מאתרים או למידת מכונה.
2. **SQL בתור RAG**: שימוש בשאילתות SQL כדי לאחזר נתונים ממסדי נתונים ולבצע בהם פעולות.
3. **פתרון בעיות**: יצירה והרצה של קוד לפתרון בעיות מסוימות, כגון מיטוב אלגוריתמים או ניתוח נתונים.

#### דוגמה: סוכן ליצירת קוד לניתוח נתונים

דמיינו שאתם מתכננים סוכן ליצירת קוד. כך הוא עשוי לפעול:

1. **משימה**: ניתוח מערך נתונים כדי לזהות מגמות ודפוסים.
2. **שלבים**:
   - טעינת מערך הנתונים לכלי לניתוח נתונים.
   - יצירת שאילתות SQL לסינון הנתונים ולצבירתם.
   - הרצת השאילתות ואחזור התוצאות.
   - שימוש בתוצאות ליצירת המחשות חזותיות ותובנות.
3. **משאבים נדרשים**: גישה למערך הנתונים, לכלים לניתוח נתונים וליכולות SQL.
4. **ניסיון**: שימוש בתוצאות ניתוח קודמות כדי לשפר את הדיוק והרלוונטיות של ניתוחים עתידיים.

### דוגמה: סוכן ליצירת קוד עבור סוכן נסיעות

בדוגמה זו נתכנן סוכן ליצירת קוד, סוכן נסיעות, שיסייע למשתמשים לתכנן את נסיעתם באמצעות יצירה והרצה של קוד. הסוכן יכול לטפל במשימות כגון אחזור אפשרויות נסיעה, סינון תוצאות והרכבת מסלול נסיעה באמצעות בינה מלאכותית גנרטיבית.

#### סקירה כללית של הסוכן ליצירת קוד

1. **איסוף העדפות המשתמש**: איסוף קלט מהמשתמש, כגון יעד, תאריכי נסיעה, תקציב ותחומי עניין.
2. **יצירת קוד לאחזור נתונים**: יצירת קטעי קוד לאחזור נתונים על טיסות, מלונות ואטרקציות.
3. **הרצת הקוד שנוצר**: הרצת הקוד שנוצר כדי לאחזר מידע בזמן אמת.
4. **יצירת מסלול נסיעה**: איסוף הנתונים שאוחזרו לכדי תוכנית נסיעה מותאמת אישית.
5. **התאמה על סמך משוב**: קבלת משוב מהמשתמש ויצירה מחדש של קוד במידת הצורך, כדי לשפר את התוצאות.

#### מימוש שלב אחר שלב

1. **איסוף העדפות המשתמש**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **יצירת קוד לאחזור נתונים**

   ```python
   def generate_code_to_fetch_data(preferences):
       # Example: Generate code to search for flights based on user preferences
       code = f"""
       def search_flights():
           import requests
           response = requests.get('https://api.example.com/flights', params={preferences})
           return response.json()
       """
       return code

   def generate_code_to_fetch_hotels(preferences):
       # Example: Generate code to search for hotels
       code = f"""
       def search_hotels():
           import requests
           response = requests.get('https://api.example.com/hotels', params={preferences})
           return response.json()
       """
       return code
   ```

3. **הרצת הקוד שנוצר**

   ```python
   def execute_code(code):
       # Execute the generated code using exec
       exec(code)
       result = locals()
       return result

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   
   flight_code = generate_code_to_fetch_data(preferences)
   hotel_code = generate_code_to_fetch_hotels(preferences)
   
   flights = execute_code(flight_code)
   hotels = execute_code(hotel_code)

   print("Flight Options:", flights)
   print("Hotel Options:", hotels)
   ```

4. **יצירת מסלול נסיעה**

   ```python
   def generate_itinerary(flights, hotels, attractions):
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   attractions = search_attractions(preferences)
   itinerary = generate_itinerary(flights, hotels, attractions)
   print("Suggested Itinerary:", itinerary)
   ```

5. **התאמה על סמך משוב**

   ```python
   def adjust_based_on_feedback(feedback, preferences):
       # Adjust preferences based on user feedback
       if "liked" in feedback:
           preferences["favorites"] = feedback["liked"]
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       return preferences

   feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
   updated_preferences = adjust_based_on_feedback(feedback, preferences)
   
   # Regenerate and execute code with updated preferences
   updated_flight_code = generate_code_to_fetch_data(updated_preferences)
   updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)
   
   updated_flights = execute_code(updated_flight_code)
   updated_hotels = execute_code(updated_hotel_code)
   
   updated_itinerary = generate_itinerary(updated_flights, updated_hotels, attractions)
   print("Updated Itinerary:", updated_itinerary)
   ```

### מינוף מודעות לסביבה והסקת מסקנות

התחשבות בסכמת הטבלה אכן יכולה לשפר את תהליך יצירת השאילתות באמצעות מינוף מודעות לסביבה והסקת מסקנות.

הנה דוגמה לאופן שבו אפשר לעשות זאת:

1. **הבנת הסכמה**: המערכת תבין את סכמת הטבלה ותשתמש במידע הזה כדי לבסס את יצירת השאילתות.
2. **התאמה על סמך משוב**: המערכת תתאים את העדפות המשתמש על סמך המשוב ותסיק אילו שדות בסכמה יש לעדכן.
3. **יצירה והרצה של שאילתות**: המערכת תיצור ותריץ שאילתות כדי לאחזר נתונים מעודכנים על טיסות ומלונות, בהתאם להעדפות החדשות.

הנה דוגמת קוד Python מעודכנת שמשלבת את המושגים האלה:

```python
def adjust_based_on_feedback(feedback, preferences, schema):
    # Adjust preferences based on user feedback
    if "liked" in feedback:
        preferences["favorites"] = feedback["liked"]
    if "disliked" in feedback:
        preferences["avoid"] = feedback["disliked"]
    # Reasoning based on schema to adjust other related preferences
    for field in schema:
        if field in preferences:
            preferences[field] = adjust_based_on_environment(feedback, field, schema)
    return preferences

def adjust_based_on_environment(feedback, field, schema):
    # Custom logic to adjust preferences based on schema and feedback
    if field in feedback["liked"]:
        return schema[field]["positive_adjustment"]
    elif field in feedback["disliked"]:
        return schema[field]["negative_adjustment"]
    return schema[field]["default"]

def generate_code_to_fetch_data(preferences):
    # Generate code to fetch flight data based on updated preferences
    return f"fetch_flights(preferences={preferences})"

def generate_code_to_fetch_hotels(preferences):
    # Generate code to fetch hotel data based on updated preferences
    return f"fetch_hotels(preferences={preferences})"

def execute_code(code):
    # Simulate execution of code and return mock data
    return {"data": f"Executed: {code}"}

def generate_itinerary(flights, hotels, attractions):
    # Generate itinerary based on flights, hotels, and attractions
    return {"flights": flights, "hotels": hotels, "attractions": attractions}

# Example schema
schema = {
    "favorites": {"positive_adjustment": "increase", "negative_adjustment": "decrease", "default": "neutral"},
    "avoid": {"positive_adjustment": "decrease", "negative_adjustment": "increase", "default": "neutral"}
}

# Example usage
preferences = {"favorites": "sightseeing", "avoid": "crowded places"}
feedback = {"liked": ["Louvre Museum"], "disliked": ["Eiffel Tower (too crowded)"]}
updated_preferences = adjust_based_on_feedback(feedback, preferences, schema)

# Regenerate and execute code with updated preferences
updated_flight_code = generate_code_to_fetch_data(updated_preferences)
updated_hotel_code = generate_code_to_fetch_hotels(updated_preferences)

updated_flights = execute_code(updated_flight_code)
updated_hotels = execute_code(updated_hotel_code)

updated_itinerary = generate_itinerary(updated_flights, updated_hotels, feedback["liked"])
print("Updated Itinerary:", updated_itinerary)
```

#### הסבר - הזמנה על סמך משוב

1. **מודעות לסכמה**: המילון `schema` מגדיר כיצד יש להתאים העדפות על סמך משוב. הוא כולל שדות כגון `favorites` ו-`avoid`, יחד עם ההתאמות המתאימות.
2. **התאמת העדפות (השיטה `adjust_based_on_feedback`)**: שיטה זו מתאימה העדפות על סמך משוב המשתמש והסכמה.
3. **התאמות מבוססות סביבה (השיטה `adjust_based_on_environment`)**: שיטה זו מתאימה את ההתאמות בהתאם לסכמה ולמשוב.
4. **יצירה והרצה של שאילתות**: המערכת יוצרת קוד לאחזור נתונים מעודכנים על טיסות ומלונות בהתאם להעדפות שהותאמו, ומדמה את הרצת השאילתות האלה.
5. **יצירת מסלול נסיעה**: המערכת יוצרת מסלול נסיעה מעודכן על סמך הנתונים החדשים של הטיסות, המלונות והאטרקציות.

באמצעות הפיכת המערכת למודעת לסביבה וביסוס ההסקה על הסכמה, היא יכולה ליצור שאילתות מדויקות ורלוונטיות יותר, וכך לספק המלצות נסיעה טובות יותר וחוויית משתמש מותאמת אישית יותר.

### שימוש ב-SQL כטכניקת יצירה מועשרת באחזור (RAG)

SQL (שפת שאילתות מובנית) הוא כלי רב עוצמה לאינטראקציה עם מסדי נתונים. כשמשתמשים בו כחלק מגישת יצירה מועשרת באחזור (RAG), SQL יכול לאחזר נתונים רלוונטיים ממסדי נתונים כדי לספק מידע וליצור תגובות או פעולות בסוכני בינה מלאכותית. נבחן כיצד אפשר להשתמש ב-SQL כטכניקת RAG בהקשר של סוכן נסיעות.

#### מושגי מפתח

1. **אינטראקציה עם מסד הנתונים**:
   - משתמשים ב-SQL כדי לשלוח שאילתות למסדי נתונים, לאחזר מידע רלוונטי ולבצע פעולות בנתונים.
   - דוגמה: אחזור פרטי טיסות, מידע על מלונות ואטרקציות ממסד נתוני נסיעות.

2. **שילוב עם RAG**:
   - שאילתות SQL נוצרות על סמך קלט והעדפות המשתמש.
   - לאחר מכן משתמשים בנתונים שאוחזרו כדי ליצור המלצות או פעולות מותאמות אישית.

3. **יצירה דינמית של שאילתות**:
   - סוכן הבינה המלאכותית יוצר שאילתות SQL דינמיות על סמך ההקשר וצרכי המשתמש.
   - דוגמה: התאמה אישית של שאילתות SQL לסינון תוצאות לפי תקציב, תאריכים ותחומי עניין.

#### יישומים

- **יצירת קוד אוטומטית**: יצירת קטעי קוד עבור משימות מסוימות.
- **SQL בתור RAG**: שימוש בשאילתות SQL לביצוע פעולות בנתונים.
- **פתרון בעיות**: יצירה והרצה של קוד לפתרון בעיות.

**דוגמה**:
סוכן לניתוח נתונים:

1. **משימה**: ניתוח מערך נתונים כדי למצוא מגמות.
2. **שלבים**:
   - טעינת מערך הנתונים.
   - יצירת שאילתות SQL לסינון הנתונים.
   - הרצת השאילתות ואחזור התוצאות.
   - יצירת המחשות חזותיות ותובנות.
3. **משאבים**: גישה למערך הנתונים, יכולות SQL.
4. **ניסיון**: שימוש בתוצאות קודמות כדי לשפר ניתוחים עתידיים.

#### דוגמה מעשית: שימוש ב-SQL בסוכן נסיעות

1. **איסוף העדפות המשתמש**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **יצירת שאילתות SQL**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **הרצת שאילתות SQL**

   ```python
   import sqlite3

   def execute_sql_query(query, database="travel.db"):
       connection = sqlite3.connect(database)
       cursor = connection.cursor()
       cursor.execute(query)
       results = cursor.fetchall()
       connection.close()
       return results
   ```

4. **יצירת המלצות**

   ```python
   def generate_recommendations(preferences):
       flight_query = generate_sql_query("flights", preferences)
       hotel_query = generate_sql_query("hotels", preferences)
       attraction_query = generate_sql_query("attractions", preferences)
       
       flights = execute_sql_query(flight_query)
       hotels = execute_sql_query(hotel_query)
       attractions = execute_sql_query(attraction_query)
       
       itinerary = {
           "flights": flights,
           "hotels": hotels,
           "attractions": attractions
       }
       return itinerary

   travel_agent = Travel_Agent()
   preferences = {
       "destination": "Paris",
       "dates": "2025-04-01 to 2025-04-10",
       "budget": "moderate",
       "interests": ["museums", "cuisine"]
   }
   travel_agent.gather_preferences(preferences)
   itinerary = generate_recommendations(preferences)
   print("Suggested Itinerary:", itinerary)
   ```

#### דוגמאות לשאילתות SQL

1. **שאילתת טיסות**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **שאילתת מלונות**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **שאילתת אטרקציות**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

באמצעות מינוף SQL כחלק מטכניקת היצירה המועשרת באחזור (RAG), סוכני בינה מלאכותית כמו סוכן נסיעות יכולים לאחזר נתונים רלוונטיים ולהשתמש בהם באופן דינמי כדי לספק המלצות מדויקות ומותאמות אישית.

### דוגמה למטא-קוגניציה

כדי להדגים מימוש של מטא-קוגניציה, ניצור סוכן פשוט ש*מהרהר בתהליך קבלת ההחלטות שלו* בזמן שהוא פותר בעיה. בדוגמה זו נבנה מערכת שבה סוכן מנסה למטב את בחירת המלון, אך לאחר מכן מעריך את ההיגיון שלו עצמו ומתאים את האסטרטגיה שלו כשהוא טועה או בוחר בחירות שאינן מיטביות.

נדמה זאת באמצעות דוגמה בסיסית שבה הסוכן בוחר מלונות על סמך שילוב של מחיר ואיכות, אך הוא גם "יהרהר" בהחלטותיו ויתאים את בחירותיו בהתאם.

#### כיצד הדבר מדגים מטא-קוגניציה:

1. **החלטה ראשונית**: הסוכן יבחר במלון הזול ביותר, בלי להבין את ההשפעה על האיכות.
2. **הרהור והערכה**: לאחר הבחירה הראשונית, הסוכן יבדוק בעזרת משוב המשתמש אם המלון הוא בחירה "גרועה". אם יגלה שאיכות המלון הייתה נמוכה מדי, הוא יהרהר בהיגיון שהנחה אותו.
3. **התאמת האסטרטגיה**: הסוכן מתאים את האסטרטגיה שלו על סמך ההרהור, עובר מ"הזול ביותר" ל-"highest_quality", וכך משפר את תהליך קבלת ההחלטות שלו באיטרציות עתידיות.

הנה דוגמה:

```python
class HotelRecommendationAgent:
    def __init__(self):
        self.previous_choices = []  # Stores the hotels chosen previously
        self.corrected_choices = []  # Stores the corrected choices
        self.recommendation_strategies = ['cheapest', 'highest_quality']  # Available strategies

    def recommend_hotel(self, hotels, strategy):
        """
        Recommend a hotel based on the chosen strategy.
        The strategy can either be 'cheapest' or 'highest_quality'.
        """
        if strategy == 'cheapest':
            recommended = min(hotels, key=lambda x: x['price'])
        elif strategy == 'highest_quality':
            recommended = max(hotels, key=lambda x: x['quality'])
        else:
            recommended = None
        self.previous_choices.append((strategy, recommended))
        return recommended

    def reflect_on_choice(self):
        """
        Reflect on the last choice made and decide if the agent should adjust its strategy.
        The agent considers if the previous choice led to a poor outcome.
        """
        if not self.previous_choices:
            return "No choices made yet."

        last_choice_strategy, last_choice = self.previous_choices[-1]
        # Let's assume we have some user feedback that tells us whether the last choice was good or not
        user_feedback = self.get_user_feedback(last_choice)

        if user_feedback == "bad":
            # Adjust strategy if the previous choice was unsatisfactory
            new_strategy = 'highest_quality' if last_choice_strategy == 'cheapest' else 'cheapest'
            self.corrected_choices.append((new_strategy, last_choice))
            return f"Reflecting on choice. Adjusting strategy to {new_strategy}."
        else:
            return "The choice was good. No need to adjust."

    def get_user_feedback(self, hotel):
        """
        Simulate user feedback based on hotel attributes.
        For simplicity, assume if the hotel is too cheap, the feedback is "bad".
        If the hotel has quality less than 7, feedback is "bad".
        """
        if hotel['price'] < 100 or hotel['quality'] < 7:
            return "bad"
        return "good"

# Simulate a list of hotels (price and quality)
hotels = [
    {'name': 'Budget Inn', 'price': 80, 'quality': 6},
    {'name': 'Comfort Suites', 'price': 120, 'quality': 8},
    {'name': 'Luxury Stay', 'price': 200, 'quality': 9}
]

# Create an agent
agent = HotelRecommendationAgent()

# Step 1: The agent recommends a hotel using the "cheapest" strategy
recommended_hotel = agent.recommend_hotel(hotels, 'cheapest')
print(f"Recommended hotel (cheapest): {recommended_hotel['name']}")

# Step 2: The agent reflects on the choice and adjusts strategy if necessary
reflection_result = agent.reflect_on_choice()
print(reflection_result)

# Step 3: The agent recommends again, this time using the adjusted strategy
adjusted_recommendation = agent.recommend_hotel(hotels, 'highest_quality')
print(f"Adjusted hotel recommendation (highest_quality): {adjusted_recommendation['name']}")
```

#### יכולות המטא-קוגניציה של סוכנים

המפתח כאן הוא יכולתו של הסוכן:
- להעריך את הבחירות הקודמות שלו ואת תהליך קבלת ההחלטות שלו.
- להתאים את האסטרטגיה שלו על סמך ההרהור הזה, כלומר להפעיל מטא-קוגניציה בפועל.

זוהי צורה פשוטה של מטא-קוגניציה, שבה המערכת מסוגלת להתאים את תהליך ההסקה שלה על סמך משוב פנימי.

### סיכום

מטא-קוגניציה היא כלי רב עוצמה שיכול לשפר במידה ניכרת את היכולות של סוכני בינה מלאכותית. שילוב תהליכים מטא-קוגניטיביים מאפשר לתכנן סוכנים אינטליגנטיים, מסתגלים ויעילים יותר. היעזרו במשאבים הנוספים כדי להמשיך ולחקור את העולם המרתק של המטא-קוגניציה בסוכני בינה מלאכותית.

### יש לכם שאלות נוספות על תבנית העיצוב של מטא-קוגניציה?

הצטרפו ל-[Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני בינה מלאכותית.

## השיעור הקודם

[תבנית עיצוב של סוכנים מרובים](../08-multi-agent/README.md)

## השיעור הבא

[סוכני בינה מלאכותית בסביבת ייצור](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->