[![תבנית עיצוב לתכנון](../../../translated_images/he/lesson-7-thumbnail.f7163ac557bea123.webp)](https://youtu.be/kPfJ2BrBCMY?si=9pYpPXp0sSbK91Dr)

> _(לחצו על התמונה למעלה כדי לצפות בסרטון של השיעור הזה)_

# עיצוב לתכנון

## מבוא

השיעור הזה יעסוק בנושאים הבאים

* הגדרת יעד כולל ברור ופירוק משימה מורכבת למשימות שאפשר לנהל.
* ניצול של פלט מובנה לקבלת תגובות אמינות יותר וקריאות למכונה.
* יישום גישה מונחית אירועים לטיפול במשימות דינמיות ובקלטים בלתי צפויים.

## מטרות הלמידה

לאחר השלמת השיעור הזה, תבינו כיצד:

* לזהות ולהגדיר יעד כולל עבור סוכן AI, כדי לוודא שהוא יודע בבירור מה צריך להשיג.
* לפרק משימה מורכבת לתת-משימות שאפשר לנהל ולארגן אותן ברצף הגיוני.
* לצייד סוכנים בכלים המתאימים (למשל, כלי חיפוש או כלי ניתוח נתונים), להחליט מתי וכיצד להשתמש בהם ולטפל במצבים בלתי צפויים שמתעוררים.
* להעריך את תוצאות תת-המשימות, למדוד ביצועים ולחזור על פעולות כדי לשפר את הפלט הסופי.

## הגדרת היעד הכולל ופירוק משימה

![הגדרת יעדים ומשימות](../../../translated_images/he/defining-goals-tasks.d70439e19e37c47a.webp)

רוב המשימות בעולם האמיתי מורכבות מכדי להתמודד איתן בצעד אחד. סוכן AI זקוק ליעד תמציתי שינחה את התכנון ואת הפעולות שלו. לדוגמה, נבחן את היעד:

    "Generate a 3-day travel itinerary."

אמנם קל לנסח אותו, אך עדיין יש צורך לחדד אותו. ככל שהיעד ברור יותר, כך הסוכן (וכל משתף פעולה אנושי) יכול להתמקד טוב יותר בהשגת התוצאה הרצויה, כגון יצירת מסלול נסיעה מקיף הכולל אפשרויות טיסה, המלצות למלונות והצעות לפעילויות.

### פירוק משימות

קל יותר לנהל משימות גדולות או מורכבות כאשר מחלקים אותן לתת-משימות קטנות יותר, המכוונות להשגת היעד.
בדוגמה של מסלול הנסיעה, אפשר לפרק את היעד כך:

* הזמנת טיסות
* הזמנת מלון
* השכרת רכב
* התאמה אישית

לאחר מכן, אפשר להקצות לכל תת-משימה סוכנים או תהליכים ייעודיים. סוכן אחד עשוי להתמחות בחיפוש אחר עסקאות הטיסה הטובות ביותר, סוכן אחר יתמקד בהזמנת מלונות וכן הלאה. לאחר מכן, סוכן מתאם או סוכן "במורד הזרם" יכול לאסוף את התוצאות האלה וליצור מהן מסלול נסיעה אחיד עבור משתמש הקצה.

גישה מודולרית זו מאפשרת גם שיפורים הדרגתיים. למשל, אפשר להוסיף סוכנים ייעודיים להמלצות על אוכל או להצעות לפעילויות מקומיות ולשפר את מסלול הנסיעה עם הזמן.

### פלט מובנה

מודלי שפה גדולים (LLMs) יכולים ליצור פלט מובנה (למשל, JSON), שקל יותר לסוכנים או לשירותים במורד הזרם לנתח ולעבד. הדבר שימושי במיוחד בהקשר של ריבוי סוכנים, שבו אפשר להפעיל את המשימות האלה לאחר קבלת פלט התכנון.

קטע הקוד הבא ב-Python מדגים סוכן תכנון פשוט שמפרק יעד לתת-משימות ומייצר תוכנית מובנית:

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

### סוכן תכנון עם תזמור של ריבוי סוכנים

בדוגמה הזו, סוכן Semantic Router מקבל בקשת משתמש (למשל, "אני צריך תוכנית למלון לטיול שלי.").

לאחר מכן, המתכנן:

* מקבל את תוכנית המלון: המתכנן מקבל את הודעת המשתמש, ועל סמך הנחיית מערכת (הכוללת פרטים על הסוכנים הזמינים), יוצר תוכנית נסיעה מובנית.
* מפרט את הסוכנים ואת הכלים שלהם: מרשם הסוכנים מכיל רשימה של סוכנים (למשל, לטיסות, למלונות, להשכרת רכב ולפעילויות), לצד הפונקציות או הכלים שהם מציעים.
* מנתב את התוכנית לסוכנים המתאימים: בהתאם למספר תת-המשימות, המתכנן שולח את ההודעה ישירות לסוכן ייעודי (בתרחישים הכוללים משימה יחידה) או מתאם באמצעות מנהל צ'אט קבוצתי לשיתוף פעולה בין מספר סוכנים.
* מסכם את התוצאה: לבסוף, המתכנן מסכם את התוכנית שנוצרה כדי להבהיר אותה.
דוגמת הקוד הבאה ב-Python מדגימה את השלבים האלה:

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

להלן הפלט של הקוד הקודם, ואז אפשר להשתמש בפלט המובנה הזה כדי לנתב אל `assigned_agent` ולסכם את תוכנית הנסיעה עבור משתמש הקצה.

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

השלימו את [הגדרת סביבת Foundry למחברת](../00-course-setup/README.md#verify-your-setup), ולאחר מכן הריצו את [מחברת התכנון](./code_samples/07-python-agent-framework.ipynb). כלי ההזמנות שלה מדומים; אין צורך בפרטי כניסה לשירותי נסיעות.

### תכנון איטרטיבי

חלק מהמשימות דורשות חילופי דברים או תכנון מחדש, שבהם התוצאה של תת-משימה אחת משפיעה על הבאה אחריה. לדוגמה, אם הסוכן מגלה פורמט נתונים בלתי צפוי במהלך הזמנת הטיסות, ייתכן שיהיה עליו להתאים את האסטרטגיה לפני שימשיך להזמנת מלונות.

נוסף על כך, משוב מהמשתמש (למשל, החלטה של אדם שהוא מעדיף טיסה מוקדמת יותר) עשוי להוביל לתכנון מחדש חלקי. גישה דינמית ואיטרטיבית זו מבטיחה שהפתרון הסופי יתאים למגבלות בעולם האמיתי ולהעדפות המשתנות של המשתמש.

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

לתכנון מקיף יותר, כדאי לעיין ב<a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">פוסט בבלוג</a> על Magnetic One לפתרון משימות מורכבות.

## סיכום

במאמר זה ראינו דוגמה ליצירת מתכנן שיכול לבחור באופן דינמי את הסוכנים הזמינים שהוגדרו. הפלט של המתכנן מפרק את המשימות ומקצה להן סוכנים כדי שאפשר יהיה לבצע אותן. ההנחה היא שלסוכנים יש גישה לפונקציות/כלים הדרושים לביצוע המשימה. לצד הסוכנים, אפשר לכלול דפוסים נוספים כמו רפלקציה, סיכום וצ'אט בסבב כדי להתאים את המערכת עוד יותר.

## משאבים נוספים

Magentic One - מערכת כללית מרובת סוכנים לפתרון משימות מורכבות, שהשיגה תוצאות מרשימות במדדי ביצועים מאתגרים רבים בתחום הסוכנים. מקור: <a href="https://www.microsoft.com/research/articles/magentic-one-a-generalist-multi-agent-system-for-solving-complex-tasks" target="_blank">Magentic One</a>. במימוש הזה, המתזמר יוצר תוכניות ייעודיות למשימות ומאציל אותן לסוכנים הזמינים. נוסף על התכנון, המתזמר משתמש גם במנגנון מעקב כדי לנטר את התקדמות המשימה ולתכנן מחדש לפי הצורך.

### יש לכם שאלות נוספות על תבנית העיצוב לתכנון?

הצטרפו ל-[שרת Discord של Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) כדי לפגוש לומדים אחרים, להשתתף בשעות קבלה ולקבל תשובות לשאלות שלכם על סוכני AI.

## השיעור הקודם

[בניית סוכני AI אמינים](../06-building-trustworthy-agents/README.md)

## השיעור הבא

[תבנית עיצוב לריבוי סוכנים](../08-multi-agent/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->