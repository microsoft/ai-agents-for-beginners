[![סוכני בינה מלאכותית אמינים](../../../translated_images/he/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

# בניית סוכני בינה מלאכותית אמינים

## מבוא

השיעור הזה יעסוק בנושאים הבאים:

- כיצד לבנות ולפרוס סוכני בינה מלאכותית בטוחים ויעילים
- שיקולי אבטחה חשובים בעת פיתוח סוכני בינה מלאכותית.
- כיצד לשמור על פרטיות הנתונים והמשתמשים בעת פיתוח סוכני בינה מלאכותית.

## מטרות הלמידה

לאחר השלמת השיעור הזה, תדעו כיצד:

- לזהות סיכונים ולצמצם אותם בעת יצירת סוכני בינה מלאכותית.
- ליישם אמצעי אבטחה כדי להבטיח שהנתונים והגישה ינוהלו כראוי.
- ליצור סוכני בינה מלאכותית השומרים על פרטיות הנתונים ומספקים חוויית משתמש איכותית.

## בטיחות

נתחיל בבחינת בניית יישומים בטוחים מבוססי סוכנים. בטיחות פירושה שסוכן הבינה המלאכותית פועל בהתאם לתכנון. כבונים של יישומים מבוססי סוכנים, יש לנו שיטות וכלים למקסום הבטיחות:

### בניית מסגרת להודעות מערכת

אם אי פעם בניתם יישום בינה מלאכותית באמצעות מודלי שפה גדולים (LLMs), אתם יודעים עד כמה חשוב לתכנן הנחיית מערכת או הודעת מערכת חזקה. הנחיות אלה מגדירות את כללי-העל, ההוראות והקווים המנחים לאופן שבו ה-LLM יתקשר עם המשתמש ועם הנתונים.

עבור סוכני בינה מלאכותית, הנחיית המערכת חשובה אף יותר, משום שהסוכנים יזדקקו להוראות מדויקות מאוד כדי להשלים את המשימות שתכננו עבורם.

כדי ליצור הנחיות מערכת שניתן להרחיב, נוכל להשתמש במסגרת להודעות מערכת כדי לבנות סוכן אחד או יותר ביישום שלנו:

![בניית מסגרת להודעות מערכת](../../../translated_images/he/system-message-framework.3a97368c92d11d68.webp)

#### שלב 1: יצירת הודעת מערכת מטא 

הנחיית המטא תשמש LLM ליצירת הנחיות המערכת עבור הסוכנים שניצור. נתכנן אותה כתבנית כדי שנוכל ליצור ביעילות כמה סוכנים, אם יהיה בכך צורך.

הנה דוגמה להודעת מערכת מטא שהיינו נותנים ל-LLM:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### שלב 2: יצירת הנחיה בסיסית

השלב הבא הוא ליצור הנחיה בסיסית שמתארת את סוכן הבינה המלאכותית. עליכם לכלול את תפקיד הסוכן, את המשימות שישלים ואת כל האחריויות הנוספות שלו.

הנה דוגמה:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### שלב 3: מסירת הודעת מערכת בסיסית ל-LLM

כעת נוכל למטב את הודעת המערכת הזאת באמצעות מסירת הודעת מערכת המטא כהודעת המערכת, יחד עם הודעת המערכת הבסיסית שלנו.

כך תתקבל הודעת מערכת שתוכננה טוב יותר להנחיית סוכני הבינה המלאכותית שלנו:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### שלב 4: איטרציה ושיפור

היתרון של מסגרת הודעות המערכת הזאת הוא שהיא מאפשרת ליצור הודעות מערכת עבור כמה סוכנים בקלות רבה יותר, וכן לשפר את הודעות המערכת לאורך זמן. נדיר שתהיה לכם הודעת מערכת שעובדת מהניסיון הראשון עבור כל תרחיש השימוש שלכם. היכולת לבצע שינויים ושיפורים קטנים על ידי שינוי הודעת המערכת הבסיסית והעברתה דרך המערכת תאפשר לכם להשוות ולהעריך תוצאות.

## הבנת איומים

כדי לבנות סוכני בינה מלאכותית אמינים, חשוב להבין ולצמצם את הסיכונים והאיומים הנשקפים לסוכן שלכם. נבחן רק חלק מהאיומים השונים על סוכני בינה מלאכותית וכיצד תוכלו לתכנן ולהיערך אליהם טוב יותר.

![הבנת איומים](../../../translated_images/he/understanding-threats.89edeada8a97fc0f.webp)

### משימה והוראות

**תיאור:** תוקפים מנסים לשנות את ההוראות או המטרות של סוכן הבינה המלאכותית באמצעות הנחיות או מניפולציה של קלטים.

**צמצום סיכונים**: בצעו בדיקות אימות והשתמשו במסנני קלט כדי לזהות הנחיות שעלולות להיות מסוכנות לפני שהן מעובדות על ידי סוכן הבינה המלאכותית. מכיוון שהתקפות אלה דורשות בדרך כלל אינטראקציה תכופה עם הסוכן, הגבלת מספר התורות בשיחה היא דרך נוספת למנוע התקפות מסוג זה.

### גישה למערכות קריטיות

**תיאור**: אם לסוכן בינה מלאכותית יש גישה למערכות ולשירותים המאחסנים נתונים רגישים, תוקפים יכולים לפגוע בתקשורת בין הסוכן לשירותים האלה. אלה עשויות להיות התקפות ישירות או ניסיונות עקיפים להשיג מידע על המערכות האלה באמצעות הסוכן.

**צמצום סיכונים**: כדי למנוע התקפות מסוג זה, יש להעניק לסוכני בינה מלאכותית גישה למערכות רק כשהדבר נחוץ. גם התקשורת בין הסוכן למערכת צריכה להיות מאובטחת. יישום של אימות ובקרת גישה הוא דרך נוספת להגן על המידע הזה.

### העמסת יתר על משאבים ושירותים

**תיאור:** סוכני בינה מלאכותית יכולים לגשת לכלים ולשירותים שונים כדי להשלים משימות. תוקפים יכולים לנצל יכולת זו כדי לתקוף את השירותים האלה באמצעות שליחת מספר רב של בקשות דרך סוכן הבינה המלאכותית, דבר שעלול לגרום לכשלים במערכת או לעלויות גבוהות.

**צמצום סיכונים:** יש ליישם מדיניות המגבילה את מספר הבקשות שסוכן בינה מלאכותית יכול לשלוח לשירות. הגבלת מספר התורות בשיחה ומספר הבקשות לסוכן הבינה המלאכותית שלכם היא דרך נוספת למנוע התקפות מסוג זה.

### הרעלת בסיס הידע

**תיאור:** סוג התקפה זה אינו מכוון ישירות לסוכן הבינה המלאכותית, אלא לבסיס הידע ולשירותים האחרים שבהם ישתמש הסוכן. הדבר עשוי לכלול השחתה של הנתונים או המידע שבהם סוכן הבינה המלאכותית ישתמש כדי להשלים משימה, ולהוביל לתגובות מוטות או בלתי רצויות למשתמש.

**צמצום סיכונים:** בצעו אימותים שוטפים של הנתונים שבהם ישתמש סוכן הבינה המלאכותית בתהליכי העבודה שלו. ודאו שהגישה לנתונים האלה מאובטחת ושרק אנשים מהימנים משנים אותם, כדי למנוע התקפה מסוג זה.

### שגיאות מדורגות

**תיאור:** סוכני בינה מלאכותית ניגשים לכלים ולשירותים שונים כדי להשלים משימות. שגיאות שנגרמות על ידי תוקפים עלולות להוביל לכשלים במערכות אחרות שאליהן מחובר סוכן הבינה המלאכותית, וכך לגרום להתפשטות ההתקפה ולהקשות על איתור מקור הבעיה.

**צמצום סיכונים**: דרך אחת למנוע זאת היא להפעיל את סוכן הבינה המלאכותית בסביבה מוגבלת, למשל לבצע משימות במכל Docker, כדי למנוע התקפות ישירות על המערכת. יצירת מנגנוני גיבוי ולוגיקת ניסיון חוזר כשמערכות מסוימות מחזירות שגיאה היא דרך נוספת למנוע כשלים נרחבים יותר במערכת.

## אדם בתהליך

דרך יעילה נוספת לבניית מערכות אמינות של סוכני בינה מלאכותית היא שילוב אדם בתהליך. כך נוצר תהליך שבו משתמשים יכולים לספק משוב לסוכנים במהלך ההרצה. המשתמשים למעשה מתפקדים כסוכנים במערכת מרובת סוכנים, ומאשרים או מפסיקים את התהליך המתבצע.

![אדם בתהליך](../../../translated_images/he/human-in-the-loop.5f0068a678f62f4f.webp)

הנה קטע קוד המשתמש ב-Microsoft Agent Framework כדי להראות כיצד מושג זה מיושם:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## סיכום

בניית סוכני בינה מלאכותית אמינים דורשת תכנון קפדני, אמצעי אבטחה חזקים ואיטרציה מתמשכת. באמצעות יישום מערכות מובנות של הנחיות מטא, הבנת איומים אפשריים והחלת אסטרטגיות לצמצום סיכונים, מפתחים יכולים ליצור סוכני בינה מלאכותית בטוחים ויעילים כאחד. נוסף על כך, שילוב גישה של אדם בתהליך מבטיח שסוכני הבינה המלאכותית יישארו מותאמים לצורכי המשתמשים תוך צמצום הסיכונים. ככל שהבינה המלאכותית ממשיכה להתפתח, גישה יזומה לאבטחה, לפרטיות ולשיקולים אתיים תהיה חיונית לטיפוח אמון ואמינות במערכות המבוססות על בינה מלאכותית.

## דוגמאות קוד

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): הדגמה שלב אחר שלב של מסגרת הודעות המערכת המבוססת על הנחיית מטא.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): שערי אישור לפני פעולה, סיווג רמות סיכון ורישום ביקורת עבור סוכנים אמינים.

### יש לכם שאלות נוספות על בניית סוכני בינה מלאכותית אמינים?

הצטרפו ל-[Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני בינה מלאכותית.

## משאבים נוספים

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">בינה מלאכותית אחראית עבור Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">הערכה ויכולת תצפית ב-Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">הודעות מערכת לבטיחות</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">תבנית להערכת סיכונים</a>

## השיעור הקודם

[RAG מבוסס סוכנים](../05-agentic-rag/README.md)

## השיעור הבא

[תבנית עיצוב לתכנון](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->