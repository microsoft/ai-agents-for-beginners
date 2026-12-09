# Agenti umetne inteligence v produkciji: opazljivost in vrednotenje

[![Agenti umetne inteligence v produkciji](../../../translated_images/sl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Ko se agenti umetne inteligence iz eksperimentalnih prototipov razvijajo v aplikacije za resnični svet, postane pomembno, da lahko razumemo njihovo vedenje, spremljamo njihovo delovanje in sistematično vrednotimo njihove rezultate.

## Cilji učenja

Po zaključku te lekcije boste znali razumeti:
- osnovne koncepte opazljivosti in vrednotenja agentov
- tehnike za izboljšanje delovanja, stroškovne učinkovitosti in uspešnosti agentov
- kaj in kako sistematično vrednotiti pri svojih agentih umetne inteligence
- kako nadzorovati stroške pri uvajanju agentov umetne inteligence v produkcijo
- kako instrumentirati agente, zgrajene z ogrodjem Microsoft Agent Framework

Cilj je, da pridobite znanje za preoblikovanje svojih agentov, ki so »črne skrinjice«, v pregledne, obvladljive in zanesljive sisteme.

_**Opomba:** Pomembno je uvajati varne in zaupanja vredne agente umetne inteligence. Oglejte si tudi lekcijo [Gradnja zaupanja vrednih agentov umetne inteligence](../06-building-trustworthy-agents/README.md)._

## Sledi in razponi

Orodja za opazljivost, kot sta [Langfuse](https://langfuse.com/) in [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry), izvajanja agentov običajno predstavljajo kot sledi in razpone.

- **Sled** predstavlja celotno nalogo agenta od začetka do konca (na primer obravnavo uporabniške poizvedbe).
- **Razponi** so posamezni koraki znotraj sledi (na primer klic jezikovnega modela ali pridobivanje podatkov).

![Drevo sledi v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Brez opazljivosti je agent umetne inteligence lahko videti kot »črna skrinjica« – njegovo notranje stanje in sklepanje sta neprosojna, zato je težko diagnosticirati težave ali optimizirati delovanje. Z opazljivostjo agenti postanejo »steklene skrinjice«, ki omogočajo preglednost, ključno za vzpostavljanje zaupanja in zagotavljanje, da delujejo po pričakovanjih.

## Zakaj je opazljivost pomembna v produkcijskih okoljih

Prehod agentov umetne inteligence v produkcijska okolja prinaša nov nabor izzivov in zahtev. Opazljivost ni več le »nekaj, kar je lepo imeti«, temveč ključna zmožnost:

*   **Odpravljanje napak in analiza temeljnega vzroka**: Ko agent odpove ali ustvari nepričakovan rezultat, orodja za opazljivost zagotovijo sledi, potrebne za določitev izvora napake. To je še posebej pomembno pri kompleksnih agentih, ki lahko vključujejo več klicev LLM, interakcije z orodji in pogojno logiko.
*   **Upravljanje zakasnitve in stroškov**: Agenti umetne inteligence se pogosto zanašajo na LLM-je in druge zunanje API-je, ki se obračunavajo na žeton ali klic. Opazljivost omogoča natančno sledenje tem klicem in pomaga prepoznati operacije, ki so pretirano počasne ali drage. Tako lahko ekipe optimizirajo pozive, izberejo učinkovitejše modele ali preoblikujejo poteke dela, da obvladujejo operativne stroške in zagotovijo dobro uporabniško izkušnjo.
*   **Zaupanje, varnost in skladnost**: V številnih aplikacijah je pomembno zagotoviti, da se agenti vedejo varno in etično. Opazljivost zagotavlja revizijsko sled dejanj in odločitev agenta. Z njo je mogoče zaznati in ublažiti težave, kot so vbrizgavanje pozivov, ustvarjanje škodljive vsebine ali neustrezno ravnanje z osebnimi podatki (PII). S pregledom sledi lahko na primer ugotovite, zakaj je agent podal določen odgovor ali uporabil določeno orodje.
*   **Zanke nenehnega izboljševanja**: Podatki o opazljivosti so temelj iterativnega razvojnega procesa. S spremljanjem delovanja agentov v resničnem svetu lahko ekipe prepoznajo področja za izboljšave, zberejo podatke za fino prilagajanje modelov in preverijo učinek sprememb. Tako nastane povratna zanka, v kateri spoznanja iz produkcije, pridobljena z vrednotenjem v živo, usmerjajo eksperimentiranje in izpopolnjevanje brez povezave, kar postopoma izboljšuje delovanje agentov.

## Ključne metrike za spremljanje

Za spremljanje in razumevanje vedenja agentov je treba spremljati različne metrike in signale. Čeprav se posamezne metrike lahko razlikujejo glede na namen agenta, so nekatere pomembne za vse.

Tukaj je nekaj najpogostejših metrik, ki jih spremljajo orodja za opazljivost:

**Zakasnitev:** Kako hitro se agent odzove? Dolgo čakanje negativno vpliva na uporabniško izkušnjo. Zakasnitev opravil in posameznih korakov merite s sledenjem izvajanjem agentov. Če na primer agent za vse klice modela porabi 20 sekund, ga lahko pohitrite z uporabo hitrejšega modela ali vzporednim izvajanjem klicev modela.

**Stroški:** Kolikšen je strošek posameznega izvajanja agenta? Agenti umetne inteligence se zanašajo na klice LLM, ki se obračunavajo na žeton, ali zunanje API-je. Pogosta uporaba orodij ali več pozivov lahko hitro poveča stroške. Če na primer agent petkrat pokliče LLM zaradi le majhnega izboljšanja kakovosti, morate oceniti, ali je strošek upravičen ali pa bi lahko zmanjšali število klicev oziroma uporabili cenejši model. Spremljanje v realnem času lahko pomaga prepoznati tudi nepričakovane skoke (npr. napake, ki povzročijo prekomerno število klicev API-ja).

**Napake zahtev:** Koliko zahtev agent ni uspešno obdelal? To lahko vključuje napake API-ja ali neuspele klice orodij. Da bo vaš agent v produkciji odpornejši na te napake, lahko nato nastavite nadomestne možnosti ali ponovne poskuse. Npr., če ponudnik LLM A ne deluje, preklopite na ponudnika LLM B kot rezervno možnost.

**Povratne informacije uporabnikov:** Zbiranje neposrednih ocen uporabnikov zagotavlja dragocene vpoglede. To lahko vključuje izrecne ocene (👍palec gor/👎dol, ⭐1–5 zvezdic) ali besedilne komentarje. Stalne negativne povratne informacije bi vas morale opozoriti, saj kažejo, da agent ne deluje po pričakovanjih.

**Posredne povratne informacije uporabnikov:** Vedenje uporabnikov zagotavlja posredne povratne informacije tudi brez izrecnih ocen. To lahko vključuje takojšnje preoblikovanje vprašanja, ponavljajoče se poizvedbe ali klik gumba za ponovni poskus. Npr., če opazite, da uporabniki večkrat zastavijo isto vprašanje, to kaže, da agent ne deluje po pričakovanjih.

**Natančnost:** Kako pogosto agent ustvari pravilne ali zaželene rezultate? Opredelitve natančnosti se razlikujejo (npr. pravilnost reševanja problemov, natančnost iskanja informacij, zadovoljstvo uporabnikov). Najprej opredelite, kaj za vašega agenta pomeni uspeh. Natančnost lahko spremljate z avtomatiziranimi preverjanji, ocenami vrednotenja ali oznakami dokončanja opravil. Sledi lahko na primer označite kot »uspešne« ali »neuspešne«.

**Metrike avtomatiziranega vrednotenja:** Nastavite lahko tudi avtomatizirano vrednotenje. Rezultat agenta lahko na primer oceni LLM, denimo glede na to, ali je koristen, natančen ali ne. Na voljo je tudi več odprtokodnih knjižnic, ki pomagajo oceniti različne vidike agenta. Npr. [RAGAS](https://docs.ragas.io/) za agente RAG ali [LLM Guard](https://github.com/protectai/llm-guard) za zaznavanje škodljivega jezika ali vbrizgavanja pozivov.

V praksi kombinacija teh metrik najbolje zajame stanje agenta umetne inteligence. V [vzorčnem zvezku](./code_samples/10-expense_claim-demo.ipynb) tega poglavja vam bomo pokazali, kako so te metrike videti na resničnih primerih, najprej pa bomo spoznali, kako je videti običajen potek vrednotenja.

## Instrumentiranje agenta

Za zbiranje podatkov o sledenju morate instrumentirati svojo kodo. Cilj je instrumentirati kodo agenta, da ustvari sledi in metrike, ki jih lahko platforma za opazljivost zajame, obdela in prikaže.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) je postal industrijski standard za opazljivost LLM. Zagotavlja nabor API-jev, SDK-jev in orodij za ustvarjanje, zbiranje in izvažanje telemetričnih podatkov.

Številne knjižnice za instrumentiranje ovijejo obstoječa ogrodja agentov in olajšajo izvažanje razponov OpenTelemetry v orodje za opazljivost. Microsoft Agent Framework ima vgrajeno integracijo z OpenTelemetry. Spodaj je primer instrumentiranja agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

[Vzorčni zvezek](./code_samples/10-expense_claim-demo.ipynb) v tem poglavju bo prikazal, kako instrumentirati agenta MAF.

**Ročno ustvarjanje razponov:** Čeprav knjižnice za instrumentiranje zagotavljajo dobro osnovo, so pogosto potrebne podrobnejše informacije ali informacije po meri. Razpone lahko ustvarite ročno in tako dodate logiko aplikacije po meri. Še pomembneje pa je, da lahko samodejno ali ročno ustvarjene razpone obogatite z atributi po meri (imenovanimi tudi oznake ali metapodatki). Ti atributi lahko vključujejo podatke, specifične za poslovanje, vmesne izračune ali kontekst, uporaben za odpravljanje napak ali analizo, na primer `user_id`, `session_id` ali `model_version`.

Primer ročnega ustvarjanja sledi in razponov z [Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3):

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Vrednotenje agentov

Opazljivost nam zagotavlja metrike, vrednotenje pa je postopek analiziranja teh podatkov (in izvajanja preizkusov), s katerim ugotavljamo, kako dobro agent umetne inteligence deluje in kako ga je mogoče izboljšati. Z drugimi besedami, ko imate te sledi in metrike, kako jih uporabite za oceno agenta in sprejemanje odločitev?

Redno vrednotenje je pomembno, ker so agenti umetne inteligence pogosto nedeterministični in se lahko spreminjajo (zaradi posodobitev ali spreminjanja vedenja modela) – brez vrednotenja ne bi vedeli, ali vaš »pametni agent« dobro opravlja svoje delo ali pa se je njegovo delovanje poslabšalo.

Pri vrednotenju agentov umetne inteligence ločimo dve kategoriji: **vrednotenje brez povezave** in **sprotno vrednotenje**. Obe sta koristni in se dopolnjujeta. Običajno začnemo z vrednotenjem brez povezave, saj je to najmanjši nujni korak pred uvedbo katerega koli agenta.

### Vrednotenje brez povezave

![Elementi nabora podatkov v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Pri tem agenta vrednotimo v nadzorovanem okolju, običajno z uporabo testnih naborov podatkov in ne poizvedb uporabnikov v živo. Uporabite izbrane nabore podatkov, za katere poznate pričakovani rezultat ali pravilno vedenje, nato pa na njih preizkusite svojega agenta.

Če ste na primer izdelali agenta za besedilne matematične naloge, lahko pripravite [testni nabor podatkov](https://huggingface.co/datasets/openai/gsm8k) s 100 nalogami z znanimi odgovori. Vrednotenje brez povezave se pogosto izvaja med razvojem (in je lahko del cevovodov CI/CD) za preverjanje izboljšav ali preprečevanje nazadovanja. Njegova prednost je, da je **ponovljivo in omogoča pridobitev jasnih metrik natančnosti, saj imate na voljo pravilne odgovore**. Simulirate lahko tudi uporabniške poizvedbe in primerjate odzive agenta z idealnimi odgovori ali uporabite zgoraj opisane avtomatizirane metrike.

Ključni izziv vrednotenja brez povezave je zagotoviti, da je testni nabor podatkov celovit in ostaja relevanten – agent se lahko dobro obnese na nespremenjenem testnem naboru, v produkciji pa naleti na povsem drugačne poizvedbe. Zato posodabljajte testne nabore z novimi robnimi primeri in primeri, ki odražajo resnične okoliščine​. Koristna je kombinacija majhnih primerov za »dimni preizkus« in večjih naborov za vrednotenje: majhni nabori za hitra preverjanja, večji pa za širše metrike delovanja​.

### Sprotno vrednotenje

![Pregled metrik opazljivosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

To pomeni vrednotenje agenta v okolju v živo in resničnem svetu, tj. med dejansko uporabo v produkciji. Sprotno vrednotenje vključuje spremljanje delovanja agenta pri resničnih interakcijah z uporabniki in nenehno analiziranje rezultatov.

Spremljate lahko na primer stopnje uspešnosti, ocene zadovoljstva uporabnikov ali druge metrike v živem prometu. Prednost sprotnega vrednotenja je, da **zajame stvari, ki jih v laboratorijskih pogojih morda ne bi predvideli** – opazujete lahko spreminjanje modela skozi čas (če se učinkovitost agenta poslabša zaradi sprememb vhodnih vzorcev) ter zaznate nepričakovane poizvedbe ali okoliščine, ki jih ni bilo v vaših testnih podatkih​. Tako dobite resnično sliko vedenja agenta v praksi.

Sprotno vrednotenje pogosto vključuje zbiranje posrednih in izrecnih povratnih informacij uporabnikov, kot je opisano, ter po možnosti izvajanje preskusov v senci ali A/B-preskusov (pri katerih nova različica agenta deluje vzporedno s staro, da ju lahko primerjate). Izziv je v tem, da je za interakcije v živo težko pridobiti zanesljive oznake ali ocene – morda se boste morali zanesti na povratne informacije uporabnikov ali nadaljnje metrike (na primer, ali je uporabnik kliknil rezultat).

### Združevanje obeh pristopov

Sprotno vrednotenje in vrednotenje brez povezave se ne izključujeta, temveč se odlično dopolnjujeta. Spoznanja iz sprotnega spremljanja (npr. nove vrste uporabniških poizvedb, pri katerih je agent neuspešen) lahko uporabimo za dopolnitev in izboljšanje testnih naborov podatkov za vrednotenje brez povezave. Nasprotno pa lahko agente, ki se dobro obnesejo pri preskusih brez povezave, z večjim zaupanjem uvedemo in spremljamo v živo.

Številne ekipe dejansko uporabljajo takšno zanko:

_vrednotenje brez povezave -> uvedba -> sprotno spremljanje -> zbiranje novih primerov napak -> dodajanje v nabor podatkov za vrednotenje brez povezave -> izpopolnjevanje agenta -> ponovitev_.

## Pogoste težave

Pri uvajanju agentov umetne inteligence v produkcijo lahko naletite na različne izzive. Tukaj je nekaj pogostih težav in njihovih možnih rešitev:

| **Težava**    | **Možna rešitev**   |
| ------------- | ------------------ |
| Agent umetne inteligence nalog ne izvaja dosledno | - Izboljšajte poziv, dan agentu umetne inteligence; jasno opredelite cilje.<br>- Ugotovite, kje bi bilo koristno naloge razdeliti na podnaloge in jih dodeliti več agentom. |
| Agent umetne inteligence se ujame v neskončne zanke  | - Poskrbite za jasne pogoje in merila za zaključek, da bo agent vedel, kdaj naj ustavi postopek.<br>- Pri kompleksnih nalogah, ki zahtevajo sklepanje in načrtovanje, uporabite večji model, specializiran za naloge sklepanja. |
| Klici orodij agenta umetne inteligence niso uspešni   | - Preizkusite in preverite rezultat orodja zunaj sistema agenta.<br>- Izboljšajte določene parametre, pozive in poimenovanja orodij.  |
| Sistem več agentov ne deluje dosledno | - Izboljšajte pozive za vsakega agenta, da bodo specifični in med seboj različni.<br>- Vzpostavite hierarhični sistem, ki uporablja agenta za »usmerjanje« ali krmilnega agenta za določanje, kateri agent je najprimernejši. |

Številne od teh težav je mogoče učinkoviteje prepoznati z vzpostavljeno opazljivostjo. Sledi in metrike, ki smo jih obravnavali prej, pomagajo natančno določiti, kje v poteku dela agenta prihaja do težav, zato sta odpravljanje napak in optimizacija veliko učinkovitejša.

## Upravljanje stroškov

Tukaj je nekaj strategij za upravljanje stroškov uvajanja agentov umetne inteligence v produkcijo:

**Uporaba manjših modelov:** Majhni jezikovni modeli (SLM) se lahko dobro obnesejo pri nekaterih agentskih primerih uporabe in znatno zmanjšajo stroške. Kot smo že omenili, je izdelava sistema za vrednotenje, s katerim lahko določite in primerjate zmogljivost z večjimi modeli, najboljši način, da ugotovite, kako dobro se bo SLM odrezal pri vašem primeru uporabe. Razmislite o uporabi SLM-jev za preprostejša opravila, kot sta klasifikacija namere ali pridobivanje parametrov, večje modele pa prihranite za kompleksno sklepanje.

**Uporaba usmerjevalnega modela:** Podobna strategija je uporaba različnih modelov in velikosti. Za usmerjanje zahtev glede na njihovo kompleksnost k najprimernejšim modelom lahko uporabite LLM/SLM ali funkcijo brez strežnika. To bo pomagalo zmanjšati stroške in hkrati zagotoviti ustrezno zmogljivost pri pravih opravilih. Preproste poizvedbe na primer usmerite k manjšim in hitrejšim modelom, drage velike modele pa uporabite samo za kompleksna opravila sklepanja.

**Predpomnjenje odgovorov:** Dober način za zmanjšanje števila podobnih zahtev je prepoznavanje pogostih zahtev in opravil ter priprava odgovorov nanje, še preden gredo skozi vaš agentski sistem. Uvedete lahko celo potek dela, ki z uporabo preprostejših modelov umetne inteligence ugotavlja, kako podobna je zahteva tistim v predpomnilniku. Ta strategija lahko znatno zmanjša stroške pri pogosto zastavljenih vprašanjih ali običajnih potekih dela.

## Poglejmo, kako to deluje v praksi

Za zagon [zvezka za vrednotenje Foundry](./code_samples/10-python-agent-framework.ipynb) dokončajte [nastavitev tečaja](../00-course-setup/README.md#verify-your-setup). Njegov ocenjevalnik uporablja isto uvedbo modela in ne potrebuje zunanje storitve telemetrije.

V [vzorčnem zvezku tega razdelka](./code_samples/10-expense_claim-demo.ipynb) si bomo ogledali primere uporabe orodij za opazljivost za spremljanje in vrednotenje našega agenta.


### Imate še vprašanja o agentih umetne inteligence v produkciji?

Pridružite se [strežniku Microsoft Foundry na Discordu](https://discord.com/invite/ATgtXmAS5D), kjer se lahko srečate z drugimi udeleženci, se udeležite ur za vprašanja in odgovore ter dobite odgovore na svoja vprašanja o agentih umetne inteligence.

## Prejšnja lekcija

[Oblika načrtovanja metakognicije](../09-metacognition/README.md)

## Naslednja lekcija

[Agentski protokoli](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->