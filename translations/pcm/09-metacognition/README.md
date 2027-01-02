[![Design wey get plenty agents](../../../translated_images/pcm/lesson-9-thumbnail.38059e8af1a5b71d.webp)](https://youtu.be/His9R6gw6Ec?si=3_RMb8VprNvdLRhX)

> _(Click di image wey dey up to watch video of dis lesson)_
# Metacognition for AI Agents

## Introduction

Di [Python notebook](./code_samples/09-python-agent-framework.ipynb) dey run for Foundry project wit your CLI sign-in. Follow di [course setup](../00-course-setup/README.md#verify-your-setup); you no need di API key wey dem show for separate example down for notebook.

Welcome to di lesson about metacognition for AI agents! Dem design dis chapter for beginners wey wan know how AI agents fit think about how dem dey think. By di time you finish dis lesson, you go understand important ideas and get practical examples wey you fit use for AI agent design.

## Wetin You Go Learn

After you finish dis lesson, you go fit:

1. Understand wetin reasoning loops mean for agent definitions.
2. Use planning and evaluation methods to help agents correct demself.
3. Create your own agents wey fit change code to do tasks.

## Introduction to Metacognition

Metacognition na higher-level thinking process wey involve thinking about how person dey think. For AI agents, e mean say dem fit check and adjust wetin dem dey do based on self-awareness and wetin dem don experience before. Metacognition, or “thinking about thinking,” na important idea for how dem dey build agentic AI systems. E mean say AI systems sabi wetin dey happen inside dem, and fit monitor, control, and adjust how dem dey behave. E be like when we read di room or look problem. Dis self-awareness fit help AI systems make better decisions, notice mistakes, and improve how dem dey perform as time dey go—again e connect to di Turing test and debate about whether AI go take over.

For agentic AI systems, metacognition fit help solve some challenges, like:
- Transparency: Make sure say AI systems fit explain how dem reason and di decisions wey dem make.
- Reasoning: Improve how AI systems fit bring information together and make correct decisions.
- Adaptation: Allow AI systems adjust to new environments and conditions wey dey change.
- Perception: Improve how correctly AI systems dey recognize and understand data from their environment.

### Wetin Be Metacognition?

Metacognition, or “thinking about thinking,” na higher-level thinking process wey involve self-awareness and controlling how person dey think. For AI, metacognition dey give agents power to check and adjust their plans and actions, so dem fit solve problems and make decisions better. When you understand metacognition, you fit design AI agents wey no just get more sense, but fit adapt and work better too. For true metacognition, you go see AI dey reason clearly about how e dey reason.

Example: “I put cheaper flights first because… I fit dey miss direct flights, make I check again.”.
Keeping track of how or why e choose one particular route.
- Noticing say e make mistakes because e depend too much on wetin user like last time, so e change how e dey make decisions, no be only di final recommendation.
- Finding patterns like, “Anytime I see user mention ‘too crowded,’ I no suppose only remove some attractions; I suppose also think about whether my way of choosing ‘top attractions’ get problem if I always rank dem by popularity.”

### Why Metacognition Important for AI Agents

Metacognition get important role for AI agent design for plenty reasons:

![Why Metacognition Important](../../../translated_images/pcm/importance-of-metacognition.b381afe9aae352f7.webp)

- Self-Reflection: Agents fit check how dem perform and find areas wey dem need improve.
- Adaptability: Agents fit change their plans based on wetin dem experience before and environments wey dey change.
- Error Correction: Agents fit find and correct mistakes by demself, so di results go more correct.
- Resource Management: Agents fit use resources like time and computing power better by planning and checking their actions.

## Parts of AI Agent

Before we enter metacognitive processes, e important make we understand di basic parts of AI agent. AI agent normally get:

- Persona: Di agent personality and characteristics, wey dey determine how e dey interact wit users.
- Tools: Di abilities and functions wey di agent fit perform.
- Skills: Di knowledge and expertise wey di agent get.

All dis parts dey work together to create one “expertise unit” wey fit do specific tasks.

**Example**:
Think about travel agent services wey no just plan your holiday, but also change their route based on real-time data and wetin dem learn from customers’ journeys before.

### Example: Metacognition for Travel Agent Service

Imagine say you dey design AI-powered travel agent service. Dis agent, “Travel Agent,” dey help users plan their holidays. To add metacognition, Travel Agents need to check and adjust wetin dem dey do based on self-awareness and wetin dem experience before. Na so metacognition fit help:

#### Current Task

Di current task na to help user plan trip go Paris.

#### Steps to Finish Di Task

1. **Collect Wetin User Like**: Ask user about their travel dates, budget, interests (for example, museums, food, shopping), and any special requirements.
2. **Find Information**: Search for flight options, places to stay, attractions, and restaurants wey match wetin user like.
3. **Make Recommendations**: Give user itinerary wey match their needs, wit flight details, hotel reservations, and activities wey you suggest.
4. **Adjust Based on Feedback**: Ask user wetin dem think about di recommendations and make necessary changes.

#### Resources Wey You Need

- Access to flight and hotel booking databases.
- Information about attractions and restaurants for Paris.
- Feedback data from users after previous interactions.

#### Experience and Self-Reflection

Travel Agent dey use metacognition to check how e perform and learn from wetin happen before. For example:

1. **Check User Feedback**: Travel Agent dey review user feedback to find out which recommendations dem like and which ones dem no like. E dey adjust future suggestions based on dat.
2. **Ability to Adapt**: If user don mention before say e no like crowded places, Travel Agent go avoid suggesting popular tourist spots during busy hours next time.
3. **Correct Mistakes**: If Travel Agent make mistake for booking before, like suggesting hotel wey don full, e go learn to check availability better before e make recommendations.

#### Practical Example for Developers

Na simplified example be dis of how Travel Agents code fit look when dem add metacognition:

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

- **Self-Reflection**: Agents fit analyze how dem perform and find areas wey dem need improve.
- **Ability to Adapt**: Agents fit change their plans based on feedback and conditions wey dey change.
- **Correct Mistakes**: Agents fit find and correct mistakes by demself.
- **Resource Management**: Agents fit use resources like time and computing power better.

When you add metacognition, Travel Agent fit give travel recommendations wey match user better and dey more correct, so di whole user experience go better.

---

## 2. Planning for Agents

Planning na important part of how AI agents dey behave. E involve outlining di steps wey person need to take to reach one goal, while thinking about di current situation, resources, and possible problems.

### Parts of Planning

- **Current Task**: Explain di task clearly.
- **Steps to Finish Di Task**: Break di task into small steps wey person fit manage.
- **Resources Wey You Need**: Find di resources wey you need.
- **Experience**: Use wetin happen before to guide planning.

**Example**:
Na di steps be dis wey Travel Agent need to take to help user plan their trip well:

### Steps for Travel Agent

1. **Collect Wetin User Like**
   - Ask user for details about their travel dates, budget, interests, and any special requirements.
   - Examples: “When you dey plan to travel?” “Wetin be your budget range?” “Wetin you like to do when you dey holiday?”

2. **Find Information**
   - Search for travel options wey match wetin user like.
   - **Flights**: Find available flights wey dey within user budget and preferred travel dates.
   - **Places to Stay**: Find hotels or rental properties wey match wetin user like for location, price, and facilities.
   - **Attractions and Restaurants**: Find popular attractions, activities, and places to eat wey match wetin user like.

3. **Make Recommendations**
   - Put di information wey you find together into itinerary wey match user.
   - Give details like flight options, hotel reservations, and activities wey you suggest, and make sure say di recommendations match wetin user like.

4. **Show User Di Itinerary**
   - Share di itinerary wey you propose wit user make dem review am.
   - Example: “Na dis be itinerary wey I suggest for your trip go Paris. E get flight details, hotel bookings, and list of activities and restaurants wey I recommend. Tell me wetin you think!"

5. **Collect Feedback**
   - Ask user wetin dem think about di itinerary wey you propose.
   - Examples: “You like di flight options?” “Di hotel go meet wetin you need?” “You wan add or remove any activities?”

6. **Adjust Based on Feedback**
   - Change di itinerary based on wetin user talk.
   - Make necessary changes to flight, accommodation, and activity recommendations so dem go match wetin user like better.

7. **Final Confirmation**
   - Show di updated itinerary to user make dem confirm am finally.
   - Example: “I don make di changes based on your feedback. Na di updated itinerary be dis. Everything look okay to you?”

8. **Book and Confirm Reservations**
   - After user approve di itinerary, go ahead book flights, places to stay, and any activities wey dem plan before.
   - Send confirmation details give user.

9. **Give Support as Time Dey Go**
   - Remain ready to help user wit any changes or extra requests before and during their trip.
   - Example: “If you need any more help during your trip, feel free to contact me anytime!"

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

RAG dey combine retrieval system wit generative model. When person make query, di retrieval system dey collect relevant documents or data from outside source, and dem dey use di information wey dem collect to add to di generative model input. Dis dey help di model produce answers wey dey more correct and match di context better.

For RAG system, di agent dey collect relevant information from knowledge base and use am to produce correct answers or actions.

### Corrective RAG Method

Corrective RAG method focus on using RAG techniques to correct mistakes and improve how correct AI agents dey. Dis involve:

1. **Prompting Technique**: Use specific prompts to guide di agent as e dey collect relevant information.
2. **Tool**: Use algorithms and methods wey enable di agent check whether di information wey e collect dey relevant and produce correct answers.
3. **Evaluation**: Keep checking how di agent dey perform and make changes to improve how correct and efficient e dey.

#### Example: Corrective RAG for Search Agent

Think about search agent wey dey collect information from web to answer user questions. Corrective RAG method fit involve:

1. **Prompting Technique**: Make search queries based on wetin user enter.
2. **Tool**: Use natural language processing and machine learning algorithms to rank and filter search results.
3. **Evaluation**: Analyze user feedback to find and correct any wrong information wey dem collect.

### Corrective RAG for Travel Agent

Corrective RAG (Retrieval-Augmented Generation) dey improve how AI fit collect and generate information while e dey correct any wrong information. Make we see how Travel Agent fit use Corrective RAG method to give travel recommendations wey dey more correct and relevant.

Dis involve:

- **Prompting Technique:** Use specific prompts to guide di agent as e dey collect relevant information.
- **Tool:** Use algorithms and methods wey enable di agent check whether di information wey e collect dey relevant and produce correct answers.
- **Evaluation:** Keep checking how di agent dey perform and make changes to improve how correct and efficient e dey.

#### Steps to Use Corrective RAG for Travel Agent

1. **First Interaction Wit User**
   - Travel Agent dey collect wetin user want at first, like destination, travel dates, budget, and interests.
   - Example:

     ```python
     preferences = {
         "destination": "Paris",
         "dates": "2025-04-01 to 2025-04-10",
         "budget": "moderate",
         "interests": ["museums", "cuisine"]
     }
     ```

2. **Collect Information**
   - Travel Agent dey collect information about flights, places to stay, attractions, and restaurants based on wetin user like.
   - Example:

     ```python
     flights = search_flights(preferences)
     hotels = search_hotels(preferences)
     attractions = search_attractions(preferences)
     ```

3. **Make First Recommendations**
   - Travel Agent dey use di information wey e collect to make itinerary wey match user.
   - Example:

     ```python
     itinerary = create_itinerary(flights, hotels, attractions)
     print("Suggested Itinerary:", itinerary)
     ```

4. **Collect User Feedback**
   - Travel Agent dey ask user wetin dem think about di first recommendations.
   - Example:

     ```python
     feedback = {
         "liked": ["Louvre Museum"],
         "disliked": ["Eiffel Tower (too crowded)"]
     }
     ```

5. **Corrective RAG Process**
   - **Prompting Technique**: Travel Agent dey make new search queries based on wetin user talk for feedback.
     - Example:

       ```python
       if "disliked" in feedback:
           preferences["avoid"] = feedback["disliked"]
       ```

   - **Tool**: Travel Agent dey use algorithms to rank and filter new search results, and e dey give more weight to wetin user feedback show dey relevant.
     - Example:

       ```python
       new_attractions = search_attractions(preferences)
       new_itinerary = create_itinerary(flights, hotels, new_attractions)
       print("Updated Itinerary:", new_itinerary)
       ```

   - **Evaluation**: Travel Agent dey check again and again whether its recommendations dey relevant and correct by analyzing user feedback and making necessary changes.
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

Na simplified Python code example be dis wey dey use Corrective RAG method for Travel Agent:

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

### Pre-emptive Context Load

Pre-emptive Context Load na when you load context wey relate or background information enter di model before e process query. Dis mean say di model get access to dis information from di beginning, wey fit help am give better-informed answers without needing to retrieve extra data as e dey work.

Na simple example of wetin pre-emptive context load fit look like for travel agent application wey use Python:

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

1. **Initialization (`__init__` method)**: Di `TravelAgent` class dey preload dictionary wey get information about popular destinations like Paris, Tokyo, New York, and Sydney. Di dictionary get details like country, currency, language, and main places to visit for each destination.

2. **Retrieving Information (`get_destination_info` method)**: Wen user ask about one particular destination, di `get_destination_info` method dey fetch di information wey relate from di context dictionary wey don preload.

When you preload di context, di travel agent application fit quickly answer user questions without needing to retrieve dis information from outside source as e dey happen. Dis one make di application dey work better and respond faster.

### Start di Plan With Goal Before You Begin to Iterate

To start plan with goal mean say you begin with clear objective or outcome wey you wan reach. When you define dis goal from di start, di model fit use am as guide throughout di process of making changes again and again. Dis one help make sure say each iteration dey move closer to di result wey you want, so di process go dey more effective and focused.

Na example of how you fit start travel plan with goal before making changes again and again for travel agent wey use Python:

### Scenario

One travel agent wan plan special holiday for client. Di goal na to create travel itinerary wey go make di client happy pass, based on wetin dem like and their budget.

### Steps

1. Define wetin di client like and their budget.
2. Start di first plan based on wetin dem like.
3. Make changes to di plan to improve am and make di client happy pass.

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

1. **Initialization (`__init__` method)**: Di `TravelAgent` class dey start with list of possible destinations, and each one get attributes like name, cost, and kind of activity.

2. **Starting di Plan (`bootstrap_plan` method)**: Dis method dey create first travel plan based on wetin di client like and their budget. E dey go through di list of destinations and add dem to di plan if dem match wetin di client like and fit inside di budget.

3. **Matching Preferences (`match_preferences` method)**: Dis method dey check whether destination match wetin di client like.

4. **Making Changes to di Plan (`iterate_plan` method)**: Dis method dey improve di first plan by trying to replace each destination inside di plan with better match, while e dey consider wetin di client like and di budget limits.

5. **Calculating Cost (`calculate_cost` method)**: Dis method dey calculate total cost of di current plan, including possible new destination.

#### Example Usage

- **First Plan**: Di travel agent dey create first plan based on di client liking to visit places and budget of $2000.
- **Improved Plan**: Di travel agent dey change di plan to fit wetin di client like and their budget better.

When you start di plan with clear goal (for example, to make di client happy pass) and make changes to improve am, di travel agent fit create travel itinerary wey suit di client and dey well planned. Dis approach dey make sure say di travel plan match wetin di client like and their budget from di beginning, and e dey improve with each change.

### Using LLM to Re-rank and Score

Large Language Models (LLMs) fit help re-rank and score retrieved documents or generated answers by checking how relevant and good dem be. Na so e dey work:

**Retrieval:** Di first retrieval step dey fetch some possible documents or answers based on di query.

**Re-ranking:** Di LLM dey check these options and rank dem again based on how relevant and good dem be. Dis step dey make sure say di most relevant and best-quality information show first.

**Scoring:** Di LLM dey give each option score wey show how relevant and good e be. Dis one dey help choose di best answer or document for di user.

When system use LLMs to re-rank and score, e fit give more accurate information wey relate to di context better, and improve di whole user experience.

Na example of how travel agent fit use Large Language Model (LLM) to re-rank and score travel destinations based on wetin user like, with Python:

#### Scenario - Travel Based on Preferences

One travel agent wan recommend di best travel destinations to client based on wetin dem like. Di LLM go help rank and score di destinations again to make sure say di options wey relate pass come first.

#### Steps:

1. Gather wetin user like.
2. Get list of possible travel destinations.
3. Use di LLM to re-rank and score di destinations based on wetin user like.

Na how you fit update di example wey come before to use Azure OpenAI Services:

#### Requirements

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

1. **Initialization**: Di `TravelAgent` class dey start with list of possible travel destinations, and each one get attributes like name and description.

2. **Getting Recommendations (`get_recommendations` method)**: Dis method dey create prompt for di Azure OpenAI service based on wetin user like, then e dey send HTTP POST request to Azure OpenAI API to get destinations wey don rank and score again.

3. **Creating Prompt (`generate_prompt` method)**: Dis method dey build prompt for Azure OpenAI, including wetin user like and di list of destinations. Di prompt dey guide di model to re-rank and score di destinations based on di preferences wey dem provide.

4. **API Call**: Di `requests` library dey help send HTTP POST request to Azure OpenAI API endpoint. Di response get destinations wey don rank and score again.

5. **Example Usage**: Di travel agent dey gather wetin user like (for example, interest to visit places and different cultures) and e dey use Azure OpenAI service to get travel destination recommendations wey don rank and score again.

Make sure say you replace `your_azure_openai_api_key` with your real Azure OpenAI API key and `https://your-endpoint.com/...` with di real endpoint URL of your Azure OpenAI deployment.

When travel agent use LLM to re-rank and score, e fit give clients travel recommendations wey suit dem personally and relate to dem better, and make their whole experience better.

### RAG: Prompting Technique or Tool

Retrieval-Augmented Generation (RAG) fit be both prompting technique and tool when people dey develop AI agents. If you understand di difference between dem, you fit use RAG better for your projects.

#### RAG as Prompting Technique

**Wetin be am?**

- As prompting technique, RAG mean say you dey create specific questions or prompts to guide di retrieval of information wey relate from large collection or database. Dem dey use dis information to generate answers or actions.

**How e dey work:**

1. **Create Prompts**: Create prompts or questions wey get clear structure, based on di task wey you wan do or wetin user enter.
2. **Retrieve Information**: Use di prompts to search for data wey relate from knowledge base or dataset wey don already dey.
3. **Generate Answer**: Join di information wey you retrieve with generative AI models to create complete and clear answer.

**Example for Travel Agent**:

- Wetin User Enter: "I wan visit museums for Paris."
- Prompt: "Find top museums for Paris."
- Information We Retrieve: Details about Louvre Museum, Musée d'Orsay, and others.
- Answer We Generate: "Na some top museums for Paris be dis: Louvre Museum, Musée d'Orsay, and Centre Pompidou."

#### RAG as Tool

**Wetin be am?**

- As tool, RAG na system wey don join together to automate retrieval and generation. Dis one make e easier for developers to add complex AI features without manually creating prompts for every query.

**How e dey work:**

1. **Integration**: Put RAG inside di AI agent architecture, so e fit automatically handle retrieval and generation tasks.
2. **Automation**: Di tool dey manage di whole process, from when e receive user input to when e generate di final answer, without needing special prompts for every step.
3. **Efficiency**: E dey improve di agent performance by making retrieval and generation process simpler, so answers fit come faster and more accurate.

**Example for Travel Agent**:

- Wetin User Enter: "I wan visit museums for Paris."
- RAG Tool: E automatically dey retrieve information about museums and generate answer.
- Answer We Generate: "Na some top museums for Paris be dis: Louvre Museum, Musée d'Orsay, and Centre Pompidou."

### Comparison

| Aspect                 | Prompting Technique                                        | Tool                                                  |
|------------------------|-------------------------------------------------------------|-------------------------------------------------------|
| **Manual or Automatic**| Manually create prompts for every query.               | Automated process for retrieval and generation.       |
| **Control**            | E give more control over di retrieval process.             | E dey simplify and automate retrieval and generation.|
| **Flexibility**        | E allow customized prompts based on special needs.      | E dey work better for large-scale implementation.       |
| **Complexity**         | E require people to create and adjust prompts.                  | E easier to add inside AI agent architecture. |

### Practical Examples

**Prompting Technique Example:**

```python
def search_museums_in_paris():
    prompt = "Find top museums in Paris"
    search_results = search_web(prompt)
    return search_results

museums = search_museums_in_paris()
print("Top Museums in Paris:", museums)
```

**Tool Example:**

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

Checking relevance na important part of how AI agent dey perform. E dey make sure say di information wey di agent retrieve and generate dey appropriate, correct, and useful to user. Make we look how to check relevance for AI agents, including practical examples and techniques.

#### Main Ideas for Checking Relevance

1. **Understanding Context**:
   - Di agent need to understand di context of user query so e fit retrieve and generate information wey relate.
   - Example: If user ask for "best restaurants for Paris," di agent suppose consider wetin user like, such as kind of food and budget.

2. **Accuracy**:
   - Di information wey di agent provide suppose dey correct and up to date.
   - Example: Recommend restaurants wey dey open now and get good reviews, instead of old or closed ones.

3. **Wetin User Want**:
   - Di agent suppose understand wetin user dey try to find out from di query, so e fit provide information wey relate pass.
   - Example: If user ask for "hotels wey no cost too much," di agent suppose put affordable options first.

4. **Feedback Loop**:
   - If you dey gather and analyze user feedback all di time, e go help di agent improve how e dey check relevance.
   - Example: Use user ratings and feedback about earlier recommendations to improve answers wey go come later.

#### Practical Ways to Check Relevance

1. **Relevance Scoring**:
   - Give every retrieved item relevance score based on how well e match user query and preferences.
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
   - Remove items wey no relate and rank di rest based on their relevance scores.
   - Example:

     ```python
     def filter_and_rank(items, query):
         ranked_items = sorted(items, key=lambda item: relevance_score(item, query), reverse=True)
         return ranked_items[:10]  # Return top 10 relevant items
     ```

3. **Natural Language Processing (NLP)**:
   - Use NLP techniques to understand user query and retrieve information wey relate.
   - Example:

     ```python
     def process_query(query):
         # Use NLP to extract key information from the user's query
         processed_query = nlp(query)
         return processed_query
     ```

4. **Adding User Feedback**:
   - Gather user feedback about recommendations wey you give dem, then use am to adjust how you go check relevance next time.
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

Na practical example of how Travel Agent fit check whether travel recommendations dey relevant:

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

### Search Based on Intention

To search based on intention mean say you understand and interpret di real reason or goal behind user query, so you fit retrieve and generate information wey dey useful and relate pass. Dis approach no stop for simply matching keywords; e dey focus on understanding wetin user really need and di context.

#### Main Ideas for Searching Based on Intention

1. **Understanding Wetin User Want**:
   - You fit divide wetin user want into three main types: to get information, to find somewhere, and to do transaction.
     - **Informational Intent**: User dey look for information about one topic (for example, "Which museums dey best for Paris?").
     - **Navigational Intent**: User wan go to one particular website or page (for example, "Louvre Museum official website").
     - **Transactional Intent**: User wan do transaction, like book flight or buy something (for example, "Book flight go Paris").

2. **Understanding Context**:
   - If you analyze di context of user query, e go help you identify wetin dem want accurately. Dis include checking their earlier interactions, wetin dem like, and di special details inside di current query.

3. **Natural Language Processing (NLP)**:
   - People dey use NLP techniques to understand and interpret user queries wey dem write with everyday language. Dis include tasks like recognizing names of things, checking feelings, and breaking query into parts.

4. **Personalization**:
   - If you personalize search results based on user history, preferences, and feedback, di information wey you retrieve go relate to dem better.

#### Practical Example: Searching Based on Intention for Travel Agent

Make we use Travel Agent as example to see how person fit use search based on intention.

1. **Gathering User Preferences**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Understanding User Intent**

   ```python
   def identify_intent(query):
       if "book" in query or "purchase" in query:
           return "transactional"
       elif "website" in query or "official" in query:
           return "navigational"
       else:
           return "informational"
   ```

3. **Context Awareness**

   ```python
   def analyze_context(query, user_history):
       # Combine current query with user history to understand context
       context = {
           "current_query": query,
           "user_history": user_history
       }
       return context
   ```

4. **Search and Personalize Results**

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

5. **Example Usage**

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

## 4. Generating Code as a Tool

Code generating agents dey use AI models write and run code, solve complex problems and automate tasks.

### Code Generating Agents

Code generating agents dey use generative AI models write and run code. These agents fit solve complex problems, automate tasks, and provide useful insights by generating and running code for different programming languages.

#### Practical Applications

1. **Automated Code Generation**: Generate code snippets for specific tasks, like data analysis, web scraping, or machine learning.
2. **SQL as a RAG**: Use SQL queries to collect and arrange data from databases.
3. **Problem Solving**: Create and run code to solve specific problems, like improving algorithms or analyzing data.

#### Example: Code Generating Agent for Data Analysis

Imagine say you dey design a code generating agent. Na so e fit work:

1. **Task**: Analyze one dataset to identify trends and patterns.
2. **Steps**:
   - Load the dataset enter one data analysis tool.
   - Generate SQL queries to filter and combine the data.
   - Run the queries and collect the results.
   - Use the results to generate visualizations and insights.
3. **Resources Wey E Need**: Access to the dataset, data analysis tools, and SQL capabilities.
4. **Experience**: Use results from past analysis to make future analyses more accurate and relevant.

### Example: Code Generating Agent for Travel Agent

For this example, we go design one code generating agent, Travel Agent, to help users plan their trips by generating and running code. This agent fit handle tasks like fetching travel options, filtering results, and putting itinerary together with generative AI.

#### Overview of the Code Generating Agent

1. **Gathering User Preferences**: E dey collect user input like destination, travel dates, budget, and interests.
2. **Generating Code to Fetch Data**: E dey generate code snippets to collect information about flights, hotels, and attractions.
3. **Executing Generated Code**: E dey run the generated code to fetch information wey dey happen in real time.
4. **Generating Itinerary**: E dey put the collected data together into one travel plan wey fit the user.
5. **Adjusting Based on Feedback**: E dey receive feedback from users and regenerate code if e need am, to improve the results.

#### Step-by-Step Implementation

1. **Gathering User Preferences**

   ```python
   class Travel_Agent:
       def __init__(self):
           self.user_preferences = {}

       def gather_preferences(self, preferences):
           self.user_preferences = preferences
   ```

2. **Generating Code to Fetch Data**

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

3. **Executing Generated Code**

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

4. **Generating Itinerary**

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

### Using environmental awareness and reasoning

Using the table schema fit improve how queries dey generated, by using environmental awareness and reasoning.

Na so you fit do am:

1. **Understanding the Schema**: The system go understand the table schema and use this information to guide how e generates queries.
2. **Adjusting Based on Feedback**: The system go adjust user preferences based on feedback and reason about which fields for the schema need update.
3. **Generating and Executing Queries**: The system go generate and run queries to fetch updated flight and hotel data based on the new preferences.

Na example of updated Python code wey include these ideas:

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

1. **Schema Awareness**: Di `schema` dictionary dey define how to adjust preferences based on feedback. E get fields like `favorites` and `avoid`, with adjustments wey match dem.
2. **Adjusting Preferences (`adjust_based_on_feedback` method)**: This method dey adjust preferences based on user feedback and the schema.
3. **Environment-Based Adjustments (`adjust_based_on_environment` method)**: This method dey customize the adjustments based on the schema and feedback.
4. **Generating and Executing Queries**: The system dey generate code to fetch updated flight and hotel data based on the adjusted preferences, and e dey simulate running these queries.
5. **Generating Itinerary**: The system dey create updated itinerary based on the new flight, hotel, and attraction data.

When the system dey aware of its environment and dey reason based on the schema, e fit generate more accurate and relevant queries. This go lead to better travel recommendations and user experience wey fit each person more.

### Using SQL as a Retrieval-Augmented Generation (RAG) Technique

SQL (Structured Query Language) na powerful tool to interact with databases. When you use am as part of Retrieval-Augmented Generation (RAG) approach, SQL fit collect relevant data from databases to help AI agents generate responses or take action. Make we see how to use SQL as RAG technique for Travel Agent.

#### Key Concepts

1. **Database Interaction**:
   - Dem dey use SQL query databases, collect useful information, and arrange data.
   - Example: Fetching flight details, hotel information, and attractions from one travel database.

2. **Integration with RAG**:
   - Dem dey generate SQL queries based on user input and preferences.
   - Dem dey use the data wey dem collect to generate recommendations or actions wey fit each person.

3. **Dynamic Query Generation**:
   - The AI agent dey generate dynamic SQL queries based on the context and wetin the user need.
   - Example: Adjusting SQL queries to filter results based on budget, dates, and interests.

#### Applications

- **Automated Code Generation**: Generate code snippets for specific tasks.
- **SQL as a RAG**: Use SQL queries to arrange data.
- **Problem Solving**: Create and run code to solve problems.

**Example**:
One data analysis agent:

1. **Task**: Analyze one dataset to find trends.
2. **Steps**:
   - Load the dataset.
   - Generate SQL queries to filter data.
   - Run queries and collect results.
   - Generate visualizations and insights.
3. **Resources**: Access to dataset and SQL capabilities.
4. **Experience**: Use past results to improve future analyses.

#### Practical Example: Using SQL in Travel Agent

1. **Gathering User Preferences**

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

3. **Executing SQL Queries**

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

3. **Attraction Query**

   ```sql
   SELECT * FROM attractions WHERE destination='Paris' AND interests='museums, cuisine';
   ```

By using SQL as part of Retrieval-Augmented Generation (RAG) technique, AI agents like Travel Agent fit collect and use relevant data as e need am, to provide accurate recommendations wey fit each person.

### Example of Metacognition

So to show how to implement metacognition, make we create one simple agent wey *dey think back about how e dey make decisions* while e dey solve problem. For this example, we go build one system wey an agent dey try choose the best hotel, but e go then check its own reasoning and adjust its strategy when e make mistakes or choose something wey no be the best option.

We go simulate this with one basic example where the agent dey select hotels based on price and quality together, but e go "think back" about its decisions and adjust as needed.

#### How this one dey show metacognition:

1. **First Decision**: The agent go choose the cheapest hotel, without understanding how quality go affect am.
2. **Reflection and Evaluation**: After the first choice, the agent go use user feedback check whether the hotel na "bad" choice. If e find say the hotel quality too low, e go think back about its reasoning.
3. **Adjusting Strategy**: The agent dey adjust its strategy based on wetin e think back about; e dey switch from "cheapest" to "highest_quality", so e go improve how e dey make decisions for future rounds.

Na example:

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

#### Agents Metacognition Abilities

The important thing here na the agent ability to:
- Check its previous choices and how e dey make decisions.
- Adjust its strategy based on wetin e think back about, that is, metacognition in action.

This na simple kind of metacognition where the system fit adjust how e dey reason based on feedback from inside.

### Conclusion

Metacognition na powerful tool wey fit greatly improve wetin AI agents fit do. When you include metacognitive processes, you fit design agents wey dey more intelligent, adaptable, and efficient. Use the extra resources to learn more about the fascinating world of metacognition in AI agents.

### You Get More Questions About the Metacognition Design Pattern?

Join [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) to meet other learners, attend office hours, and get answers to your AI Agents questions.

## Previous Lesson

[Multi-Agent Design Pattern](../08-multi-agent/README.md)

## Next Lesson

[AI Agents in Production](../10-ai-agents-production/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->