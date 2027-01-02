[![Luotettavat tekoälyagentit](../../../translated_images/fi/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Katso tämän oppitunnin video napsauttamalla yllä olevaa kuvaa)_

# Luotettavien tekoälyagenttien rakentaminen

## Johdanto

Tällä oppitunnilla käsitellään seuraavia aiheita:

- Turvallisten ja tehokkaiden tekoälyagenttien rakentaminen ja käyttöönotto
- Tärkeitä tietoturvanäkökohtia tekoälyagentteja kehitettäessä.
- Tietojen ja käyttäjien yksityisyyden suojaaminen tekoälyagentteja kehitettäessä.

## Oppimistavoitteet

Tämän oppitunnin suoritettuasi osaat:

- Tunnistaa ja lieventää tekoälyagenttien luomiseen liittyviä riskejä.
- Toteuttaa tietoturvatoimia, joilla varmistetaan tietojen ja käyttöoikeuksien asianmukainen hallinta.
- Luoda tekoälyagentteja, jotka suojaavat tietojen yksityisyyttä ja tarjoavat laadukkaan käyttökokemuksen.

## Turvallisuus

Tarkastellaan ensin turvallisten agenttipohjaisten sovellusten rakentamista. Turvallisuus tarkoittaa, että tekoälyagentti toimii suunnitellulla tavalla. Agenttipohjaisten sovellusten kehittäjinä käytössämme on menetelmiä ja työkaluja turvallisuuden maksimoimiseksi:

### Järjestelmäviestikehyksen rakentaminen

Jos olet joskus rakentanut tekoälysovelluksen käyttämällä suuria kielimalleja (LLM:iä), tiedät, miten tärkeää on suunnitella vankka järjestelmäkehote tai järjestelmäviesti. Näissä kehotteissa määritellään metatason säännöt, ohjeet ja suuntaviivat sille, miten LLM on vuorovaikutuksessa käyttäjän ja tietojen kanssa.

Tekoälyagenttien kohdalla järjestelmäkehote on vieläkin tärkeämpi, sillä agentit tarvitsevat erittäin tarkat ohjeet suunnittelemiemme tehtävien suorittamiseen.

Skaalautuvien järjestelmäkehotteiden luomiseksi voimme käyttää järjestelmäviestikehystä yhden tai useamman agentin rakentamiseen sovelluksessamme:

![Järjestelmäviestikehyksen rakentaminen](../../../translated_images/fi/system-message-framework.3a97368c92d11d68.webp)

#### Vaihe 1: Luo metatason järjestelmäviesti 

Metakehotetta käytetään LLM:n avulla luomaan järjestelmäkehotteet rakentamillemme agenteille. Suunnittelemme sen mallipohjaksi, jotta voimme tarvittaessa luoda tehokkaasti useita agentteja.

Tässä on esimerkki metatason järjestelmäviestistä, jonka antaisimme LLM:lle:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Vaihe 2: Luo peruskehote

Seuraavaksi luodaan peruskehote, jossa kuvataan tekoälyagentti. Siinä kannattaa määritellä agentin rooli, sen suorittamat tehtävät ja muut sen vastuut.

Tässä on esimerkki:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Vaihe 3: Anna LLM:lle perusjärjestelmäviesti

Nyt voimme optimoida tämän järjestelmäviestin antamalla metatason järjestelmäviestin järjestelmäviestiksi ja lisäämällä siihen perusjärjestelmäviestimme.

Näin saadaan järjestelmäviesti, joka ohjaa tekoälyagenttejamme paremmin:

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

#### Vaihe 4: Toista ja kehitä

Tämän järjestelmäviestikehyksen avulla järjestelmäviestejä on helpompi luoda useille agenteille ja kehittää niitä ajan myötä. On harvinaista, että järjestelmäviesti toimii heti ensimmäisellä kerralla kaikissa käyttötapauksissa. Kun perusjärjestelmäviestiä muokataan hieman ja se ajetaan järjestelmän läpi, tuloksia voidaan vertailla ja arvioida.

## Uhkiin tutustuminen

Luotettavien tekoälyagenttien rakentamiseksi on tärkeää ymmärtää niihin kohdistuvat riskit ja uhat sekä lieventää niitä. Tarkastellaan joitakin tekoälyagentteihin kohdistuvia uhkia ja sitä, miten niihin voi varautua paremmin.

![Uhkiin tutustuminen](../../../translated_images/fi/understanding-threats.89edeada8a97fc0f.webp)

### Tehtävä ja ohjeet

**Kuvaus:** Hyökkääjät pyrkivät muuttamaan tekoälyagentin ohjeita tai tavoitteita kehotteiden avulla tai syötteitä manipuloimalla.

**Lieventäminen**: Tarkista syötteet ja suodata ne, jotta mahdollisesti vaaralliset kehotteet havaitaan ennen kuin tekoälyagentti käsittelee niitä. Koska nämä hyökkäykset vaativat yleensä toistuvaa vuorovaikutusta agentin kanssa, myös keskustelukierrosten määrän rajoittaminen auttaa estämään niitä.

### Pääsy kriittisiin järjestelmiin

**Kuvaus**: Jos tekoälyagentilla on pääsy arkaluonteisia tietoja tallentaviin järjestelmiin ja palveluihin, hyökkääjät voivat vaarantaa agentin ja näiden palvelujen välisen viestinnän. Hyökkäykset voivat olla suoria tai epäsuoria yrityksiä saada agentin kautta tietoja näistä järjestelmistä.

**Lieventäminen**: Tekoälyagenteille tulee antaa pääsy järjestelmiin vain silloin, kun se on tarpeen, jotta tällaisia hyökkäyksiä voidaan ehkäistä. Myös agentin ja järjestelmän välisen viestinnän tulee olla suojattua. Tietoja voidaan suojata myös ottamalla käyttöön todennus ja käyttöoikeuksien hallinta.

### Resurssien ja palvelujen ylikuormittaminen

**Kuvaus:** Tekoälyagentit voivat käyttää erilaisia työkaluja ja palveluja tehtävien suorittamiseen. Hyökkääjät voivat hyödyntää tätä kykyä hyökätäkseen näitä palveluja vastaan lähettämällä tekoälyagentin kautta suuren määrän pyyntöjä, mikä voi johtaa järjestelmävikoihin tai suuriin kustannuksiin.

**Lieventäminen:** Ota käyttöön käytännöt, joilla rajoitetaan tekoälyagentin palvelulle tekemien pyyntöjen määrää. Myös keskustelukierrosten ja tekoälyagentille lähetettävien pyyntöjen määrän rajoittaminen auttaa estämään tällaisia hyökkäyksiä.

### Tietämyskannan myrkyttäminen

**Kuvaus:** Tämä hyökkäystyyppi ei kohdistu suoraan tekoälyagenttiin, vaan sen käyttämään tietämyskantaan ja muihin palveluihin. Hyökkäyksessä voidaan esimerkiksi turmella tietoja, joita tekoälyagentti käyttää tehtävän suorittamiseen, jolloin käyttäjälle annetaan puolueellisia tai tahattomia vastauksia.

**Lieventäminen:** Tarkista säännöllisesti tiedot, joita tekoälyagentti käyttää työnkuluissaan. Varmista, että näiden tietojen käyttö on suojattua ja että vain luotetut henkilöt voivat muuttaa niitä, jotta tällaisilta hyökkäyksiltä vältytään.

### Ketjureaktiona etenevät virheet

**Kuvaus:** Tekoälyagentit käyttävät erilaisia työkaluja ja palveluja tehtävien suorittamiseen. Hyökkääjien aiheuttamat virheet voivat saada muut agenttiin liitetyt järjestelmät toimimaan virheellisesti, jolloin hyökkäys leviää laajemmalle ja sen vianmääritys vaikeutuu.

**Lieventäminen**: Yksi tapa välttää tämä on käyttää tekoälyagenttia rajatussa ympäristössä, esimerkiksi Docker-kontissa, jotta suorat järjestelmähyökkäykset estetään. Järjestelmien virhetilanteita varten voidaan myös luoda varamekanismeja ja uudelleenyrityslogiikkaa, mikä auttaa ehkäisemään laajempia järjestelmävikoja.

## Ihminen mukana prosessissa

Toinen tehokas tapa rakentaa luotettavia tekoälyagenttijärjestelmiä on ottaa ihminen mukaan prosessiin. Näin muodostuu työnkulku, jossa käyttäjät voivat antaa agenteille palautetta suorituksen aikana. Käyttäjät toimivat käytännössä monen agentin järjestelmän agentteina hyväksymällä käynnissä olevan prosessin tai keskeyttämällä sen.

![Ihminen mukana prosessissa](../../../translated_images/fi/human-in-the-loop.5f0068a678f62f4f.webp)

Tässä on koodiesimerkki, joka näyttää, miten tämä toteutetaan Microsoft Agent Frameworkin avulla:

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

Luotettavien tekoälyagenttien rakentaminen edellyttää huolellista suunnittelua, vankkoja tietoturvatoimia ja jatkuvaa kehittämistä. Rakenteisia metakehotusjärjestelmiä toteuttamalla, mahdolliset uhat ymmärtämällä ja lieventämiskeinoja soveltamalla kehittäjät voivat luoda sekä turvallisia että tehokkaita tekoälyagentteja. Lisäksi ihmisen ottaminen mukaan prosessiin auttaa varmistamaan, että tekoälyagentit vastaavat käyttäjien tarpeita ja samalla riskit pysyvät vähäisinä. Tekoälyn kehittyessä tietoturvaan, yksityisyyteen ja eettisiin näkökohtiin liittyvä ennakoiva toiminta on olennaista luottamuksen ja luotettavuuden edistämiseksi tekoälypohjaisissa järjestelmissä.

## Koodiesimerkit

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Metakehotteisiin perustuvan järjestelmäviestikehyksen vaiheittainen esittely.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Toimintaa edeltävät hyväksyntäportit, riskiluokittelu ja luotettavien agenttien auditointilokit.

### Onko sinulla lisää kysyttävää luotettavien tekoälyagenttien rakentamisesta?

Liity [Microsoft Foundry Discord -yhteisöön](https://discord.com/invite/ATgtXmAS5D) ja tapaa muita oppijoita, osallistu vastaanottoajoille ja saat vastauksia tekoälyagentteja koskeviin kysymyksiisi.

## Lisämateriaaleja

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Vastuullinen tekoäly Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Arviointi ja havaittavuus Microsoft Foundryssa</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Turvallisuutta käsittelevät järjestelmäviestit</a>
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