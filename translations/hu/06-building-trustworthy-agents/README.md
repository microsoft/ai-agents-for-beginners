[![Megbízható AI-ügynökök](../../../translated_images/hu/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Kattints a fenti képre a lecke videójának megtekintéséhez)_

# Megbízható AI-ügynökök létrehozása

## Bevezetés

Ez a lecke a következőket tárgyalja:

- Hogyan hozhatunk létre és helyezhetünk üzembe biztonságos és hatékony AI-ügynököket
- Fontos biztonsági szempontok AI-ügynökök fejlesztésekor.
- Hogyan őrizhetjük meg az adatok és a felhasználók magánéletét AI-ügynökök fejlesztésekor.

## Tanulási célok

A lecke elvégzése után tudni fogod, hogyan:

- Azonosítsd és csökkentsd az AI-ügynökök létrehozásakor felmerülő kockázatokat.
- Alkalmazz biztonsági intézkedéseket az adatok és a hozzáférések megfelelő kezelésének biztosítására.
- Hozz létre olyan AI-ügynököket, amelyek megőrzik az adatok bizalmas jellegét, és minőségi felhasználói élményt nyújtanak.

## Biztonság

Először nézzük meg, hogyan hozhatunk létre biztonságos, ügynökalapú alkalmazásokat. A biztonság azt jelenti, hogy az AI-ügynök a terveknek megfelelően működik. Az ügynökalapú alkalmazások fejlesztőiként rendelkezésünkre állnak olyan módszerek és eszközök, amelyekkel maximalizálhatjuk a biztonságot:

### Rendszerüzenet-keretrendszer létrehozása

Ha építettél már AI-alkalmazást nagy nyelvi modellekkel (LLM-ekkel), akkor tudod, mennyire fontos egy robusztus rendszerprompt vagy rendszerüzenet megtervezése. Ezek a promptok határozzák meg azokat a meta-szabályokat, utasításokat és irányelveket, amelyek alapján az LLM kapcsolatba lép a felhasználóval és az adatokkal.

Az AI-ügynökök esetében a rendszerprompt még fontosabb, mivel az AI-ügynököknek rendkívül konkrét utasításokra van szükségük az általunk megtervezett feladatok elvégzéséhez.

Skálázható rendszerpromptok létrehozásához rendszerüzenet-keretrendszert használhatunk, amellyel egy vagy több ügynököt építhetünk az alkalmazásunkban:

![Rendszerüzenet-keretrendszer létrehozása](../../../translated_images/hu/system-message-framework.3a97368c92d11d68.webp)

#### 1. lépés: Metarendszerüzenet létrehozása 

A metapromptot egy LLM használja majd az általunk létrehozott ügynökök rendszerpromptjainak generálására. Sablonként tervezzük meg, hogy szükség esetén hatékonyan hozhassunk létre több ügynököt.

Íme egy példa arra a metarendszerüzenetre, amelyet az LLM-nek adnánk:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### 2. lépés: Alapprompt létrehozása

A következő lépés egy alapprompt létrehozása, amely leírja az AI-ügynököt. Térj ki az ügynök szerepére, az általa elvégzendő feladatokra és minden egyéb felelősségi körére.

Íme egy példa:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### 3. lépés: Alapvető rendszerüzenet megadása az LLM-nek

Most optimalizálhatjuk ezt a rendszerüzenetet úgy, hogy megadjuk metarendszerüzenetként a metarendszerüzenetet, rendszerüzenetként pedig az alapvető rendszerüzenetünket.

Így olyan rendszerüzenetet kapunk, amely jobban alkalmas AI-ügynökeink irányítására:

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

Ennek a rendszerüzenet-keretrendszernek az az előnye, hogy könnyebben skálázhatóvá teszi a több ügynökhöz tartozó rendszerüzenetek létrehozását, és idővel a rendszerüzenetek továbbfejlesztését is lehetővé teszi. Ritka, hogy egy rendszerüzenet elsőre megfeleljen az összes felhasználási esetnek. Ha kisebb módosításokat és fejlesztéseket végzünk az alapvető rendszerüzeneten, majd futtatjuk a rendszeren keresztül, összehasonlíthatjuk és értékelhetjük az eredményeket.

## A fenyegetések megértése

A megbízható AI-ügynökök létrehozásához fontos megérteni és mérsékelni az AI-ügynököt fenyegető kockázatokat. Tekintsünk át néhányat az AI-ügynököket fenyegető különféle veszélyek közül, és nézzük meg, hogyan tervezhetünk és készülhetünk fel jobban ezekre.

![A fenyegetések megértése](../../../translated_images/hu/understanding-threats.89edeada8a97fc0f.webp)

### Feladatok és utasítások

**Leírás:** A támadók promptokkal vagy a bemenetek manipulálásával megpróbálják megváltoztatni az AI-ügynök utasításait vagy céljait.

**Enyhítés**: Végezzen érvényesítési ellenőrzéseket és használjon bemeneti szűrőket a potenciálisan veszélyes promptok észlelésére, mielőtt az AI-ügynök feldolgozná őket. Mivel ezek a támadások általában gyakori interakciót igényelnek az ügynökkel, a beszélgetésben engedélyezett fordulók számának korlátozása szintén segíthet megelőzni őket.

### Hozzáférés kritikus rendszerekhez

**Leírás**: Ha egy AI-ügynök érzékeny adatokat tároló rendszerekhez és szolgáltatásokhoz fér hozzá, a támadók veszélyeztethetik az ügynök és e szolgáltatások közötti kommunikációt. Ezek lehetnek közvetlen támadások, de az ügynökön keresztül az ezekre a rendszerekre vonatkozó információk megszerzésére irányuló közvetett kísérletek is.

**Enyhítés**: Az ilyen típusú támadások megelőzése érdekében az AI-ügynökök csak a feladataik ellátásához szükséges rendszerekhez férjenek hozzá. Az ügynök és a rendszer közötti kommunikációnak szintén biztonságosnak kell lennie. Az információk védelmének egy másik módja a hitelesítés és a hozzáférés-vezérlés bevezetése.

### Erőforrások és szolgáltatások túlterhelése

**Leírás:** Az AI-ügynökök különböző eszközökhöz és szolgáltatásokhoz férhetnek hozzá a feladatok elvégzéséhez. A támadók ezt a képességet kihasználva támadhatják ezeket a szolgáltatásokat: nagy mennyiségű kérést küldhetnek az AI-ügynökön keresztül, ami rendszerhibákat vagy magas költségeket eredményezhet.

**Enyhítés:** Vezessen be szabályzatokat, amelyek korlátozzák az AI-ügynök által egy szolgáltatásnak küldhető kérések számát. A beszélgetési fordulók és az AI-ügynöknek küldhető kérések számának korlátozása szintén segíthet megelőzni az ilyen típusú támadásokat.

### Tudásbázis mérgezése

**Leírás:** Ez a támadástípus nem közvetlenül az AI-ügynököt, hanem az általa használt tudásbázist és egyéb szolgáltatásokat célozza. Ennek része lehet az AI-ügynök által egy feladat elvégzéséhez használt adatok vagy információk megrongálása, ami elfogult vagy nem kívánt válaszokhoz vezethet.

**Enyhítés:** Rendszeresen ellenőrizze az AI-ügynök által a munkafolyamatai során használt adatokat. Gondoskodjon arról, hogy az adatokhoz való hozzáférés biztonságos legyen, és azokat csak megbízható személyek módosíthassák az ilyen típusú támadások elkerülése érdekében.

### Továbbgyűrűző hibák

**Leírás:** Az AI-ügynökök különféle eszközökhöz és szolgáltatásokhoz férnek hozzá a feladatok elvégzéséhez. A támadók által okozott hibák a többi, az AI-ügynökhöz kapcsolódó rendszer meghibásodásához vezethetnek, így a támadás szélesebb körben terjedhet el, és nehezebbé válik a hibaelhárítás.

**Enyhítés**: A jelenség elkerülésének egyik módja, ha az AI-ügynököt korlátozott környezetben működtetjük, például Docker-konténerben végeztetjük vele a feladatokat, hogy megelőzzük a közvetlen rendszer elleni támadásokat. A nagyobb rendszerhibák megelőzésének egy másik módja tartalékmechanizmusok és újrapróbálkozási logika létrehozása arra az esetre, ha bizonyos rendszerek hibával válaszolnak.

## Emberi felügyelet

A megbízható AI-ügynökrendszerek létrehozásának egy másik hatékony módja az emberi felügyelet alkalmazása. Ez olyan folyamatot hoz létre, amelyben a felhasználók futás közben visszajelzést adhatnak az ügynököknek. A felhasználók lényegében egy többügynökös rendszer ügynökeiként működnek azáltal, hogy jóváhagyják vagy leállítják a folyamatot.

![Emberi felügyelet](../../../translated_images/hu/human-in-the-loop.5f0068a678f62f4f.webp)

Íme egy kódrészlet, amely bemutatja, hogyan valósítható meg ez az elképzelés a Microsoft Agent Framework használatával:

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

## Következtetés

A megbízható AI-ügynökök létrehozásához gondos tervezésre, robusztus biztonsági intézkedésekre és folyamatos továbbfejlesztésre van szükség. A strukturált metapromptolási rendszerek bevezetésével, a lehetséges fenyegetések megértésével és az enyhítő stratégiák alkalmazásával a fejlesztők biztonságos és hatékony AI-ügynököket hozhatnak létre. Emellett az emberi felügyelet beépítése biztosítja, hogy az AI-ügynökök továbbra is megfeleljenek a felhasználók igényeinek, miközben a kockázatok is minimálisra csökkennek. Az AI folyamatos fejlődésével a biztonság, az adatvédelem és az etikai szempontok proaktív kezelése kulcsfontosságú lesz az AI-alapú rendszerek iránti bizalom és megbízhatóság erősítésében.

## Kódminták

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): A metaprompt- és rendszerüzenet-keretrendszer lépésről lépésre történő bemutatása.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Művelet előtti jóváhagyási kapuk, kockázati kategorizálás és naplózás a megbízható ügynökökért.

### További kérdéseid vannak a megbízható AI-ügynökök létrehozásáról?

Csatlakozz a [Microsoft Foundry Discordhoz](https://discord.com/invite/ATgtXmAS5D), hogy találkozz más tanulókkal, részt vegyél fogadóórákon, és választ kapj az AI-ügynökökkel kapcsolatos kérdéseidre.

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