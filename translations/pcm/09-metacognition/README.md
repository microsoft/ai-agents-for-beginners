[![Multi-Agent Design](../../../translated_images/pcm/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Klik di piksa we dey top to watch video of dis lesson)_
# Metacognition for AI Agents

## Introduction

Di [Python notebook](./code_samples/09-python-agent-framework.ipynb) dey run for one Foundry project wey dey use your CLI sign-in. Follow di [course setup](../00-course-setup/README.md#verify-your-setup); you no need di API key wey dem show for one separate example wey dey below for di notebook.

Welcome to di lesson about metacognition for AI agents! Dem design dis chapter for beginners wey wan sabi how AI agents fit think about how dem dey think. By di time you finish dis lesson, you go sabi important ideas and get practical examples wey you fit use apply metacognition for AI agent design.

## Learning Goals

After you finish dis lesson, you go fit:

1. Sabi di meaning of reasoning loops for agent definitions.
2. Use planning and evaluation techniques to help agents correct demself.
3. Create your own agents wey fit change code to do tasks.

## Introduction to Metacognition

Metacognition na higher-level thinking processes wey involve thinking about how person dey think. For AI agents, dis mean say dem fit check and adjust wetin dem dey do based on self-awareness and wetin happen before. Metacognition, or “thinking about thinking,” na important idea for developing agentic AI systems. E involve AI systems sabi wetin dey happen inside dem and fit monitor, control, and change how dem dey behave based on dat. Na like when we dey read di room or look problem. Dis self-awareness fit help AI systems make better decisions, find errors, and improve how dem dey perform as time dey go—again e connect to di Turing test and di debate about whether AI go take over.

For agentic AI systems, metacognition fit help solve some challenges, like:
- Transparency: Make sure say AI systems fit explain how dem reason and di decisions wey dem make.
- Reasoning: Improve how AI systems fit put information together and make correct decisions.
- Adaptation: Allow AI systems adjust to new places and changing conditions.
- Perception: Improve how correct AI systems dey recognize and understand data from di environment around dem.

### Wetin Be Metacognition?

Metacognition, or “thinking about thinking,” na higher-level thinking process wey involve person knowing and controlling their own thinking processes. For AI, metacognition give agents power to check and adjust their plans and actions, so dem fit solve problems and make decisions better. When you understand metacognition, you fit design AI agents wey no be only more intelligent, but also fit adapt and work well pass. For true metacognition, you go see di AI clearly reasoning about how e dey reason.

Example: “I choose cheaper flights first because… I fit dey miss direct flights, so make I check am again.”
E dey keep track of how or why e choose one particular route.
- E notice say e make mistakes because e depend too much on wetin user like last time, so e change how e dey make decisions, no be only di final recommendation.
- E dey find patterns like, “Anytime I see say user mention ‘too crowded,’ I no suppose only remove some places to visit, I suppose also think say my way of choosing ‘top attractions’ no good if I always rank dem by popularity.”

### Why Metacognition Important for AI Agents

Metacognition get important role for AI agent design for some reasons:

![Why Metacognition Important](../../../translated_images/pcm/importance-of-metacognition.b381afe9aae352f7.webp)

- Self-Reflection: Agents fit check how well dem dey perform and find areas wey dem need improve.
- Adaptability: Agents fit change their plans based on wetin happen before and how di environment dey change.
- Error Correction: Agents fit find and correct errors by demself, so di results go more correct.
- Resource Management: Agents fit make better use of resources, like time and computer power, by planning and checking wetin dem dey do.

## Parts of an AI Agent

Before we go into metacognitive processes, e important make you understand di basic parts of AI agent. AI agent normally get:

- Persona: Di agent character and qualities, wey show how e dey interact with users.
- Tools: Di abilities and functions wey di agent fit use.
- Skills: Di knowledge and experience wey di agent get.

All dis parts dey work together to create one “expertise unit” wey fit do specific tasks.

**Example**:
Think about travel agent, agent service wey no be only plan your holiday but also change its route based on real-time data and wetin happen for past customer trips.

### Example: Metacognition for Travel Agent Service

Imagine say you dey design one travel agent service wey AI power. Dis agent, “Travel Agent,” dey help users plan their holidays. To add metacognition, Travel Agents need to check and adjust wetin e dey do based on self-awareness and wetin happen before. Na so metacognition fit help:

#### Di Work Wey E Dey Do Now

Di work wey e dey do now na to help one user plan trip go Paris.

#### Steps to Finish Di Work

1. **Collect Wetin User Like**: Ask di user about their travel dates, budget, wetin dem like (for example, museums, food, shopping), and any special needs.
2. **Find Information**: Search for flight options, places to stay, attractions, and restaurants wey match wetin di user like.
3. **Make Recommendations**: Give di user personal plan for their trip with flight details, hotel bookings, and activities wey dem fit do.
4. **Adjust Based on Feedback**: Ask di user wetin dem think about di recommendations and make changes wey need to happen.

#### Resources Wey E Need

- Access to flight and hotel booking databases.
- Information about Paris attractions and restaurants.
- User feedback data from past interactions.

#### Experience and Self-Reflection

Travel Agent dey use metacognition to check how e dey perform and learn from wetin happen before. For example:

1. **Check User Feedback**: Travel Agent dey check user feedback to know which recommendations dem like and which ones dem no like. E dey adjust future suggestions based on dat.
2. **Adaptability**: If user don talk before say dem no like crowded places, Travel Agent go avoid recommending popular tourist places during busy hours for future.
3. **Error Correction**: If Travel Agent make mistake for past booking, like suggesting hotel wey don full, e go learn to check availability well-well before e make recommendations.

#### Practical Example for Developer

Na dis simplified example show how Travel Agents code fit look when e dey use metacognition:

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

#### Why Metacognition Matter

- **Self-Reflection**: Agents fit check how dem dey perform and find areas wey dem need improve.
- **Adaptability**: Agents fit change plans based on feedback and changing conditions.
- **Error Correction**: Agents fit find and correct mistakes by demself.
- **Resource Management**: Agents fit make better use of resources, like time and computer power.

When Travel Agent use metacognition, e fit give more personal and correct travel recommendations, and make di whole user experience better.

---

## 2. Planning for Agents

Planning na important part of how AI agent dey behave. E involve outlining di steps wey e need to take to reach one goal, while e dey consider di current situation, resources, and possible problems.

### Parts of Planning

- **Current Task**: Explain di task clear-clear.
- **Steps to Finish Di Task**: Break di task into small steps wey easy to manage.
- **Resources Wey E Need**: Find di resources wey e need.
- **Experience**: Use wetin happen before to guide planning.

**Example**:
Na dis be di steps wey Travel Agent need to take to help user plan their trip well:

### Steps for Travel Agent

1. **Collect Wetin User Like**
   - Ask di user for details about their travel dates, budget, wetin dem like, and any special needs.
   - Examples: “When you dey plan to travel?” “Wetin be your budget range?” “Wetin you like to do when you dey holiday?”

2. **Find Information**
   - Search for travel options wey match wetin di user like.
   - **Flights**: Find available flights wey dey inside di user budget and their preferred travel dates.
   - **Places to Stay**: Find hotels or rental properties wey match wetin di user like about location, price, and amenities.
   - **Attractions and Restaurants**: Find popular attractions, activities, and food options wey match wetin di user like.

3. **Make Recommendations**
   - Put all di information wey you find together as one personal trip plan.
   - Give details like flight options, hotel bookings, and activities wey dem fit do, and make sure say di recommendations match wetin di user like.

4. **Show Trip Plan to User**
   - Show di suggested trip plan to di user make dem check am.
   - Example: “Na dis be trip plan wey I suggest for your Paris trip. E get flight details, hotel bookings, and list of activities and restaurants wey I recommend. Tell me wetin you think!”

5. **Collect Feedback**
   - Ask di user wetin dem think about di trip plan wey you suggest.
   - Examples: “You like di flight options?” “Di hotel fit your needs?” “Get any activities wey you wan add or remove?”

6. **Adjust Based on Feedback**
   - Change di trip plan based on di feedback wey di user give.
   - Make changes wey need to happen to flight, place to stay, and activity recommendations so dem fit match wetin di user like better.

7. **Final Confirmation**
   - Show di updated trip plan to di user make dem confirm am finally.
   - Example: “I don make di changes based on your feedback. Na dis be di updated trip plan. Everything look good to you?”

8. **Book and Confirm Reservations**
   - After di user approve di trip plan, continue to book flights, places to stay, and any activities wey dem plan before.
   - Send confirmation details to di user.

9. **Continue to Support**
   - Still dey available to help di user with any changes or extra requests before and during their trip.
   - Example: “If you need any more help during your trip, no hesitate to contact me anytime!”

### Example Interaction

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

## 3. Corrective RAG System

First, make we start by understanding di difference between RAG Tool and Pre-emptive Context Load

![RAG vs Context Loading](../../../translated_images/pcm/rag-vs-context.9eae588520c00921.webp)

### Retrieval-Augmented Generation (RAG)

RAG dey combine retrieval system with generative model. When person ask question, di retrieval system dey collect relevant documents or data from outside source, and dem dey use dis information to add to di input for di generative model. Dis dey help di model give answers wey more correct and match di context.

For RAG system, di agent dey collect relevant information from knowledge base and use am to give correct answers or take actions.

### Corrective RAG Method

Corrective RAG method focus on using RAG techniques to correct errors and make AI agents more correct. Dis involve:

1. **Prompting Technique**: Use special prompts to guide di agent as e dey find relevant information.
2. **Tool**: Use algorithms and methods wey let di agent check whether di information wey e find dey relevant and give correct answers.
3. **Evaluation**: Keep checking how di agent dey perform and make changes to improve how correct and efficient e be.

#### Example: Corrective RAG for Search Agent

Think about search agent wey dey collect information from di web to answer user questions. Corrective RAG method fit involve:

1. **Prompting Technique**: Make search questions based on wetin di user enter.
2. **Tool**: Use natural language processing and machine learning algorithms to rank and filter search results.
3. **Evaluation**: Check user feedback to find and correct mistakes for di information wey di agent find.

### Corrective RAG for Travel Agent

Corrective RAG (Retrieval-Augmented Generation) dey improve how AI fit find and generate information while e dey correct any mistakes. Make we see how Travel Agent fit use Corrective RAG method to give travel recommendations wey more correct and relevant.

Dis involve:

- **Prompting Technique:** Use special prompts to guide di agent as e dey find relevant information.
- **Tool:** Use algorithms and methods wey let di agent check whether di information wey e find dey relevant and give correct answers.
- **Evaluation:** Keep checking how di agent dey perform and make changes to improve how correct and efficient e be.

#### Steps to Use Corrective RAG for Travel Agent

1. **First Interaction with User**
   - Travel Agent dey collect first preferences from di user, like destination, travel dates, budget, and wetin dem like.
   - Example:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Find Information**
   - Travel Agent dey find information about flights, places to stay, attractions, and restaurants based on wetin di user like.
   - Example:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Make First Recommendations**
   - Travel Agent dey use di information wey e find to make personal trip plan.
   - Example:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Collect Feedback from User**
   - Travel Agent dey ask di user wetin dem think about di first recommendations.
   - Example:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Corrective RAG Process**
   - **Prompting Technique**: Travel Agent dey make new search questions based on user feedback.
     - Example:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tool**: Travel Agent dey use algorithms to rank and filter new search results, and give more importance to wetin match di user feedback.
     - Example:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluation**: Travel Agent dey check how relevant and correct its recommendations be by analyzing user feedback and making changes wey need to happen.
     - Example:

       ```python
       def adjust_preferences(preferences, feedback):
           if "liked" in feedback:
               preferences["favorites"] = feedback["liked"]
           if "disliked" in feedback:
               preferences["avoid"] = feedback["disliked"]
           return preferences

       preferences = adjust_preferences(preferences, feedback)
       ```

#### Practical Example

Na dis simplified Python code example show how to use Corrective RAG method for Travel Agent:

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

### Load Context Bifo Time

Load Context Bifo Time mean say dem load context wey get to do with am or background information enter model before dem process query. Dis mean say model get access to dis information from di start, wey fit help am generate response wey get more information, without need to go find extra data during di process.

Na simplified example of how load context bifo time fit look for travel agent application for Python be dis:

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

#### Explanation

1. **Initialization (`__init__` method)**: Di `TravelAgent` class load dictionary wey get information about popular places like Paris, Tokyo, New York, and Sydney bifo time. Dis dictionary get details like country, currency, language, and main places to visit for each place.

2. **Getting Information (`get_destination_info` method)**: When user ask question about one particular place, di `get_destination_info` method go get di information wey matter from di context dictionary wey dem load bifo time.

When dem load di context bifo time, di travel agent application fit quickly answer user questions without needing to get dis information from outside source as e dey happen. Dis go make di application work better and respond quick.

### Start Plan with Goal Before You Iterate

To start plan with goal mean say you begin with clear objective or result wey you wan achieve for mind. When you define dis goal from di start, model fit use am as guide throughout di iterative process. Dis help make sure say each iteration dey move closer to di result wey person want, so di process go work better and focus well.

Na example of how you fit start travel plan with goal before you iterate am for travel agent wey use Python be dis:

### Scenario

One travel agent wan plan special holiday for client. Di goal na to make travel itinerary wey go give di client maximum satisfaction based on wetin dem like and their budget.

### Steps

1. Define wetin di client like and their budget.
2. Start di first plan based on wetin dem like.
3. Iterate to improve di plan, so e go give di client maximum satisfaction.

#### Python Code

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

#### Code Explanation

1. **Initialization (`__init__` method)**: Di `TravelAgent` class start with list of places wey dem fit choose from, and each one get things like name, cost, and kind of activity.

2. **Starting di Plan (`bootstrap_plan` method)**: Dis method make first travel plan based on wetin di client like and their budget. E dey go through di list of places and add dem to di plan if dem match wetin di client like and dem fit inside di budget.

3. **Matching Wetin Person Like (`match_preferences` method)**: Dis method check whether one place match wetin di client like.

4. **Iterating di Plan (`iterate_plan` method)**: Dis method dey improve di first plan by trying to replace each place for di plan with better one, while e dey consider wetin di client like and budget limit.

5. **Calculating Cost (`calculate_cost` method)**: Dis method calculate total cost of di plan wey dey now, including any new place wey dem fit add.

#### Example Usage

- **First Plan**: Di travel agent make first plan based on wetin di client like, wey include sightseeing, and budget of $2000.
- **Plan Wey Dem Improve**: Di travel agent iterate di plan, so e go match wetin di client like and their budget.

When di travel agent start di plan with clear goal (for example, to give client maximum satisfaction) and iterate to improve am, e fit make special and well-optimized travel itinerary for di client. Dis way make sure say di travel plan match wetin di client like and their budget from di start, and e improve every time dem iterate am.

### Use LLM to Re-rank and Give Score

Dem fit use Large Language Models (LLMs) to re-rank and give score by checking how relevant and good documents wey dem retrieve or responses wey dem generate be. Na so e dey work:

**Retrieval:** Di first retrieval step go get some documents or responses wey dem fit choose from, based on di query.

**Re-ranking:** Di LLM go check di options and re-rank dem based on how relevant and good dem be. Dis step make sure say di most relevant and best information show first.

**Scoring:** Di LLM go give each option score wey show how relevant and good e be. Dis go help choose di best response or document for di user.

When di system use LLMs to re-rank and give score, e fit provide more correct information wey get to do with di context, and improve di user experience as a whole.

Na example of how travel agent fit use Large Language Model (LLM) to re-rank and give score to travel places based on wetin user like, with Python:

#### Scenario - Travel Based on Wetin Person Like

One travel agent wan recommend di best travel places to client based on wetin dem like. Di LLM go help re-rank and give score to di places to make sure say di options wey match well pass show.

#### Steps:

1. Gather wetin user like.
2. Get list of travel places wey dem fit choose from.
3. Use LLM to re-rank and give score to di places based on wetin user like.

Na so you fit update di example before to use Azure OpenAI Services:

#### Wetin You Need

1. You need Azure subscription.
2. Create Azure OpenAI resource and get your API key.

#### Example Python Code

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

#### Code Explanation - Preference Booker

1. **Initialization**: Di `TravelAgent` class start with list of travel places wey dem fit choose from, and each one get things like name and description.

2. **Getting Recommendations (`get_recommendations` method)**: Dis method make prompt for Azure OpenAI service based on wetin user like, and send HTTP POST request to Azure OpenAI API to get places wey dem don re-rank and give score.

3. **Making Prompt (`generate_prompt` method)**: Dis method put prompt together for Azure OpenAI, including wetin user like and list of places. Di prompt guide model to re-rank and give score to di places based on wetin dem provide.

4. **API Call**: Dem use di `requests` library to send HTTP POST request to Azure OpenAI API endpoint. Di response get di places wey dem don re-rank and give score.

5. **Example Usage**: Di travel agent gather wetin user like (for example, interest in sightseeing and different cultures) and use Azure OpenAI service to get recommendations for travel places wey dem don re-rank and give score.

Make sure say you replace `your_azure_openai_api_key` with your real Azure OpenAI API key and `https://your-endpoint.com/...` with di real endpoint URL of your Azure OpenAI deployment.

When di travel agent use LLM to re-rank and give score, e fit give clients travel recommendations wey match dem better and more, and improve their experience as a whole.

### RAG: Prompting Technique or Tool

Retrieval-Augmented Generation (RAG) fit be both prompting technique and tool when dem dey develop AI agents. When you understand di difference between di two, e fit help you use RAG better for your projects.

#### RAG as Prompting Technique

**Wetin be am?**

- As prompting technique, RAG mean say dem dey form special queries or prompts to guide how dem go find information wey matter from large collection of documents or database. Dem go then use dis information to generate responses or actions.

**How e dey work:**

1. **Form Prompts**: Create prompts or queries wey get clear structure based on di task or wetin user enter.
2. **Find Information**: Use di prompts to search for data wey matter from knowledge base or dataset wey dey already.
3. **Generate Response**: Join di information wey dem find with generative AI models to make complete and clear response.

**Example for Travel Agent**:

- Wetin User Enter: "I wan visit museums for Paris."
- Prompt: "Find top museums for Paris."
- Information Wey Dem Find: Details about Louvre Museum, Musée d'Orsay, etc.
- Response Wey Dem Generate: "Na some of di top museums for Paris be dis: Louvre Museum, Musée d'Orsay, and Centre Pompidou."

#### RAG as Tool

**Wetin be am?**

- As tool, RAG na system wey join different parts together and automate how dem dey find information and generate response, so e dey easier for developers to make complex AI features without manually creating prompt for every query.

**How e dey work:**

1. **Integration**: Put RAG inside di AI agent structure, so e fit automatically handle how dem dey find information and generate response.
2. **Automation**: Di tool handle di whole process, from when user send input reach when dem generate di final response, without need for special prompt for every step.
3. **Efficiency**: E make di agent perform better by making di process of finding information and generating response more simple, so e fit respond quicker and more correctly.

**Example for Travel Agent**:

- Wetin User Enter: "I wan visit museums for Paris."
- RAG Tool: E automatically find information about museums and generate response.
- Response Wey Dem Generate: "Na some of di top museums for Paris be dis: Louvre Museum, Musée d'Orsay, and Centre Pompidou."

### Comparison

| Aspect                 | Prompting Technique                                        | Tool                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual vs Automatic**| Person dey make prompt manually for every query.               | Process wey automatically find information and generate response.       |
| **Control**            | E give more control over how dem dey find information.             | E make finding information and generating response simple and automatic.|
| **Flexibility**        | E allow customized prompts for special needs.      | E work better for large-scale implementations.       |
| **Complexity**         | Person need to make and adjust prompts.                  | E easier to add inside AI agent structure. |

### Examples for Real Use

**Example of Prompting Technique:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Example of Tool:**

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

### Checking Relevance

Checking relevance na important part of how AI agent perform. E make sure say information wey di agent find and generate dey suitable, correct, and useful to user. Make we see how to check relevance for AI agents, including examples and techniques wey person fit use.

#### Main Ideas for Checking Relevance

1. **Understanding Context**:
   - Di agent need to understand context of user query so e fit find and generate information wey matter.
   - Example: If user ask for "best restaurants for Paris," di agent suppose consider wetin user like, like food type and budget.

2. **Correctness**:
   - Di information wey di agent provide suppose correct as fact and up to date.
   - Example: Recommend restaurants wey dey open now and get good reviews instead of options wey don old or close.

3. **Wetin User Really Want**:
   - Di agent suppose understand wetin user really want from di query so e fit provide information wey matter pass.
   - Example: If user ask for "cheap hotels," di agent suppose put affordable options first.

4. **Feedback Loop**:
   - To continue collect and check feedback from users go help di agent improve how e dey check relevance.
   - Example: Add user ratings and feedback about recommendations wey dem give before to improve future responses.

#### Techniques to Check Relevance for Real Use

1. **Relevance Score**:
   - Give every item wey dem find relevance score based on how well e match user query and wetin user like.
   - Example:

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

2. **Filtering and Ranking**:
   - Remove items wey no matter and rank di ones wey remain based on their relevance scores.
   - Example:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Natural Language Processing (NLP)**:
   - Use NLP techniques to understand user query and find information wey matter.
   - Example:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Add User Feedback**:
   - Gather feedback from users about recommendations wey dem provide and use am to adjust how dem go check relevance for future.
   - Example:

     ```python
     def adjust_based_on_feedback(feedback, items):
         for item in items:
             if item['name'] in feedback['liked']:
                 item['relevance'] += 1
             if item['name'] in feedback['disliked']:
                 item['relevance'] -= 1
         return items
     ```

#### Example: Checking Relevance for Travel Agent

Na practical example of how Travel Agent fit check whether travel recommendations make sense be dis:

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

### Search Based on Wetin Person Want

To search based on wetin person want mean say you understand and interpret di reason or goal behind user query, so you fit find and generate information wey matter and useful pass. Dis way no stop for matching keywords only; e focus on understanding wetin user really need and di context.

#### Main Ideas for Searching Based on Wetin Person Want

1. **Understanding Wetin User Want**:
   - User intent fit divide into three main kinds: informational, navigational, and transactional.
     - **Informational Intent**: User dey look for information about topic (for example, "Which museums dey best for Paris?").
     - **Navigational Intent**: User wan go to one particular website or page (for example, "Louvre Museum official website").
     - **Transactional Intent**: User wan do transaction, like book flight or buy something (for example, "Book flight go Paris").

2. **Understanding Context**:
   - To check context of user query go help identify wetin dem want correctly. Dis include thinking about wetin don happen before, wetin user like, and di special details for di query wey dem ask now.

3. **Natural Language Processing (NLP)**:
   - Dem dey use NLP techniques to understand and interpret queries wey users write for everyday language. Dis include things like identifying entities, sentiment analysis, and query parsing.

4. **Personalization**:
   - To personalize search results based on user history, wetin dem like, and feedback go make di information wey dem find more relevant.

#### Practical Example: Search Based on Wetin Person Want for Travel Agent

Make we use Travel Agent as example to see how dem fit set up search based on wetin person want.

1. **Kolekting Wetin User Prefer**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Undastanding Wetin User Wan**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Sabi Wetin Dey Happen Around**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Searsh and Make Result Fit User**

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

5. **Example How to Use Am**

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

## 4. Generate Code as Tool

Agents wey dey generate code dey use AI models to write and run code, solve hard problems and automate work.

### Agents Wey Dey Generate Code

Agents wey dey generate code dey use generative AI models to write and run code. These agents fit solve hard problems, automate work, and give useful insights by generating and running code for different programming languages.

#### How to Use Am for Real Work

1. **Automatic Code Generation**: Generate small pieces of code for special work, like data analysis, web scraping, or machine learning.
2. **SQL as RAG**: Use SQL queries to collect and change data from databases.
3. **Problem Solving**: Create and run code to solve special problems, like making algorithms work better or analyzing data.

#### Example: Agent Wey Dey Generate Code for Data Analysis

Imagine say you dey design agent wey dey generate code. Na so e fit work:

1. **Work**: Analyze one dataset to find trends and patterns.
2. **Steps**:
   - Load the dataset enter data analysis tool.
   - Generate SQL queries to filter and group the data.
   - Run the queries and collect the results.
   - Use the results to generate visualizations and insights.
3. **Wetin E Need**: Access to the dataset, data analysis tools, and SQL abilities.
4. **Experience**: Use results from past analysis to make future analyses more accurate and relevant.

### Example: Agent Wey Dey Generate Code for Travel Agent

For this example, we go design one agent wey dey generate code, Travel Agent, to help users plan their travel by generating and running code. This agent fit handle work like finding travel options, filtering results, and putting travel plan together using generative AI.

#### Overview of the Agent Wey Dey Generate Code

1. **Kolekting Wetin User Prefer**: E dey collect wetin user enter, like where dem wan go, travel dates, budget, and wetin dem like.
2. **Generating Code to Collect Data**: E dey generate small pieces of code to collect data about flights, hotels, and places to visit.
3. **Running the Code Wey E Generate**: E dey run the code wey e generate to collect live information.
4. **Generating Travel Plan**: E dey put the data wey e collect together as travel plan wey fit the user.
5. **Adjusting Based on Feedback**: E dey receive feedback from user and generate code again if e need to make the results better.

#### How to Build Am Step by Step

1. **Kolekting Wetin User Prefer**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generating Code to Collect Data**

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

3. **Running the Code Wey E Generate**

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

4. **Generating Travel Plan**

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

5. **Adjusting Based on Feedback**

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

### Using Awareness of the Environment and Reasoning

Using the table schema fit really improve the query generation process by using awareness of the environment and reasoning.

Na so you fit do am:

1. **Undastanding the Schema**: The system go understand the table schema and use this information to guide the query generation.
2. **Adjusting Based on Feedback**: The system go adjust wetin user prefer based on feedback and reason about which fields for the schema need update.
3. **Generating and Running Queries**: The system go generate and run queries to collect updated flight and hotel data based on the new preferences.

Na one updated Python code example wey get these ideas inside:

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

#### Explanation - Booking Based on Feedback

1. **Schema Awareness**: The `schema` dictionary dey show how to adjust preferences based on feedback. E get fields like `favorites` and `avoid`, with the adjustments wey match dem.
2. **Adjusting Preferences (`adjust_based_on_feedback` method)**: This method dey adjust preferences based on user feedback and the schema.
3. **Adjustments Based on the Environment (`adjust_based_on_environment` method)**: This method dey change the adjustments to fit the schema and feedback.
4. **Generating and Running Queries**: The system dey generate code to collect updated flight and hotel data based on the adjusted preferences, and e dey simulate how to run these queries.
5. **Generating Travel Plan**: The system dey create updated travel plan based on the new flight, hotel, and place-to-visit data.

If the system sabi the environment and dey reason based on the schema, e fit generate queries wey accurate and relevant pass, wey go lead to better travel recommendations and experience wey fit each user well.

### Using SQL as Retrieval-Augmented Generation (RAG) Method

SQL (Structured Query Language) na powerful tool to work with databases. When dem use am as part of Retrieval-Augmented Generation (RAG) method, SQL fit collect relevant data from databases to help generate answers or actions for AI agents. Make we see how dem fit use SQL as RAG method for Travel Agent.

#### Main Ideas

1. **Working with Database**:
   - Dem dey use SQL to ask database for information, collect relevant details, and change data.
   - Example: Collecting flight details, hotel information, and places to visit from travel database.

2. **Joining Am with RAG**:
   - Dem dey generate SQL queries based on wetin user enter and wetin e prefer.
   - Dem go then use the data wey dem collect to generate recommendations or actions wey fit the user.

3. **Generating Queries as Things Change**:
   - The AI agent dey generate SQL queries wey fit change based on the situation and wetin user need.
   - Example: Adjusting SQL queries to filter results based on budget, dates, and wetin user like.

#### How Dem Fit Use Am

- **Automatic Code Generation**: Generate small pieces of code for special work.
- **SQL as RAG**: Use SQL queries to change data.
- **Problem Solving**: Create and run code to solve problems.

**Example**:
One data analysis agent:

1. **Work**: Analyze dataset to find trends.
2. **Steps**:
   - Load the dataset.
   - Generate SQL queries to filter data.
   - Run queries and collect results.
   - Generate visualizations and insights.
3. **Resources**: Access to dataset, SQL abilities.
4. **Experience**: Use past results to make future analyses better.

#### Practical Example: Using SQL for Travel Agent

1. **Kolekting Wetin User Prefer**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generating SQL Queries**

   ```python
   def generate_sql_query(table, preferences):
       query = f"SELECT * FROM {table} WHERE "
       conditions = []
       for key, value in preferences.items():
           conditions.append(f"{key}='{value}'")
       query += " AND ".join(conditions)
       return query
   ```

3. **Running SQL Queries**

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

4. **Generating Recommendations**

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

#### Example SQL Queries

1. **Flight Query**

   ```sql
   SELECT * FROM flights WHERE destination='Paris' AND dates='2025-04-01 to 2025-04-10' AND budget='moderate';
   ```

2. **Hotel Query**

   ```sql
   SELECT * FROM hotels WHERE destination='Paris' AND budget='moderate';
   ```

3. **Place-to-Visit Query**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

If AI agents like Travel Agent use SQL as part of Retrieval-Augmented Generation (RAG) method, dem fit collect and use relevant data as things change to give accurate recommendations wey fit the user.

### Example of Metacognition

So, to show one way to build metacognition, make we create simple agent wey *dey think about how e dey make decisions* as e dey solve problem. For this example, we go build system wey agent dey try choose the best hotel, but then e dey check its own reasoning and change its plan when e make mistakes or choose something wey no too good.

We go act this out with basic example where agent dey choose hotels based on price and quality together, but e go "think back" about its decisions and adjust based on that.

#### How This Dey Show Metacognition:

1. **First Decision**: The agent go choose the cheapest hotel, without understanding how quality go affect am.
2. **Thinking Back and Checking**: After the first choice, the agent go check whether the hotel na "bad" choice by using user feedback. If e find say the hotel quality too low, e go think about its reasoning.
3. **Changing Strategy**: The agent go change its strategy based on wetin e think back about; e go switch from "cheapest" to "highest_quality", so e go improve how e dey make decisions for future tries.

Na example be this:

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

#### Agents' Metacognition Ability

The important thing here na the agent ability to:
- Check its past choices and how e dey make decisions.
- Change its strategy based on wetin e think back about, wey mean say na metacognition dey work.

This na simple kind of metacognition where the system fit change how e dey reason based on feedback from inside.

### Conclusion

Metacognition na powerful tool wey fit improve the ability of AI agents well-well. If you add metacognition processes, you fit design agents wey sabi more, fit adjust, and dey work well. Use the extra resources to learn more about the interesting world of metacognition for AI agents.

### You Get More Questions About the Metacognition Design Pattern?

Join the [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, join office hours, and get answers to your AI Agents questions.

## Lesson Before This One

[Multi-Agent Design Pattern](../08-multi-agent/README.md)

## Lesson Wey Come Next

[AI Agents in Production](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->