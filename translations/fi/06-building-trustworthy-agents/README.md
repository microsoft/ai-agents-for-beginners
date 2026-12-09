[![Luotettavat tekoälyagentit](../../../translated_images/fi/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Napsauta yllä olevaa kuvaa katsoaksesi tämän oppitunnin videon)_

# Luotettavien tekoälyagenttien rakentaminen

## Johdanto

Tässä oppitunnissa käsitellään seuraavia aiheita:

- Turvallisten ja tehokkaiden tekoälyagenttien rakentaminen ja käyttöönotto
- Tärkeitä tietoturvaan liittyviä näkökohtia tekoälyagentteja kehitettäessä.
- Tietojen ja käyttäjien yksityisyyden suojaaminen tekoälyagentteja kehitettäessä.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Tunnistaa ja lieventää riskejä tekoälyagentteja luotaessa.
- Toteuttaa tietoturvatoimia varmistaaksesi tietojen ja käyttöoikeuksien asianmukaisen hallinnan.
- Luoda tekoälyagentteja, jotka suojaavat tietojen yksityisyyttä ja tarjoavat laadukkaan käyttökokemuksen.

## Turvallisuus

Tarkastellaan ensin turvallisten agenttipohjaisten sovellusten rakentamista. Turvallisuus tarkoittaa sitä, että tekoälyagentti toimii suunnitellulla tavalla. Agenttipohjaisten sovellusten rakentajina meillä on käytössämme menetelmiä ja työkaluja turvallisuuden maksimoimiseksi:

### Järjestelmäviestikehyksen rakentaminen

Jos olet joskus rakentanut tekoälysovelluksen suurilla kielimalleilla (LLM), tiedät vankan järjestelmäkehotteen eli järjestelmäviestin suunnittelun tärkeyden. Nämä kehotteet määrittävät metatason säännöt, ohjeet ja suuntaviivat sille, miten LLM on vuorovaikutuksessa käyttäjän ja tietojen kanssa.

Tekoälyagenttien tapauksessa järjestelmäkehote on vieläkin tärkeämpi, sillä tekoälyagentit tarvitsevat hyvin tarkat ohjeet suunnittelemiemme tehtävien suorittamiseen.

Skaalautuvien järjestelmäkehotteiden luomiseksi voimme käyttää järjestelmäviestikehystä sovelluksemme yhden tai useamman agentin rakentamiseen:

![Järjestelmäviestikehyksen rakentaminen](../../../translated_images/fi/system-message-framework.3a97368c92d11d68.webp)

#### Vaihe 1: Luo metatason järjestelmäviesti 

LLM käyttää metakehotetta luomiemme agenttien järjestelmäkehotteiden tuottamiseen. Suunnittelemme sen malliksi, jotta voimme tarvittaessa luoda tehokkaasti useita agentteja.

Tässä on esimerkki metatason järjestelmäviestistä, jonka antaisimme LLM:lle:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Vaihe 2: Luo peruskehote

Seuraavaksi luodaan peruskehote tekoälyagentin kuvaamiseksi. Siihen kannattaa sisällyttää agentin rooli, sen suorittamat tehtävät sekä agentin muut vastuualueet.

Tässä on esimerkki:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Vaihe 3: Anna LLM:lle perusjärjestelmäviesti

Nyt voimme optimoida tämän järjestelmäviestin antamalla metatason järjestelmäviestin järjestelmäviestiksi ja lisäämällä mukaan perusjärjestelmäviestimme.

Näin saadaan järjestelmäviesti, joka on suunniteltu paremmin ohjaamaan tekoälyagenttejamme:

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

#### Vaihe 4: Toista ja paranna

Tämän järjestelmäviestikehyksen avulla järjestelmäviestien luomista useille agenteille on helpompi skaalata, ja järjestelmäviestejä voi myös parantaa ajan mittaan. Harvoin järjestelmäviesti toimii ensimmäisellä kerralla täydellisesti koko käyttötapauksessasi. Pienet muutokset ja parannukset perusjärjestelmäviestiin sekä sen käyttäminen järjestelmän kautta auttavat vertailemaan ja arvioimaan tuloksia.

## Uhkiin tutustuminen

Luotettavien tekoälyagenttien rakentamiseksi on tärkeää ymmärtää tekoälyagenttiin kohdistuvat riskit ja uhat sekä lieventää niitä. Tarkastellaan vain joitakin tekoälyagentteihin kohdistuvista erilaisista uhista ja sitä, miten voit suunnitella ja varautua niihin paremmin.

![Uhkiin tutustuminen](../../../translated_images/fi/understanding-threats.89edeada8a97fc0f.webp)

### Tehtävät ja ohjeet

**Kuvaus:** Hyökkääjät yrittävät muuttaa tekoälyagentin ohjeita tai tavoitteita kehottamalla tai manipuloimalla syötteitä.

**Lieventäminen**: Suorita validointitarkistuksia ja käytä syötesuodattimia mahdollisesti vaarallisten kehotteiden havaitsemiseksi ennen kuin tekoälyagentti käsittelee ne. Koska nämä hyökkäykset edellyttävät yleensä toistuvaa vuorovaikutusta agentin kanssa, keskustelun vuorojen määrän rajoittaminen on toinen tapa estää tällaiset hyökkäykset.

### Pääsy kriittisiin järjestelmiin

**Kuvaus**: Jos tekoälyagentilla on pääsy arkaluonteisia tietoja tallentaviin järjestelmiin ja palveluihin, hyökkääjät voivat vaarantaa agentin ja näiden palveluiden välisen viestinnän. Hyökkäykset voivat olla suoria tai epäsuoria yrityksiä saada agentin kautta tietoja näistä järjestelmistä.

**Lieventäminen**: Tekoälyagenteille tulisi antaa pääsy järjestelmiin vain tarpeen mukaan tällaisten hyökkäysten estämiseksi. Myös agentin ja järjestelmän välisen viestinnän tulisi olla suojattua. Tietojen suojaamiseen voidaan käyttää myös todennusta ja käyttöoikeuksien hallintaa.

### Resurssien ja palveluiden ylikuormitus

**Kuvaus:** Tekoälyagentit voivat käyttää erilaisia työkaluja ja palveluita tehtävien suorittamiseen. Hyökkääjät voivat hyödyntää tätä kykyä hyökkäämällä näihin palveluihin lähettämällä tekoälyagentin kautta suuren määrän pyyntöjä, mikä voi johtaa järjestelmähäiriöihin tai suuriin kustannuksiin.

**Lieventäminen:** Ota käyttöön käytäntöjä, joilla rajoitetaan tekoälyagentin palvelulle tekemien pyyntöjen määrää. Keskusteluvuorojen ja tekoälyagentille lähetettävien pyyntöjen määrän rajoittaminen on toinen tapa estää tällaiset hyökkäykset.

### Tietämyskannan myrkyttäminen

**Kuvaus:** Tämäntyyppinen hyökkäys ei kohdistu suoraan tekoälyagenttiin vaan tietämyskantaan ja muihin palveluihin, joita tekoälyagentti käyttää. Hyökkäykseen voi kuulua tekoälyagentin tehtävän suorittamiseen käyttämien tietojen turmeleminen, mikä johtaa käyttäjälle annettaviin puolueellisiin tai ei-toivottuihin vastauksiin.

**Lieventäminen:** Tarkista säännöllisesti tiedot, joita tekoälyagentti käyttää työnkuluissaan. Varmista, että näiden tietojen käyttöoikeudet ovat suojattuja ja että vain luotetut henkilöt voivat muuttaa tietoja, jotta tällaiset hyökkäykset voidaan välttää.

### Kaskadivirheet

**Kuvaus:** Tekoälyagentit käyttävät tehtävien suorittamiseen erilaisia työkaluja ja palveluita. Hyökkääjien aiheuttamat virheet voivat johtaa muiden tekoälyagenttiin yhdistettyjen järjestelmien toimintahäiriöihin, jolloin hyökkäys leviää laajemmalle ja sen vianmääritys vaikeutuu.

**Lieventäminen**: Yksi tapa välttää tämä on käyttää tekoälyagenttia rajatussa ympäristössä, esimerkiksi suorittaa tehtävät Docker-säilössä, jotta suorat järjestelmähyökkäykset voidaan estää. Varamekanismien ja uudelleenyrityslogiikan luominen tilanteisiin, joissa tietyt järjestelmät palauttavat virheen, on toinen tapa estää laajemmat järjestelmähäiriöt.

## Ihminen mukana prosessissa

Toinen tehokas tapa rakentaa luotettavia tekoälyagenttijärjestelmiä on ottaa ihminen mukaan prosessiin. Näin käyttäjät voivat antaa agenteille palautetta ajon aikana. Käyttäjät toimivat tällöin käytännössä monen agentin järjestelmän agentteina ja voivat hyväksyä käynnissä olevan prosessin tai keskeyttää sen.

![Ihminen mukana prosessissa](../../../translated_images/fi/human-in-the-loop.5f0068a678f62f4f.webp)

Tässä on koodikatkelma, joka havainnollistaa tämän käsitteen toteuttamista Microsoft Agent Frameworkin avulla:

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

## Yhteenveto

Luotettavien tekoälyagenttien rakentaminen edellyttää huolellista suunnittelua, vankkoja tietoturvatoimia ja jatkuvaa kehittämistä. Rakenteisia metakehotejärjestelmiä toteuttamalla, mahdolliset uhat ymmärtämällä ja lieventämisstrategioita soveltamalla kehittäjät voivat luoda tekoälyagentteja, jotka ovat sekä turvallisia että tehokkaita. Lisäksi ihmisen ottaminen mukaan prosessiin varmistaa, että tekoälyagentit vastaavat edelleen käyttäjien tarpeisiin ja riskit pysyvät mahdollisimman pieninä. Tekoälyn kehittyessä ennakoiva suhtautuminen tietoturvaan, yksityisyyteen ja eettisiin näkökohtiin on avainasemassa luottamuksen ja luotettavuuden edistämisessä tekoälypohjaisissa järjestelmissä.

## Koodiesimerkit

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Vaiheittainen esittely metakehotteen ja järjestelmäviestin kehyksestä.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Luotettavien agenttien toimia edeltävät hyväksyntäportit, riskiluokittelu ja tarkastusloki.

### Onko sinulla lisää kysymyksiä luotettavien tekoälyagenttien rakentamisesta?

Liity [Microsoft Foundry Discordiin](https://discord.com/invite/ATgtXmAS5D) tapaamaan muita oppijoita, osallistumaan vastaanottoaikoihin ja saamaan vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisäresurssit

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Vastuullinen tekoäly Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Arviointi ja havainnoitavuus Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Turvallisuutta koskevat järjestelmäviestit</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Riskinarviointimalli</a>

## Edellinen oppitunti

[Agenttipohjainen RAG](../05-agentic-rag/README.md)

## Seuraava oppitunti

[Suunnittelumalli](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->