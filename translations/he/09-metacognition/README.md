[![תכנון רב־סוכני](../../../translated_images/he/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_
# מטא־קוגניציה בסוכני AI

## מבוא

מחברת ה־ [Python](./code_samples/09-python-agent-framework.ipynb) פועלת בפרויקט Foundry באמצעות התחברות ה־CLI שלכם. עקבו אחר הוראות ה־ [הגדרת הקורס](../00-course-setup/README.md#verify-your-setup); מפתח ה־API שמוצג בדוגמה נפרדת בהמשך אינו נדרש למחברת.

ברוכים הבאים לשיעור על מטא־קוגניציה בסוכני AI! הפרק הזה מיועד למתחילים שמתעניינים באופן שבו סוכני AI יכולים לחשוב על תהליכי החשיבה שלהם. בסוף השיעור תבינו מושגי מפתח ותכירו דוגמאות מעשיות ליישום מטא־קוגניציה בתכנון סוכני AI.

## יעדי הלמידה

לאחר השלמת השיעור תוכלו:

1. להבין את ההשלכות של לולאות הנמקה בהגדרות של סוכנים.
2. להשתמש בטכניקות תכנון והערכה כדי לסייע לסוכנים לתקן את עצמם.
3. ליצור סוכנים משלכם המסוגלים לבצע פעולות בקוד כדי להשלים משימות.

## מבוא למטא־קוגניציה

מטא־קוגניציה מתייחסת לתהליכים קוגניטיביים מסדר גבוה, הכוללים חשיבה על החשיבה של האדם עצמו. עבור סוכני AI, פירוש הדבר הוא היכולת להעריך את פעולותיהם ולהתאים אותן על סמך מודעות עצמית וניסיון קודם. מטא־קוגניציה, או "חשיבה על חשיבה", היא מושג חשוב בפיתוח מערכות AI סוכניות. היא כרוכה במודעות של מערכות AI לתהליכים הפנימיים שלהן וביכולת שלהן לנטר, לווסת ולהתאים את התנהגותן בהתאם. בדומה למה שאנחנו עושים כשאנחנו קוראים את המצב או בוחנים בעיה. מודעות עצמית זו יכולה לסייע למערכות AI לקבל החלטות טובות יותר, לזהות שגיאות ולשפר את ביצועיהן לאורך זמן — ושוב לקשר אותנו למבחן טיורינג ולוויכוח אם AI עומד להשתלט.

בהקשר של מערכות AI סוכניות, מטא־קוגניציה יכולה לסייע בהתמודדות עם כמה אתגרים, כגון:
- שקיפות: להבטיח שמערכות AI יוכלו להסביר את ההנמקות וההחלטות שלהן.
- הנמקה: לשפר את יכולתן של מערכות AI לסנתז מידע ולקבל החלטות מושכלות.
- הסתגלות: לאפשר למערכות AI להתאים את עצמן לסביבות חדשות ולתנאים משתנים.
- תפיסה: לשפר את הדיוק שבו מערכות AI מזהות ומפרשות נתונים מסביבתן.

### מהי מטא־קוגניציה?

מטא־קוגניציה, או "חשיבה על חשיבה", היא תהליך קוגניטיבי מסדר גבוה הכולל מודעות עצמית וויסות עצמי של התהליכים הקוגניטיביים של האדם. בתחום ה־AI, מטא־קוגניציה מאפשרת לסוכנים להעריך ולהתאים את האסטרטגיות והפעולות שלהם, וכך לשפר את יכולות פתרון הבעיות וקבלת ההחלטות. הבנת המטא־קוגניציה מאפשרת לכם לתכנן סוכני AI שהם לא רק אינטליגנטיים יותר, אלא גם מסתגלים ויעילים יותר. במטא־קוגניציה אמיתית, הייתם רואים את ה־AI מנמק במפורש על ההנמקה שלו עצמו.

דוגמה: “תעדפתי טיסות זולות יותר כי… אולי אני מפספס טיסות ישירות, אז כדאי שאבדוק שוב.”.
לעקוב אחר האופן שבו או הסיבה שבגללה נבחר מסלול מסוים.
- לציין שהתרחשו טעויות משום שהייתה הסתמכות יתר על העדפות המשתמש מהפעם הקודמת, ולכן לשנות את אסטרטגיית קבלת ההחלטות ולא רק את ההמלצה הסופית.
- לאבחן דפוסים כגון: “בכל פעם שאני רואה שהמשתמש מציין ‘צפוף מדי’, לא כדאי לי רק להסיר אטרקציות מסוימות, אלא גם להבין ששיטת בחירת ‘האטרקציות המובילות’ שלי פגומה אם אני תמיד מדרג לפי פופולריות.”

### חשיבות המטא־קוגניציה בסוכני AI

למטא־קוגניציה תפקיד מכריע בתכנון סוכני AI מכמה סיבות:

![חשיבות המטא־קוגניציה](../../../translated_images/he/importance-of-metacognition.b381afe9aae352f7.webp)

- רפלקציה עצמית: סוכנים יכולים להעריך את ביצועיהם ולזהות תחומים לשיפור.
- יכולת הסתגלות: סוכנים יכולים לשנות את האסטרטגיות שלהם בהתאם לניסיון קודם ולסביבות משתנות.
- תיקון שגיאות: סוכנים יכולים לזהות ולתקן שגיאות באופן אוטונומי, וכך להגיע לתוצאות מדויקות יותר.
- ניהול משאבים: סוכנים יכולים לייעל את השימוש במשאבים, כגון זמן וכוח חישוב, באמצעות תכנון והערכה של פעולותיהם.

## מרכיבי סוכן AI

לפני שנעמיק בתהליכים מטא־קוגניטיביים, חשוב להבין את המרכיבים הבסיסיים של סוכן AI. סוכן AI מורכב בדרך כלל מאלה:

- פרסונה: האישיות והמאפיינים של הסוכן, המגדירים את אופן האינטראקציה שלו עם משתמשים.
- כלים: היכולות והפונקציות שהסוכן יכול לבצע.
- מיומנויות: הידע והמומחיות שברשות הסוכן.

המרכיבים האלה פועלים יחד כדי ליצור "יחידת מומחיות" המסוגלת לבצע משימות ספציפיות.

**דוגמה**:
נבחן שירותי סוכן נסיעות שלא רק מתכנן את החופשה שלכם, אלא גם מתאים את מסלולו על סמך נתונים בזמן אמת וניסיון מצטבר ממסעות קודמים של לקוחות.

### דוגמה: מטא־קוגניציה בשירות סוכן נסיעות

דמיינו שאתם מתכננים שירות סוכן נסיעות המבוסס על AI. הסוכן הזה, "סוכן נסיעות", מסייע למשתמשים לתכנן את חופשותיהם. כדי לשלב מטא־קוגניציה, סוכן הנסיעות צריך להעריך את פעולותיו ולהתאים אותן על סמך מודעות עצמית וניסיון קודם. כך יכולה המטא־קוגניציה לבוא לידי ביטוי:

#### המשימה הנוכחית

המשימה הנוכחית היא לעזור למשתמש לתכנן נסיעה לפריז.

#### שלבים להשלמת המשימה

1. **איסוף העדפות המשתמש**: לשאול את המשתמש על תאריכי הנסיעה, התקציב והתחומי העניין שלו (למשל, מוזיאונים, אוכל וקניות), וכן על דרישות מיוחדות כלשהן.
2. **אחזור מידע**: לחפש אפשרויות טיסה, מקומות לינה, אטרקציות ומסעדות התואמות להעדפות המשתמש.
3. **יצירת המלצות**: לספק מסלול מותאם אישית הכולל פרטי טיסות, הזמנות מלון ופעילויות מומלצות.
4. **התאמה על סמך משוב**: לבקש מהמשתמש משוב על ההמלצות ולבצע את ההתאמות הנדרשות.

#### משאבים נדרשים

- גישה למאגרי מידע של הזמנת טיסות ומלונות.
- מידע על אטרקציות ומסעדות בפריז.
- נתוני משוב של משתמשים מאינטראקציות קודמות.

#### ניסיון ורפלקציה עצמית

סוכן הנסיעות משתמש במטא־קוגניציה כדי להעריך את ביצועיו וללמוד מניסיון העבר. לדוגמה:

1. **ניתוח משוב משתמשים**: סוכן הנסיעות בוחן את משוב המשתמשים כדי לקבוע אילו המלצות התקבלו היטב ואילו לא. הוא מתאים את הצעותיו העתידיות בהתאם.
2. **יכולת הסתגלות**: אם משתמש ציין בעבר שאינו אוהב מקומות צפופים, סוכן הנסיעות יימנע בעתיד מהמלצה על אתרי תיירות פופולריים בשעות העומס.
3. **תיקון שגיאות**: אם סוכן הנסיעות טעה בהזמנה קודמת, למשל כשהציע מלון שכבר היה מלא, הוא לומד לבדוק את הזמינות בקפדנות רבה יותר לפני שהוא נותן המלצות.

#### דוגמה מעשית למפתחים

כך עשוי להיראות קוד של סוכן נסיעות הכולל מטא־קוגניציה, בדוגמה פשוטה:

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

#### למה מטא־קוגניציה חשובה

- **רפלקציה עצמית**: סוכנים יכולים לנתח את ביצועיהם ולזהות תחומים לשיפור.
- **יכולת הסתגלות**: סוכנים יכולים לשנות אסטרטגיות בהתאם למשוב ולתנאים משתנים.
- **תיקון שגיאות**: סוכנים יכולים לזהות ולתקן טעויות באופן אוטונומי.
- **ניהול משאבים**: סוכנים יכולים לייעל את השימוש במשאבים, כגון זמן וכוח חישוב.

שילוב מטא־קוגניציה מאפשר לסוכן הנסיעות לספק המלצות נסיעה מותאמות אישית ומדויקות יותר, וכך לשפר את חוויית המשתמש הכוללת.

---

## 2. תכנון בסוכנים

תכנון הוא מרכיב קריטי בהתנהגות של סוכני AI. הוא כולל התוויית השלבים הדרושים להשגת מטרה, תוך התחשבות במצב הנוכחי, במשאבים ובמכשולים אפשריים.

### מרכיבי התכנון

- **המשימה הנוכחית**: להגדיר את המשימה בבירור.
- **שלבים להשלמת המשימה**: לפרק את המשימה לשלבים הניתנים לניהול.
- **משאבים נדרשים**: לזהות את המשאבים הנחוצים.
- **ניסיון**: להיעזר בניסיון קודם לצורך התכנון.

**דוגמה**:
אלה השלבים שסוכן הנסיעות צריך לבצע כדי לעזור למשתמש לתכנן את נסיעתו ביעילות:

### שלבים עבור סוכן הנסיעות

1. **איסוף העדפות המשתמש**
   - לבקש מהמשתמש פרטים על תאריכי הנסיעה, התקציב, תחומי העניין שלו וכל דרישה מיוחדת.
   - דוגמאות: "מתי אתם מתכננים לנסוע?" "מה טווח התקציב שלכם?" "אילו פעילויות אתם נהנים לעשות בחופשה?"

2. **אחזור מידע**
   - לחפש אפשרויות נסיעה רלוונטיות בהתאם להעדפות המשתמש.
   - **טיסות**: לחפש טיסות זמינות במסגרת התקציב של המשתמש ובתאריכי הנסיעה המועדפים עליו.
   - **מקומות לינה**: למצוא מלונות או נכסים להשכרה התואמים להעדפות המשתמש מבחינת מיקום, מחיר ומתקנים.
   - **אטרקציות ומסעדות**: לזהות אטרקציות פופולריות, פעילויות ואפשרויות אוכל התואמות לתחומי העניין של המשתמש.

3. **יצירת המלצות**
   - לרכז את המידע שאוחזר למסלול מותאם אישית.
   - לספק פרטים כגון אפשרויות טיסה, הזמנות מלון ופעילויות מומלצות, תוך התאמת ההמלצות להעדפות המשתמש.

4. **הצגת המסלול למשתמש**
   - לשתף את המשתמש במסלול המוצע כדי שיוכל לעיין בו.
   - דוגמה: "הנה מסלול מומלץ לנסיעה שלכם לפריז. הוא כולל פרטי טיסות, הזמנות מלון ורשימת פעילויות ומסעדות מומלצות. ספרו לי מה דעתכם!"

5. **איסוף משוב**
   - לבקש מהמשתמש משוב על המסלול המוצע.
   - דוגמאות: "אפשרויות הטיסה מוצאות חן בעיניכם?" "האם המלון מתאים לצרכים שלכם?" "האם יש פעילויות שתרצו להוסיף או להסיר?"

6. **התאמה על סמך משוב**
   - לשנות את המסלול בהתאם למשוב המשתמש.
   - לבצע את השינויים הנדרשים בהמלצות על טיסות, מקומות לינה ופעילויות כדי להתאימן טוב יותר להעדפות המשתמש.

7. **אישור סופי**
   - להציג למשתמש את המסלול המעודכן לקבלת אישור סופי.
   - דוגמה: "ביצעתי את ההתאמות לפי המשוב שלכם. הנה המסלול המעודכן. הכול נראה לכם טוב?"

8. **הזמנה ואישור של הזמנות**
   - לאחר שהמשתמש מאשר את המסלול, להתקדם עם הזמנת טיסות, מקומות לינה וכל פעילות שתוכננה מראש.
   - לשלוח למשתמש את פרטי האישור.

9. **מתן תמיכה שוטפת**
   - להישאר זמינים כדי לסייע למשתמש בשינויים או בבקשות נוספות לפני הנסיעה ובמהלכה.
   - דוגמה: "אם תזדקקו לעזרה נוספת במהלך הנסיעה, אתם מוזמנים לפנות אליי בכל עת!"

### אינטראקציה לדוגמה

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

ראשית, נתחיל בהבנת ההבדל בין כלי RAG לבין טעינת הקשר מראש

![RAG לעומת טעינת הקשר](../../../translated_images/he/rag-vs-context.9eae588520c00921.webp)

### יצירה מועשרת באחזור (RAG)

RAG משלבת מערכת אחזור עם מודל גנרטיבי. כשנשלחת שאילתה, מערכת האחזור שולפת מסמכים או נתונים רלוונטיים ממקור חיצוני, והמידע שנשלף משמש להרחבת הקלט של המודל הגנרטיבי. כך המודל יכול ליצור תשובות מדויקות יותר ורלוונטיות יותר להקשר.

במערכת RAG, הסוכן מאחזר מידע רלוונטי ממאגר ידע ומשתמש בו כדי ליצור תשובות או פעולות מתאימות.

### גישת RAG מתקנת

גישת RAG מתקנת מתמקדת בשימוש בטכניקות RAG לתיקון שגיאות ולשיפור הדיוק של סוכני AI. הדבר כולל:

1. **טכניקת הנחיה**: שימוש בהנחיות ספציפיות כדי לכוון את הסוכן לאחזור מידע רלוונטי.
2. **כלי**: יישום אלגוריתמים ומנגנונים המאפשרים לסוכן להעריך את הרלוונטיות של המידע שאוחזר וליצור תשובות מדויקות.
3. **הערכה**: הערכה מתמשכת של ביצועי הסוכן וביצוע התאמות לשיפור הדיוק והיעילות שלו.

#### דוגמה: RAG מתקנת בסוכן חיפוש

נבחן סוכן חיפוש המאחזר מידע מהאינטרנט כדי לענות על שאילתות משתמשים. גישת RAG מתקנת עשויה לכלול:

1. **טכניקת הנחיה**: ניסוח שאילתות חיפוש על סמך קלט המשתמש.
2. **כלי**: שימוש באלגוריתמים של עיבוד שפה טבעית ולמידת מכונה כדי לדרג ולסנן תוצאות חיפוש.
3. **הערכה**: ניתוח משוב המשתמשים כדי לזהות אי־דיוקים במידע שאוחזר ולתקן אותם.

### RAG מתקנת בסוכן הנסיעות

RAG מתקנת (יצירה מועשרת באחזור) משפרת את יכולת ה־AI לאחזר מידע וליצור אותו, תוך תיקון אי־דיוקים. נראה כיצד סוכן הנסיעות יכול להשתמש בגישת RAG מתקנת כדי לספק המלצות נסיעה מדויקות ורלוונטיות יותר.

הדבר כולל:

- **טכניקת הנחיה:** שימוש בהנחיות ספציפיות כדי לכוון את הסוכן לאחזור מידע רלוונטי.
- **כלי:** יישום אלגוריתמים ומנגנונים המאפשרים לסוכן להעריך את הרלוונטיות של המידע שאוחזר וליצור תשובות מדויקות.
- **הערכה:** הערכה מתמשכת של ביצועי הסוכן וביצוע התאמות לשיפור הדיוק והיעילות שלו.

#### שלבים ליישום RAG מתקנת בסוכן הנסיעות

1. **אינטראקציה ראשונית עם המשתמש**
   - סוכן הנסיעות אוסף מהמשתמש העדפות ראשוניות, כגון יעד, תאריכי נסיעה, תקציב ותחומי עניין.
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
   - סוכן הנסיעות משתמש במידע שאוחזר כדי ליצור מסלול מותאם אישית.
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

   - **כלי**: סוכן הנסיעות משתמש באלגוריתמים כדי לדרג ולסנן תוצאות חיפוש חדשות, תוך מתן דגש לרלוונטיות שלהן בהתאם למשוב המשתמש.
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

הנה דוגמה פשוטה לקוד Python המשלבת את גישת RAG מתקנת בסוכן הנסיעות:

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

טעינת הקשר מראש כוללת טעינה של הקשר רלוונטי או מידע רקע למודל לפני עיבוד שאילתה. כך המידע זמין למודל כבר מתחילת התהליך, והוא יכול להפיק תשובות מושכלות יותר בלי לאחזר נתונים נוספים במהלכו.

הנה דוגמה פשוטה לאופן שבו טעינת הקשר מראש עשויה להיראות ביישום Python של סוכן נסיעות:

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

1. **אתחול (`__init__` מתודה)**: המחלקה `TravelAgent` טוענת מראש מילון המכיל מידע על יעדים פופולריים כמו פריז, טוקיו, ניו יורק וסידני. המילון כולל פרטים כמו המדינה, המטבע, השפה והאטרקציות המרכזיות של כל יעד.

2. **אחזור מידע (`get_destination_info` מתודה)**: כאשר משתמש שואל על יעד מסוים, ה `get_destination_info` מתודה מאחזרת את המידע הרלוונטי ממילון ההקשר שנטען מראש.

טעינה מראש של ההקשר מאפשרת ליישום סוכן הנסיעות להשיב במהירות לשאילתות משתמשים, בלי לאחזר את המידע ממקור חיצוני בזמן אמת. כך היישום נעשה יעיל ותגובתי יותר.

### אתחול התוכנית באמצעות הגדרת יעד לפני ביצוע איטרציות

אתחול תוכנית עם יעד פירושו להתחיל מתוך מטרה ברורה או תוצאה רצויה מוגדרת. הגדרת היעד מראש מאפשרת למודל להשתמש בו כעיקרון מנחה לאורך התהליך האיטרטיבי. כך מובטח שכל איטרציה מקדמת את השגת התוצאה הרצויה, והתהליך נעשה יעיל וממוקד יותר.

הנה דוגמה לאופן שבו אפשר לאתחל תוכנית נסיעה עם יעד לפני ביצוע איטרציות עבור סוכן נסיעות ב-Python:

### תרחיש

סוכן נסיעות מעוניין לתכנן חופשה מותאמת אישית עבור לקוח. המטרה היא ליצור מסלול נסיעה שימקסם את שביעות רצונו של הלקוח בהתאם להעדפותיו ולתקציב שלו.

### שלבים

1. הגדרת ההעדפות והתקציב של הלקוח.
2. אתחול התוכנית הראשונית על סמך ההעדפות האלה.
3. ביצוע איטרציות לשיפור התוכנית ולמיטוב שביעות רצונו של הלקוח.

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

1. **אתחול (`__init__` מתודה)**: המחלקה `TravelAgent` מאותחלת עם רשימה של יעדים אפשריים, שלכל אחד מהם מאפיינים כגון שם, עלות וסוג פעילות.

2. **אתחול התוכנית (`bootstrap_plan` מתודה)**: מתודה זו יוצרת תוכנית נסיעה ראשונית על סמך העדפות הלקוח והתקציב שלו. היא עוברת על רשימת היעדים ומוסיפה לתוכנית יעדים שתואמים להעדפות ומתאימים לתקציב.

3. **התאמה להעדפות (`match_preferences` מתודה)**: מתודה זו בודקת אם יעד תואם להעדפות הלקוח.

4. **ביצוע איטרציות על התוכנית (`iterate_plan` מתודה)**: מתודה זו משפרת את התוכנית הראשונית באמצעות ניסיון להחליף כל יעד שבתוכנית בהתאמה טובה יותר, תוך התחשבות בהעדפות הלקוח ובמגבלות התקציב שלו.

5. **חישוב העלות (`calculate_cost` מתודה)**: מתודה זו מחשבת את העלות הכוללת של התוכנית הנוכחית, כולל יעד חדש אפשרי.

#### דוגמת שימוש

- **תוכנית ראשונית**: סוכן הנסיעות יוצר תוכנית ראשונית על סמך העדפות הלקוח לסיורים ותקציב של $2000.
- **תוכנית משופרת**: סוכן הנסיעות מבצע איטרציות על התוכנית כדי למטב אותה בהתאם להעדפות הלקוח ולתקציב שלו.

באמצעות אתחול התוכנית עם יעד ברור (למשל, מיקסום שביעות רצונו של הלקוח) וביצוע איטרציות לשיפור התוכנית, סוכן הנסיעות יכול ליצור מסלול נסיעה מותאם אישית ומיטבי עבור הלקוח. גישה זו מבטיחה שתוכנית הנסיעה תתאים להעדפות הלקוח ולתקציב שלו כבר מההתחלה, ותשתפר בכל איטרציה.

### ניצול LLM לדירוג מחדש ולניקוד

מודלי שפה גדולים (LLM) יכולים לשמש לדירוג מחדש ולניקוד באמצעות הערכת הרלוונטיות והאיכות של מסמכים שאוחזרו או תשובות שנוצרו. כך התהליך עובד:

**אחזור:** שלב האחזור הראשוני שולף קבוצה של מסמכים או תשובות מועמדים על סמך השאילתה.

**דירוג מחדש:** ה-LLM מעריך את המועמדים ומדרג אותם מחדש על סמך הרלוונטיות והאיכות שלהם. שלב זה מבטיח שהמידע הרלוונטי והאיכותי ביותר יוצג ראשון.

**ניקוד:** ה-LLM מעניק לכל מועמד ציון המשקף את הרלוונטיות והאיכות שלו. כך ניתן לבחור את התשובה או המסמך המתאימים ביותר למשתמש.

ניצול LLM לצורך דירוג מחדש וניקוד מאפשר למערכת לספק מידע מדויק יותר ורלוונטי יותר להקשר, וכך לשפר את חוויית המשתמש הכוללת.

הנה דוגמה לאופן שבו סוכן נסיעות עשוי להשתמש במודל שפה גדול (LLM) לדירוג מחדש ולניקוד של יעדי נסיעה על סמך העדפות המשתמש ב-Python:

#### תרחיש - נסיעה לפי העדפות

סוכן נסיעות מעוניין להמליץ ללקוח על יעדי הנסיעה המתאימים ביותר בהתאם להעדפותיו. ה-LLM יסייע לדרג מחדש ולנקד את היעדים, כדי להבטיח שיוצגו האפשרויות הרלוונטיות ביותר.

#### שלבים:

1. איסוף העדפות המשתמש.
2. אחזור רשימה של יעדי נסיעה אפשריים.
3. שימוש ב-LLM לדירוג מחדש ולניקוד של היעדים על סמך העדפות המשתמש.

כך תוכלו לעדכן את הדוגמה הקודמת כדי להשתמש בשירותי Azure OpenAI:

#### דרישות

1. נדרש מינוי Azure.
2. צרו משאב Azure OpenAI וקבלו את מפתח ה-API שלכם.

#### דוגמת קוד Python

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

#### הסבר על הקוד - Preference Booker

1. **אתחול**: המחלקה `TravelAgent` מאותחלת עם רשימה של יעדי נסיעה אפשריים, שלכל אחד מהם מאפיינים כמו שם ותיאור.

2. **קבלת המלצות (`get_recommendations` מתודה)**: מתודה זו יוצרת הנחיה עבור שירות Azure OpenAI על סמך העדפות המשתמש, ושולחת בקשת HTTP POST ל-API של Azure OpenAI כדי לקבל יעדים שדורגו מחדש וקיבלו ניקוד.

3. **יצירת הנחיה (`generate_prompt` מתודה)**: מתודה זו יוצרת הנחיה עבור Azure OpenAI, הכוללת את העדפות המשתמש ואת רשימת היעדים. ההנחיה מנחה את המודל לדרג מחדש ולנקד את היעדים בהתאם להעדפות שצוינו.

4. **קריאה ל-API**: הספרייה `requests` משמשת לשליחת בקשת HTTP POST לנקודת הקצה של Azure OpenAI API. התגובה מכילה את היעדים שדורגו מחדש וקיבלו ניקוד.

5. **דוגמת שימוש**: סוכן הנסיעות אוסף את העדפות המשתמש (למשל, עניין בסיורים ובתרבויות מגוונות) ומשתמש בשירות Azure OpenAI כדי לקבל המלצות על יעדי נסיעה שדורגו מחדש וקיבלו ניקוד.

הקפידו להחליף את `your_azure_openai_api_key` במפתח ה-API האמיתי שלכם של Azure OpenAI ואת `https://your-endpoint.com/...` בכתובת נקודת הקצה האמיתית של פריסת Azure OpenAI שלכם.

ניצול ה-LLM לדירוג מחדש ולניקוד מאפשר לסוכן הנסיעות לספק ללקוחות המלצות נסיעה אישיות ורלוונטיות יותר, ולשפר את החוויה הכוללת שלהם.

### RAG: טכניקת הנחיה לעומת כלי

יצירה מועשרת בשליפה (RAG) יכולה לשמש גם כטכניקת הנחיה וגם ככלי בפיתוח סוכני AI. הבנת ההבדל ביניהן יכולה לעזור לכם לנצל את RAG ביעילות רבה יותר בפרויקטים שלכם.

#### RAG כטכניקת הנחיה

**מה זה?**

- כטכניקת הנחיה, RAG כוללת ניסוח שאילתות או הנחיות ממוקדות שמכוונות את אחזור המידע הרלוונטי מתוך מאגר גדול או מסד נתונים. לאחר מכן נעשה שימוש במידע הזה ליצירת תשובות או לביצוע פעולות.

**איך זה עובד:**

1. **ניסוח הנחיות**: יוצרים הנחיות או שאילתות מובנות היטב על סמך המשימה הנדרשת או הקלט של המשתמש.
2. **אחזור מידע**: משתמשים בהנחיות כדי לחפש נתונים רלוונטיים בבסיס ידע או במערך נתונים קיימים.
3. **יצירת תשובה**: משלבים את המידע שאוחזר עם מודלים של בינה מלאכותית יוצרת כדי להפיק תשובה מקיפה וקוהרנטית.

**דוגמה בסוכן נסיעות**:

- קלט משתמש: "אני רוצה לבקר במוזיאונים בפריז."
- הנחיה: "מצא מוזיאונים מובילים בפריז."
- מידע שאוחזר: פרטים על מוזיאון הלובר, מוזיאון ד'אורסה ועוד.
- תשובה שנוצרה: "הנה כמה מהמוזיאונים המובילים בפריז: מוזיאון הלובר, מוזיאון ד'אורסה ומרכז פומפידו."

#### RAG ככלי

**מה זה?**

- ככלי, RAG היא מערכת משולבת שמבצעת אוטומציה של תהליך האחזור והיצירה, וכך מקלה על מפתחים לממש פונקציות AI מורכבות בלי לנסח ידנית הנחיות לכל שאילתה.

**איך זה עובד:**

1. **שילוב**: משלבים את RAG בארכיטקטורה של סוכן ה-AI, כך שהוא יטפל אוטומטית במשימות האחזור והיצירה.
2. **אוטומציה**: הכלי מנהל את התהליך כולו, מקבלת קלט המשתמש ועד ליצירת התשובה הסופית, בלי צורך בהנחיות מפורשות לכל שלב.
3. **יעילות**: משפרת את ביצועי הסוכן באמצעות ייעול תהליך האחזור והיצירה, ומאפשרת תשובות מהירות ומדויקות יותר.

**דוגמה בסוכן נסיעות**:

- קלט משתמש: "אני רוצה לבקר במוזיאונים בפריז."
- כלי RAG: מאחזר אוטומטית מידע על מוזיאונים ויוצר תשובה.
- תשובה שנוצרה: "הנה כמה מהמוזיאונים המובילים בפריז: מוזיאון הלובר, מוזיאון ד'אורסה ומרכז פומפידו."

### השוואה

| היבט                 | טכניקת הנחיה                                        | כלי                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **ידני לעומת אוטומטי**| ניסוח ידני של הנחיות לכל שאילתה.               | תהליך אוטומטי של אחזור ויצירה.       |
| **שליטה**            | מאפשרת שליטה רבה יותר בתהליך האחזור.             | מייעלת ומבצעת אוטומציה של האחזור והיצירה.|
| **גמישות**        | מאפשרת להתאים הנחיות לצרכים מסוימים.      | יעילה יותר במימושים רחבי היקף.       |
| **מורכבות**         | מחייבת ניסוח ושיפור של ההנחיות.                  | קלה יותר לשילוב בארכיטקטורה של סוכן AI. |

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

הערכת רלוונטיות היא היבט חיוני בביצועי סוכני AI. היא מבטיחה שהמידע שהסוכן מאחזר ויוצר יהיה מתאים, מדויק ומועיל למשתמש. נבחן כיצד להעריך רלוונטיות בסוכני AI, כולל דוגמאות מעשיות ושיטות.

#### מושגי מפתח בהערכת רלוונטיות

1. **מודעות להקשר**:
   - על הסוכן להבין את ההקשר של שאילתת המשתמש כדי לאחזר וליצור מידע רלוונטי.
   - דוגמה: אם משתמש מבקש "המסעדות הטובות ביותר בפריז", על הסוכן להתחשב בהעדפות המשתמש, כגון סוג המטבח והתקציב.

2. **דיוק**:
   - המידע שהסוכן מספק צריך להיות נכון עובדתית ועדכני.
   - דוגמה: המלצה על מסעדות שפתוחות כעת וזכו לביקורות טובות, במקום על אפשרויות מיושנות או סגורות.

3. **כוונת המשתמש**:
   - על הסוכן להסיק את כוונת המשתמש מאחורי השאילתה, כדי לספק את המידע הרלוונטי ביותר.
   - דוגמה: אם משתמש מבקש "מלונות במחירים נוחים", על הסוכן להעדיף אפשרויות זולות.

4. **לולאת משוב**:
   - איסוף וניתוח מתמשכים של משוב משתמשים עוזרים לסוכן לשפר את תהליך הערכת הרלוונטיות שלו.
   - דוגמה: שילוב דירוגים ומשוב של משתמשים על המלצות קודמות כדי לשפר תשובות עתידיות.

#### שיטות מעשיות להערכת רלוונטיות

1. **ניקוד רלוונטיות**:
   - העניקו ציון רלוונטיות לכל פריט שאוחזר, בהתאם למידת ההתאמה שלו לשאילתת המשתמש ולהעדפותיו.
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
   - סננו פריטים לא רלוונטיים ודרגו את הפריטים הנותרים על סמך ציוני הרלוונטיות שלהם.
   - דוגמה:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **עיבוד שפה טבעית (NLP)**:
   - השתמשו בטכניקות NLP כדי להבין את שאילתת המשתמש ולאחזר מידע רלוונטי.
   - דוגמה:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **שילוב משוב משתמשים**:
   - אספו משוב משתמשים על ההמלצות שסופקו והשתמשו בו כדי להתאים את הערכות הרלוונטיות בעתיד.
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

חיפוש לפי כוונה כרוך בהבנה ובפירוש של המטרה או התכלית העומדת בבסיס שאילתת המשתמש, כדי לאחזר וליצור את המידע הרלוונטי והמועיל ביותר. גישה זו חורגת מהתאמה פשוטה של מילות מפתח ומתמקדת בהבנת הצרכים וההקשר האמיתיים של המשתמש.

#### מושגי מפתח בחיפוש לפי כוונה

1. **הבנת כוונת המשתמש**:
   - אפשר לסווג את כוונת המשתמש לשלושה סוגים עיקריים: מידענית, ניווטית ועסקית.
     - **כוונה מידענית**: המשתמש מבקש מידע על נושא מסוים (למשל, "מהם המוזיאונים הטובים ביותר בפריז?").
     - **כוונה ניווטית**: המשתמש רוצה להגיע לאתר או לדף מסוים (למשל, "האתר הרשמי של מוזיאון הלובר").
     - **כוונה עסקית**: המשתמש מתכוון לבצע עסקה, למשל להזמין טיסה או לבצע רכישה (למשל, "הזמן טיסה לפריז").

2. **מודעות להקשר**:
   - ניתוח ההקשר של שאילתת המשתמש מסייע לזהות במדויק את כוונתו. יש להביא בחשבון אינטראקציות קודמות, העדפות משתמש ופרטים מסוימים בשאילתה הנוכחית.

3. **עיבוד שפה טבעית (NLP)**:
   - משתמשים בטכניקות NLP כדי להבין ולפרש שאילתות בשפה טבעית שמספקים המשתמשים. הדבר כולל משימות כמו זיהוי ישויות, ניתוח רגשות ופירוק שאילתות.

4. **התאמה אישית**:
   - התאמה אישית של תוצאות החיפוש על סמך היסטוריית המשתמש, העדפותיו והמשוב שלו משפרת את הרלוונטיות של המידע שאוחזר.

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

5. **דוגמת שימוש**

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

סוכנים ליצירת קוד משתמשים במודלי AI כדי לכתוב ולהריץ קוד, לפתור בעיות מורכבות ולהפוך משימות לאוטומטיות.

### סוכנים ליצירת קוד

סוכנים ליצירת קוד משתמשים במודלי AI גנרטיביים כדי לכתוב ולהריץ קוד. סוכנים אלה יכולים לפתור בעיות מורכבות, להפוך משימות לאוטומטיות ולספק תובנות מועילות באמצעות יצירה והרצה של קוד בשפות תכנות שונות.

#### יישומים מעשיים

1. **יצירת קוד אוטומטית**: יצירת קטעי קוד למשימות מסוימות, כגון ניתוח נתונים, גרידת נתונים מאתרים או למידת מכונה.
2. **SQL כ-RAG**: שימוש בשאילתות SQL כדי לאחזר נתונים ממסדי נתונים ולבצע בהם מניפולציות.
3. **פתרון בעיות**: יצירה והרצה של קוד כדי לפתור בעיות מסוימות, כגון מיטוב אלגוריתמים או ניתוח נתונים.

#### דוגמה: סוכן ליצירת קוד לניתוח נתונים

נניח שאתם מתכננים סוכן ליצירת קוד. כך הוא עשוי לפעול:

1. **משימה**: ניתוח מערך נתונים לזיהוי מגמות ודפוסים.
2. **שלבים**:
   - טעינת מערך הנתונים לכלי לניתוח נתונים.
   - יצירת שאילתות SQL לסינון ולצבירה של הנתונים.
   - הרצת השאילתות ואחזור התוצאות.
   - שימוש בתוצאות ליצירת המחשות חזותיות ותובנות.
3. **משאבים נדרשים**: גישה למערך הנתונים, לכלים לניתוח נתונים וליכולות SQL.
4. **ניסיון**: שימוש בתוצאות ניתוח קודמות כדי לשפר את הדיוק והרלוונטיות של ניתוחים עתידיים.

### דוגמה: סוכן ליצירת קוד לסוכן נסיעות

בדוגמה זו נתכנן סוכן ליצירת קוד בשם Travel Agent, שיסייע למשתמשים לתכנן את הנסיעות שלהם באמצעות יצירה והרצה של קוד. הסוכן יכול לבצע משימות כגון אחזור אפשרויות נסיעה, סינון תוצאות והרכבת מסלול באמצעות AI גנרטיבי.

#### סקירה כללית של הסוכן ליצירת קוד

1. **איסוף העדפות המשתמש**: איסוף קלט מהמשתמש, כגון יעד, תאריכי נסיעה, תקציב ותחומי עניין.
2. **יצירת קוד לאחזור נתונים**: יצירת קטעי קוד לאחזור נתונים על טיסות, מלונות ואטרקציות.
3. **הרצת הקוד שנוצר**: הרצת הקוד שנוצר כדי לאחזר מידע בזמן אמת.
4. **יצירת מסלול נסיעה**: ריכוז הנתונים שאוחזרו לתוכנית נסיעה מותאמת אישית.
5. **התאמה על סמך משוב**: קבלת משוב מהמשתמש ויצירה מחדש של הקוד, אם יש צורך בכך, כדי לחדד את התוצאות.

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

### ניצול מודעות לסביבה ויכולת הסקה

התבססות על הסכמה של הטבלה יכולה בהחלט לשפר את תהליך יצירת השאילתות באמצעות ניצול מודעות לסביבה ויכולת הסקה.

הנה דוגמה לאופן שבו אפשר לעשות זאת:

1. **הבנת הסכמה**: המערכת תבין את הסכמה של הטבלה ותשתמש במידע הזה כבסיס ליצירת השאילתות.
2. **התאמה על סמך משוב**: המערכת תעדכן את העדפות המשתמש על סמך משוב ותסיק אילו שדות בסכמה יש לעדכן.
3. **יצירה והרצה של שאילתות**: המערכת תיצור ותריץ שאילתות לאחזור נתוני טיסות ומלונות מעודכנים על סמך ההעדפות החדשות.

הנה דוגמת קוד Python מעודכנת המשלבת את המושגים האלה:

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

#### הסבר — הזמנה על סמך משוב

1. **מודעות לסכמה**: ה `schema` מילון מגדיר כיצד יש לעדכן העדפות על סמך משוב. הוא כולל שדות כמו `favorites` ו- `avoid`, עם ההתאמות המתאימות.
2. **עדכון העדפות (`adjust_based_on_feedback` השיטה)**: שיטה זו מעדכנת העדפות על סמך משוב מהמשתמש והסכמה.
3. **התאמות המבוססות על הסביבה (`adjust_based_on_environment` השיטה)**: שיטה זו מתאימה את העדכונים לסכמה ולמשוב.
4. **יצירה והרצה של שאילתות**: המערכת יוצרת קוד לאחזור נתוני טיסות ומלונות מעודכנים על סמך ההעדפות המעודכנות, ומדמה את הרצת השאילתות האלה.
5. **יצירת מסלול נסיעה**: המערכת יוצרת מסלול נסיעה מעודכן על סמך הנתונים החדשים של הטיסות, המלונות והאטרקציות.

הפיכת המערכת למודעת לסביבה והסקת מסקנות על סמך הסכמה מאפשרות לה ליצור שאילתות מדויקות ורלוונטיות יותר, וכך לספק המלצות נסיעה טובות יותר וחוויית משתמש מותאמת אישית יותר.

### שימוש ב-SQL ליצירה מועשרת באחזור (RAG) כשיטה

SQL ((שפת שאילתות מובנית)) היא כלי רב עוצמה לעבודה עם מסדי נתונים. כאשר משתמשים בה כחלק מיצירה מועשרת באחזור (RAG) גישה, SQL יכולה לאחזר נתונים רלוונטיים ממסדי נתונים כדי לספק הקשר וליצור תשובות או פעולות בסוכני AI. נבחן כיצד אפשר להשתמש ב-SQL כשיטת RAG בהקשר של Travel Agent.

#### מושגי מפתח

1. **עבודה עם מסדי נתונים**:
   - משתמשים ב-SQL כדי להריץ שאילתות על מסדי נתונים, לאחזר מידע רלוונטי ולבצע מניפולציות בנתונים.
   - דוגמה: אחזור פרטי טיסות, מידע על מלונות ואטרקציות ממסד נתונים של נסיעות.

2. **שילוב עם RAG**:
   - יוצרים שאילתות SQL על סמך קלט והעדפות המשתמש.
   - לאחר מכן משתמשים בנתונים שאוחזרו ליצירת המלצות או פעולות מותאמות אישית.

3. **יצירה דינמית של שאילתות**:
   - סוכן ה-AI יוצר שאילתות SQL דינמיות על סמך ההקשר וצרכי המשתמש.
   - דוגמה: התאמת שאילתות SQL לסינון תוצאות לפי תקציב, תאריכים ותחומי עניין.

#### יישומים

- **יצירת קוד אוטומטית**: יצירת קטעי קוד למשימות מסוימות.
- **SQL כ-RAG**: שימוש בשאילתות SQL לביצוע מניפולציות בנתונים.
- **פתרון בעיות**: יצירה והרצה של קוד כדי לפתור בעיות.

**דוגמה**:
סוכן לניתוח נתונים:

1. **משימה**: ניתוח מערך נתונים כדי למצוא מגמות.
2. **שלבים**:
   - טעינת מערך הנתונים.
   - יצירת שאילתות SQL לסינון הנתונים.
   - הרצת השאילתות ואחזור התוצאות.
   - יצירת המחשות חזותיות ותובנות.
3. **משאבים**: גישה למערך הנתונים ויכולות SQL.
4. **ניסיון**: שימוש בתוצאות קודמות לשיפור ניתוחים עתידיים.

#### דוגמה מעשית: שימוש ב-SQL ב-Travel Agent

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

באמצעות שילוב SQL כחלק מיצירה מועשרת באחזור (RAG) כשיטה, סוכני AI כמו Travel Agent יכולים לאחזר נתונים רלוונטיים ולהשתמש בהם באופן דינמי כדי לספק המלצות מדויקות ומותאמות אישית.

### דוגמה למטא-קוגניציה

כדי להדגים מימוש של מטא-קוגניציה, ניצור סוכן פשוט ש *מהרהר בתהליך קבלת ההחלטות שלו* תוך כדי פתרון בעיה. בדוגמה זו נבנה מערכת שבה סוכן מנסה למטב את בחירת המלון, ואז מעריך את ההסקה שלו עצמו ומתאים את האסטרטגיה שלו כשהוא מבצע שגיאות או בוחר בחירות לא מיטביות.

נדמה זאת באמצעות דוגמה בסיסית שבה הסוכן בוחר מלונות על סמך שילוב של מחיר ואיכות, אך הוא גם ״יהרהר״ בהחלטותיו ויתאים את פעולתו בהתאם.

#### כך הדבר מדגים מטא-קוגניציה:

1. **החלטה ראשונית**: הסוכן יבחר במלון הזול ביותר, בלי להבין את ההשפעה על האיכות.
2. **הרהור והערכה**: לאחר הבחירה הראשונית, הסוכן יבדוק אם המלון הוא בחירה ״גרועה״ באמצעות משוב מהמשתמש. אם יגלה שאיכות המלון הייתה נמוכה מדי, הוא יהרהר בתהליך ההסקה שלו.
3. **התאמת האסטרטגיה**: הסוכן מתאים את האסטרטגיה שלו על סמך ההרהור שלו ועובר מ״הזול ביותר״ ל״highest_quality״, וכך משפר את תהליך קבלת ההחלטות שלו באיטרציות עתידיות.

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

הנקודה המרכזית כאן היא יכולתו של הסוכן:
- להעריך את הבחירות הקודמות שלו ואת תהליך קבלת ההחלטות שלו.
- להתאים את האסטרטגיה שלו על סמך ההרהור הזה, כלומר להפעיל מטא-קוגניציה.

זוהי צורה פשוטה של מטא-קוגניציה, שבה המערכת מסוגלת להתאים את תהליך ההסקה שלה על סמך משוב פנימי.

### סיכום

מטא-קוגניציה היא כלי רב עוצמה שיכול לשפר במידה ניכרת את יכולותיהם של סוכני AI. שילוב תהליכים מטא-קוגניטיביים מאפשר לתכנן סוכנים חכמים יותר, סתגלניים יותר ויעילים יותר. היעזרו במשאבים הנוספים כדי להמשיך ולחקור את העולם המרתק של המטא-קוגניציה בסוכני AI.

### יש לכם שאלות נוספות על תבנית התכנון של מטא-קוגניציה?

הצטרפו ל- [שרת Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.

## השיעור הקודם

[תבנית תכנון של ריבוי סוכנים](../08-multi-agent/README.md)

## השיעור הבא

[סוכני AI בסביבת ייצור](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->