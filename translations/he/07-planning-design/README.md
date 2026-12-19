[![תבנית עיצוב לתכנון](../../../translated_images/he/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

# תכנון עיצוב

## מבוא

השיעור הזה יעסוק בנושאים הבאים

* הגדרת יעד כולל ברור ופירוק משימה מורכבת למשימות שניתן לנהל.
* שימוש בפלט מובנה כדי לקבל תגובות אמינות יותר וקריאות למכונה.
* יישום גישה מונחית אירועים לטיפול במשימות דינמיות ובקלטים בלתי צפויים.

## מטרות הלמידה

לאחר השלמת השיעור הזה, תבינו כיצד:

* לזהות ולהגדיר יעד כולל עבור סוכן AI, כדי שיהיה לו ברור מה עליו להשיג.
* לפרק משימה מורכבת לתת־משימות שניתן לנהל ולארגן אותן ברצף הגיוני.
* לצייד סוכנים בכלים המתאימים (למשל, כלי חיפוש או כלים לניתוח נתונים), להחליט מתי וכיצד להשתמש בהם ולטפל במצבים בלתי צפויים שעולים.
* להעריך את תוצאות תת־המשימות, למדוד ביצועים ולחזור ולשפר פעולות כדי לשפר את התוצאה הסופית.

## הגדרת היעד הכולל ופירוק המשימה

![הגדרת יעדים ומשימות](../../../translated_images/he/defining-goals-tasks.d70439e19e37c47a.webp)

רוב המשימות בעולם האמיתי מורכבות מכדי לבצע אותן בשלב אחד. סוכן AI זקוק ליעד תמציתי שינחה את התכנון והפעולות שלו. לדוגמה, חשבו על היעד הבא:

    "Generate a 3-day travel itinerary."

אף שקל לנסח אותו, עדיין יש צורך לחדד אותו. ככל שהיעד ברור יותר, כך הסוכן (וכל שותף אנושי) יכולים להתמקד בהשגת התוצאה הרצויה, כגון יצירת מסלול טיול מקיף הכולל אפשרויות טיסה, המלצות למלונות והצעות לפעילויות.

### פירוק משימות

משימות גדולות או מורכבות נעשות קלות יותר לניהול כשמחלקים אותן לתת־משימות קטנות יותר, המכוונות להשגת יעד.
בדוגמה של מסלול הטיול, אפשר לפרק את היעד למשימות הבאות:

* הזמנת טיסות
* הזמנת מלון
* השכרת רכב
* התאמה אישית

לאחר מכן ניתן להקצות כל תת־משימה לסוכנים או לתהליכים ייעודיים. סוכן אחד עשוי להתמחות בחיפוש אחר מבצעי הטיסות הטובים ביותר, אחר יתמקד בהזמנת מלונות וכן הלאה. לאחר מכן, סוכן מתאם או סוכן "בשלב הבא" יכול לאחד את התוצאות למסלול טיול מגובש אחד עבור המשתמש הקצה.

גישה מודולרית זו מאפשרת גם שיפורים הדרגתיים. לדוגמה, אפשר להוסיף סוכנים ייעודיים להמלצות על אוכל או להצעות לפעילויות מקומיות ולשפר את מסלול הטיול לאורך זמן.

### פלט מובנה

מודלי שפה גדולים (LLMs) יכולים ליצור פלט מובנה (למשל, JSON) שקל יותר לסוכנים או לשירותים בשלבים הבאים לנתח ולעבד. הדבר שימושי במיוחד בהקשר של מערכת מרובת סוכנים, שבה ניתן להפעיל את המשימות האלה לאחר קבלת פלט התכנון.

קטע הקוד הבא ב-Python מדגים סוכן תכנון פשוט שמפרק יעד לתת־משימות ומפיק תוכנית מובנית:

```python
from pydantic import BaseModel
from enum import Enum
from typing import List, Optional, Union
import json
import os
from typing import Optional
from pprint import pprint
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model
class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum  # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Define the user message
system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Provide your response in JSON format with the following structure:
{'main_task': 'Plan a family trip from Singapore to Melbourne.',
 'subtasks': [{'assigned_agent': 'flight_booking',
               'task_details': 'Book round-trip flights from Singapore to '
                               'Melbourne.'}
    Below are the available agents specialised in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text
pprint(json.loads(response_content))
```

### סוכן תכנון עם תזמור מרובה סוכנים

בדוגמה זו, סוכן Semantic Router מקבל בקשה ממשתמש (למשל, "אני צריך תוכנית למלונות בטיול שלי.").

לאחר מכן המתכנן:

* מקבל את תוכנית המלונות: המתכנן מקבל את הודעת המשתמש ועל סמך הנחיית מערכת (הכוללת פרטים על הסוכנים הזמינים), יוצר תוכנית טיול מובנית.
* מציג את הסוכנים ואת הכלים שלהם: רישום הסוכנים מכיל רשימה של סוכנים (למשל, לטיסות, למלונות, להשכרת רכב ולפעילויות) וכן את הפונקציות או הכלים שהם מציעים.
* מעביר את התוכנית לסוכנים המתאימים: בהתאם למספר תת־המשימות, המתכנן שולח את ההודעה ישירות לסוכן ייעודי (בתרחישים של משימה יחידה) או מתאם באמצעות מנהל צ'אט קבוצתי לשיתוף פעולה בין כמה סוכנים.
* מסכם את התוצאה: לבסוף, המתכנן מסכם את התוכנית שנוצרה כדי להבהיר אותה.
דוגמת קוד ה-Python הבאה ממחישה את השלבים האלה:

```python

from pydantic import BaseModel

from enum import Enum
from typing import List, Optional, Union

class AgentEnum(str, Enum):
    FlightBooking = "flight_booking"
    HotelBooking = "hotel_booking"
    CarRental = "car_rental"
    ActivitiesBooking = "activities_booking"
    DestinationInfo = "destination_info"
    DefaultAgent = "default_agent"
    GroupChatManager = "group_chat_manager"

# Travel SubTask Model

class TravelSubTask(BaseModel):
    task_details: str
    assigned_agent: AgentEnum # we want to assign the task to the agent

class TravelPlan(BaseModel):
    main_task: str
    subtasks: List[TravelSubTask]
    is_greeting: bool
import json
import os
from typing import Optional

from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the client

provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

from pprint import pprint

# Define the user message

system_prompt = """You are a planner agent.
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(input=user_message, instructions=system_prompt)

response_content = response.output_text

# Print the response content after loading it as JSON

pprint(json.loads(response_content))
```

להלן הפלט של הקוד הקודם, ואפשר להשתמש בפלט המובנה הזה כדי לנתב אל `assigned_agent` ולסכם את תוכנית הטיול עבור משתמש הקצה.

```json
{
    "is_greeting": "False",
    "main_task": "Plan a family trip from Singapore to Melbourne.",
    "subtasks": [
        {
            "assigned_agent": "flight_booking",
            "task_details": "Book round-trip flights from Singapore to Melbourne."
        },
        {
            "assigned_agent": "hotel_booking",
            "task_details": "Find family-friendly hotels in Melbourne."
        },
        {
            "assigned_agent": "car_rental",
            "task_details": "Arrange a car rental suitable for a family of four in Melbourne."
        },
        {
            "assigned_agent": "activities_booking",
            "task_details": "List family-friendly activities in Melbourne."
        },
        {
            "assigned_agent": "destination_info",
            "task_details": "Provide information about Melbourne as a travel destination."
        }
    ]
}
```

השלימו את [הגדרת סביבת העבודה של Foundry](../00-course-setup/README.md#verify-your-setup), ולאחר מכן הפעילו את [מחברת התכנון](./code_samples/07-python-agent-framework.ipynb). כלי ההזמנה שבה מדומים; אין צורך בפרטי התחברות לשירותי נסיעות.

### תכנון איטרטיבי

משימות מסוימות דורשות הלוך ושוב או תכנון מחדש, כאשר התוצאה של תת־משימה אחת משפיעה על הבאה. לדוגמה, אם הסוכן מגלה פורמט נתונים בלתי צפוי בעת הזמנת טיסות, ייתכן שיהיה עליו להתאים את האסטרטגיה שלו לפני שיעבור להזמנת מלונות.

בנוסף, משוב מהמשתמש (למשל, אדם שמחליט שהוא מעדיף טיסה מוקדמת יותר) יכול להוביל לתכנון מחדש חלקי. הגישה הדינמית והאיטרטיבית הזו מבטיחה שהפתרון הסופי יתאים למגבלות העולם האמיתי ולהעדפות המשתנות של המשתמש.

למשל, קוד לדוגמה

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
#.. same as previous code and pass on the user history, current plan

system_prompt = """You are a planner agent to optimize the
    Your job is to decide which agents to run based on the user's request.
    Below are the available agents specialized in different tasks:
    - FlightBooking: For booking flights and providing flight information
    - HotelBooking: For booking hotels and providing hotel information
    - CarRental: For booking cars and providing car rental information
    - ActivitiesBooking: For booking activities and providing activity information
    - DestinationInfo: For providing information about destinations
    - DefaultAgent: For handling general requests"""

user_message = "Create a travel plan for a family of 2 kids from Singapore to Melbourne"

response = client.create_response(
    input=user_message,
    instructions=system_prompt,
    context=f"Previous travel plan - {TravelPlan}",
)
# .. re-plan and send the tasks to respective agents
```

לתכנון מקיף יותר, מומלץ לבדוק את Magnetic One <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">פוסט בבלוג</a> לפתרון משימות מורכבות.

## סיכום

במאמר הזה ראינו דוגמה לאופן שבו אפשר ליצור מתכנן שבוחר באופן דינמי מבין הסוכנים הזמינים שהוגדרו. פלט המתכנן מפרק את המשימות ומקצה אותן לסוכנים כדי שיוכלו לבצע אותן. ההנחה היא שלסוכנים יש גישה לפונקציות/לכלים הדרושים לביצוע המשימה. נוסף על הסוכנים, אפשר לכלול תבניות אחרות, כגון רפלקציה, סיכום וצ'אט בסבב, כדי להתאים את המערכת עוד יותר.

## משאבים נוספים

Magentic One — מערכת כללית מרובת סוכנים לפתרון משימות מורכבות, שהשיגה תוצאות מרשימות בכמה מדדי ביצועים מאתגרים של מערכות סוכנים. מקור: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. במימוש הזה, המתזמר יוצר תוכניות ייעודיות למשימות ומאציל אותן לסוכנים הזמינים. לצד התכנון, המתזמר משתמש גם במנגנון מעקב לניטור התקדמות המשימה ולתכנון מחדש לפי הצורך.

### יש לכם שאלות נוספות על תבנית עיצוב התכנון?

הצטרפו ל- [שרת Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.

## השיעור הקודם

[בניית סוכני AI אמינים](../06-building-trustworthy-agents/README.md)

## השיעור הבא

[תבנית עיצוב מרובת סוכנים](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->