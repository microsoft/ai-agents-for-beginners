[![Megbízható AI-ügynökök](../../../translated_images/hu/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(A videó megtekintéséhez kattints a fenti képre)_

# Megbízható AI-ügynökök építése

## Bevezetés

Ebben a leckében a következőkről lesz szó:

- Biztonságos és hatékony AI-ügynökök építése és üzembe helyezése
- Fontos biztonsági szempontok az AI-ügynökök fejlesztésekor.
- Az adatok és a felhasználók magánéletének védelme AI-ügynökök fejlesztésekor.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan kell:

- Az AI-ügynökök létrehozásakor felmerülő kockázatokat azonosítani és mérsékelni.
- Biztonsági intézkedéseket bevezetni az adatok és a hozzáférések megfelelő kezelésének biztosítására.
- Olyan AI-ügynököket létrehozni, amelyek védik az adatok bizalmas jellegét, és minőségi felhasználói élményt nyújtanak.

## Biztonság

Először nézzük meg, hogyan építhetünk biztonságos, ügynökalapú alkalmazásokat. A biztonság azt jelenti, hogy az AI-ügynök a tervezett módon működik. Az ügynökalapú alkalmazások fejlesztőiként módszerekkel és eszközökkel növelhetjük a biztonságot:

### Rendszerüzenet-keretrendszer létrehozása

Ha valaha is készítettél már nagy nyelvi modelleket használó AI-alkalmazást ((LLM-ek)), tudod, milyen fontos egy robusztus rendszerprompt vagy rendszerüzenet megtervezése. Ezek a promptok határozzák meg azokat a metaszabályokat, utasításokat és irányelveket, amelyek alapján az LLM a felhasználóval és az adatokkal kommunikál.

Az AI-ügynökök esetében a rendszerprompt még fontosabb, mivel az általunk megtervezett feladatok elvégzéséhez nagyon konkrét utasításokra van szükségük.

Skálázható rendszerpromptok létrehozásához egy vagy több ügynököt is kiszolgáló rendszerüzenet-keretrendszert használhatunk az alkalmazásunkban:

![Rendszerüzenet-keretrendszer létrehozása](../../../translated_images/hu/system-message-framework.3a97368c92d11d68.webp)

#### 1. lépés: Metaszintű rendszerüzenet létrehozása 

A metapromptot arra használjuk, hogy egy LLM létrehozza az általunk készített ügynökök rendszerpromptjait. Sablonként tervezzük meg, hogy szükség esetén hatékonyan hozhassunk létre több ügynököt.

Íme egy példa az LLM-nek megadott metaszintű rendszerüzenetre:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. lépés: Alapvető prompt létrehozása

A következő lépés egy alapvető prompt létrehozása az AI-ügynök leírására. Térj ki az ügynök szerepére, az általa elvégzendő feladatokra és minden egyéb felelősségére.

Íme egy példa:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. lépés: Alapvető rendszerüzenet megadása az LLM-nek

Most úgy optimalizálhatjuk ezt a rendszerüzenetet, hogy a metaszintű rendszerüzenetet adjuk meg rendszerüzenetként, az alapvető rendszerüzenetünkkel együtt.

Ez olyan rendszerüzenetet eredményez, amely jobban irányítja AI-ügynökeinket:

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

#### 4. lépés: Ismétlés és továbbfejlesztés

Ennek a rendszerüzenet-keretrendszernek az az előnye, hogy több ügynök rendszerüzeneteit is könnyebben, nagyobb léptékben hozhatjuk létre, és idővel továbbfejleszthetjük őket. Ritka, hogy egy rendszerüzenet már első alkalommal megfeleljen az összes felhasználási esetnek. Ha kisebb módosításokat és fejlesztéseket végzünk az alapvető rendszerüzeneten, majd újra lefuttatjuk a rendszeren, összehasonlíthatjuk és kiértékelhetjük az eredményeket.

## A fenyegetések megértése

Megbízható AI-ügynökök építéséhez fontos megérteni és mérsékelni az őket érő kockázatokat és fenyegetéseket. Nézzünk meg néhány különböző, AI-ügynököket fenyegető veszélyt, és azt, hogyan tervezhetsz és készülhetsz fel rájuk.

![A fenyegetések megértése](../../../translated_images/hu/understanding-threats.89edeada8a97fc0f.webp)

### Feladatok és utasítások

**Leírás:** A támadók promptolással vagy a bemenetek manipulálásával próbálják megváltoztatni az AI-ügynök utasításait vagy céljait.

**Kockázatcsökkentés**: Végezzen ellenőrzéseket és alkalmazzon bemeneti szűrőket, hogy az AI-ügynök feldolgozása előtt felismerje a potenciálisan veszélyes promptokat. Mivel ezek a támadások jellemzően gyakori interakciót igényelnek az ügynökkel, a beszélgetés fordulóinak korlátozása szintén segíthet megelőzni őket.

### Kritikus rendszerekhez való hozzáférés

**Leírás**: Ha egy AI-ügynök hozzáfér olyan rendszerekhez és szolgáltatásokhoz, amelyek bizalmas adatokat tárolnak, a támadók kompromittálhatják az ügynök és e szolgáltatások közötti kommunikációt. Ez történhet közvetlen támadással vagy azzal, hogy az ügynökön keresztül közvetetten próbálnak információkat szerezni ezekről a rendszerekről.

**Kockázatcsökkentés**: Az ilyen támadások megelőzése érdekében az AI-ügynökök csak a feladataikhoz szükséges rendszerekhez férjenek hozzá. Az ügynök és a rendszer közötti kommunikációt is biztonságossá kell tenni. Az adatok védelmének egy másik módja a hitelesítés és a hozzáférés-vezérlés bevezetése.

### Erőforrások és szolgáltatások túlterhelése

**Leírás:** Az AI-ügynökök különböző eszközöket és szolgáltatásokat használhatnak a feladatok elvégzéséhez. A támadók ezt kihasználva nagy mennyiségű kérést küldhetnek ezeken az ügynökökön keresztül, aminek rendszerhibák vagy magas költségek lehetnek a következményei.

**Kockázatcsökkentés:** Vezessen be szabályzatokat, amelyek korlátozzák az AI-ügynök által egy szolgáltatásnak küldhető kérések számát. A beszélgetési fordulók és az AI-ügynöknek küldött kérések számának korlátozása szintén segíthet megelőzni az ilyen támadásokat.

### A tudásbázis mérgezése

**Leírás:** Ez a támadástípus nem közvetlenül az AI-ügynököt, hanem a tudásbázist és az ügynök által használt egyéb szolgáltatásokat veszi célba. Ez az AI-ügynök feladatvégzéshez használt adatainak vagy információinak megrongálását is jelentheti, ami elfogult vagy nem kívánt válaszokhoz vezethet.

**Kockázatcsökkentés:** Rendszeresen ellenőrizze azokat az adatokat, amelyeket az AI-ügynök a munkafolyamatai során használ. Gondoskodjon az adatokhoz való biztonságos hozzáférésről, és arról, hogy azokat csak megbízható személyek módosíthassák az ilyen támadások elkerülése érdekében.

### Láncreakciós hibák

**Leírás:** Az AI-ügynökök különböző eszközöket és szolgáltatásokat használnak a feladatok elvégzéséhez. A támadók által előidézett hibák az AI-ügynökhöz kapcsolódó más rendszerek meghibásodásához vezethetnek, így a támadás továbbterjedhet, és nehezebbé válhat a hibaelhárítás.

**Kockázatcsökkentés**: Ennek egyik módja, ha az AI-ügynököt korlátozott környezetben működtetjük, például Docker-konténerben végeztetjük vele a feladatokat, így megelőzhetők a közvetlen rendszer elleni támadások. A nagyobb rendszerhibák elkerülésének másik módja tartalékmechanizmusok és újrapróbálkozási logika alkalmazása, ha valamelyik rendszer hibával válaszol.

## Emberi felügyelet

A megbízható AI-ügynökrendszerek létrehozásának egy másik hatékony módja az ember bevonása a folyamatba. Ez lehetővé teszi, hogy a felhasználók a futás során visszajelzést adjanak az ügynököknek. A felhasználók lényegében egy többügynökös rendszer ügynökeiként működnek, és jóváhagyhatják vagy leállíthatják a futó folyamatot.

![Emberi felügyelet](../../../translated_images/hu/human-in-the-loop.5f0068a678f62f4f.webp)

Íme egy kódrészlet a Microsoft Agent Framework használatával, amely bemutatja, hogyan valósítható meg ez a megközelítés:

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

## Összegzés

A megbízható AI-ügynökök építéséhez gondos tervezésre, robusztus biztonsági intézkedésekre és folyamatos továbbfejlesztésre van szükség. Strukturált metapromptolási rendszerek bevezetésével, a lehetséges fenyegetések megértésével és kockázatcsökkentő stratégiák alkalmazásával a fejlesztők biztonságos és hatékony AI-ügynököket hozhatnak létre. Az emberi felügyelet beépítése emellett biztosítja, hogy az AI-ügynökök továbbra is megfeleljenek a felhasználói igényeknek, miközben a kockázatok minimálisra csökkennek. Az AI folyamatos fejlődésével a biztonság, az adatvédelem és az etikai szempontok proaktív kezelése kulcsfontosságú lesz az AI-alapú rendszerekbe vetett bizalom és megbízhatóság előmozdításában.

## Kódminták

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): A metaprompt-rendszerüzenet-keretrendszer lépésenkénti bemutatása.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Jóváhagyási kapuk műveletek előtt, kockázati szintek meghatározása és naplózás a megbízható ügynökökért.

### További kérdéseid vannak a megbízható AI-ügynökök építéséről?

Csatlakozz a [Microsoft Foundry Discord-közösséghez](https://discord.com/invite/ATgtXmAS5D) hogy más tanulókkal találkozz, részt vegyél fogadóórákon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.

## További források

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Felelős AI a Microsoft Foundryban</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Értékelés és megfigyelhetőség a Microsoft Foundryban</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Biztonsági rendszerüzenetek</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Kockázatértékelési sablon</a>

## Előző lecke

[Ügynökalapú RAG](../05-agentic-rag/README.md)

## Következő lecke

[Tervezési mintázat](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->