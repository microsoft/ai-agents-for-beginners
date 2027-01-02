# AI-agenti v produkciji: opazljivost in vrednotenje

[![AI-agenti v produkciji](../../../translated_images/sl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Ko se AI-agenti iz eksperimentalnih prototipov razvijajo v aplikacije za uporabo v resničnem svetu, postane pomembno, da lahko razumemo njihovo vedenje, spremljamo njihovo zmogljivost in sistematično vrednotimo njihove rezultate.

## Cilji učenja

Po zaključku te lekcije boste znali/razumeti:
- ključne pojme opazljivosti in vrednotenja agentov
- tehnike za izboljšanje zmogljivosti, stroškovne učinkovitosti in uspešnosti agentov
- kaj in kako sistematično vrednotiti pri svojih AI-agentih
- kako obvladovati stroške pri uvajanju AI-agentov v produkcijo
- kako instrumentirati agente, izdelane z ogrodjem Microsoft Agent Framework

Cilj je, da pridobite znanje za preoblikovanje svojih agentov »črne skrinjice« v pregledne, obvladljive in zanesljive sisteme.

_**Opomba:** Pomembno je uvajati varne in zaupanja vredne AI-agente. Oglejte si tudi lekcijo [Izdelava zaupanja vrednih AI-agentov](../06-building-trustworthy-agents/README.md) .._

## Sledi in razponi

Orodja za opazljivost, kot sta [Langfuse](https://langfuse.com/) ali [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) , izvajanje agentov običajno predstavljajo kot sledi in razpone.

- **Sled** predstavlja celotno opravilo agenta od začetka do konca (na primer obravnavo uporabniške poizvedbe).
- **Razponi** so posamezni koraki znotraj sledi (na primer klic jezikovnega modela ali pridobivanje podatkov).

![Drevo sledi v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Brez opazljivosti se lahko AI-agent zdi kot »črna skrinjica« – njegovo notranje stanje in sklepanje sta neprosojna, zato je težko diagnosticirati težave ali optimizirati zmogljivost. Z opazljivostjo agenti postanejo »steklene skrinjice«, ki zagotavljajo preglednost, ključno za vzpostavljanje zaupanja in zagotavljanje, da delujejo, kot je predvideno. 

## Zakaj je opazljivost pomembna v produkcijskih okoljih

Prehod AI-agentov v produkcijska okolja prinaša nov nabor izzivov in zahtev. Opazljivost ni več le »dobrodošla možnost«, temveč ključna zmožnost:

*   **Odpravljanje napak in analiza temeljnih vzrokov**: Ko agent odpove ali ustvari nepričakovan rezultat, orodja za opazljivost zagotovijo sledi, s katerimi lahko natančno določimo vir napake. To je še posebej pomembno pri kompleksnih agentih, ki lahko vključujejo več klicev LLM, interakcije z orodji in pogojno logiko.
*   **Upravljanje zakasnitve in stroškov**: AI-agenti se pogosto zanašajo na LLM-je in druge zunanje API-je, za katere se zaračunava glede na število žetonov ali klicev. Opazljivost omogoča natančno sledenje tem klicem in pomaga prepoznati operacije, ki so pretirano počasne ali drage. Tako lahko ekipe optimizirajo pozive, izberejo učinkovitejše modele ali preoblikujejo poteke dela, da obvladujejo operativne stroške in zagotovijo dobro uporabniško izkušnjo.
*   **Zaupanje, varnost in skladnost**: V številnih aplikacijah je pomembno zagotoviti, da se agenti vedejo varno in etično. Opazljivost zagotavlja revizijsko sled dejanj in odločitev agenta. Z njo lahko zaznamo in ublažimo težave, kot so vstavljanje pozivov, ustvarjanje škodljive vsebine ali neustrezno ravnanje z osebnimi podatki (PII). Sledi lahko na primer pregledate in ugotovite, zakaj je agent podal določen odgovor ali uporabil določeno orodje.
*   **Cikli nenehnega izboljševanja**: Podatki o opazljivosti so temelj iterativnega razvojnega procesa. S spremljanjem delovanja agentov v resničnem svetu lahko ekipe prepoznajo področja za izboljšave, zberejo podatke za fino prilagajanje modelov in preverijo učinek sprememb. Tako nastane povratna zanka, v kateri vpogledi iz spletnega vrednotenja v produkciji usmerjajo eksperimentiranje in izboljšave brez povezave, kar postopoma izboljšuje zmogljivost agentov.

## Ključne metrike za spremljanje

Za spremljanje in razumevanje vedenja agentov je treba slediti različnim metrikam in signalom. Konkretne metrike se lahko razlikujejo glede na namen agenta, vendar so nekatere pomembne za vse.

Tukaj je nekaj najpogostejših metrik, ki jih spremljajo orodja za opazljivost:

**Zakasnitev:** Kako hitro se agent odzove? Dolgo čakanje negativno vpliva na uporabniško izkušnjo. Z beleženjem sledi izvajanj agentov merite zakasnitev opravil in posameznih korakov. Agenta, ki za vse klice modela potrebuje 20 sekund, bi lahko na primer pospešili z uporabo hitrejšega modela ali vzporednim izvajanjem klicev modela.

**Stroški:** Kolikšen je strošek posameznega izvajanja agenta? Klici LLM-jev, od katerih so odvisni AI-agenti, se obračunavajo glede na število žetonov, prav tako se zaračunavajo zunanji API-ji. Pogosta uporaba orodij ali več pozivov lahko hitro poveča stroške. Če agent na primer petkrat pokliče LLM zaradi le majhne izboljšave kakovosti, morate oceniti, ali so stroški upravičeni oziroma ali bi lahko zmanjšali število klicev ali uporabili cenejši model. Spremljanje v realnem času lahko pomaga prepoznati tudi nepričakovane skoke (npr. napake, ki povzročajo prekomerno število klicev API-ja).

**Napake pri zahtevah:** Koliko zahtev agent ni uspel obdelati? To lahko vključuje napake API-ja ali neuspele klice orodij. Da bo vaš agent v produkciji odpornejši na takšne težave, lahko nastavite nadomestne možnosti ali ponovne poskuse. Če na primer ponudnik LLM A ne deluje, preklopite na ponudnika LLM B kot rezervno možnost.

**Povratne informacije uporabnikov:** Neposredno ocenjevanje uporabnikov prinaša dragocene vpoglede. To lahko vključuje izrecne ocene (👍 palec gor/👎 palec dol, ⭐ od 1 do 5 zvezdic) ali besedilne komentarje. Dosledne negativne povratne informacije bi vas morale opozoriti, saj kažejo, da agent ne deluje po pričakovanjih. 

**Posredne povratne informacije uporabnikov:** Vedenje uporabnikov zagotavlja posredne povratne informacije tudi brez izrecnih ocen. To lahko vključuje takojšnje preoblikovanje vprašanja, ponavljajoče se poizvedbe ali klik gumba za ponovni poskus. Če uporabniki na primer večkrat zastavijo isto vprašanje, to kaže, da agent ne deluje po pričakovanjih.

**Natančnost:** Kako pogosto agent ustvari pravilne ali zaželene rezultate? Opredelitev natančnosti se razlikuje (npr. pravilnost reševanja problemov, natančnost pridobivanja informacij, zadovoljstvo uporabnikov). Najprej določite, kako je videti uspeh vašega agenta. Natančnost lahko spremljate z avtomatiziranimi preverjanji, ocenami vrednotenja ali oznakami dokončanja opravil. Sledi lahko na primer označite kot »uspešne« ali »neuspešne«. 

**Metrike avtomatiziranega vrednotenja:** Nastavite lahko tudi avtomatizirano vrednotenje. Izhod agenta lahko na primer ocenite z LLM-jem, denimo glede na to, ali je koristen in natančen. Obstaja tudi več odprtokodnih knjižnic, ki vam pomagajo oceniti različne vidike agenta. Npr. [RAGAS](https://docs.ragas.io/) za agente RAG ali [LLM Guard](https://github.com/protectai/llm-guard) za zaznavanje škodljivega jezika ali vstavljanja pozivov. 

V praksi kombinacija teh metrik najbolje pokrije različne vidike stanja AI-agenta. V tem poglavju [primer zvezka](./code_samples/10-expense_claim-demo.ipynb), vam bomo pokazali, kako so te metrike videti na konkretnih primerih, najprej pa si bomo ogledali, kako je videti običajen potek vrednotenja.

## Instrumentiranje agenta

Za zbiranje podatkov o sledenju boste morali instrumentirati svojo kodo. Cilj je instrumentirati kodo agenta, da ustvarja sledi in metrike, ki jih je mogoče zajeti, obdelati in prikazati na platformi za opazljivost.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se je uveljavil kot industrijski standard za opazljivost LLM-jev. Zagotavlja nabor API-jev, SDK-jev in orodij za ustvarjanje, zbiranje in izvažanje telemetričnih podatkov. 

Obstaja veliko knjižnic za instrumentiranje, ki ovijejo obstoječa ogrodja agentov in olajšajo izvažanje razponov OpenTelemetry v orodje za opazljivost. Microsoft Agent Framework je z OpenTelemetry združljiv že izvorno. Spodaj je primer instrumentiranja agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Ta [primer zvezka](./code_samples/10-expense_claim-demo.ipynb) v tem poglavju bo prikazal, kako instrumentirati svojega agenta MAF.

**Ročno ustvarjanje razponov:** Knjižnice za instrumentiranje zagotavljajo dobro osnovo, vendar so pogosto potrebne podrobnejše informacije ali informacije po meri. Ročno lahko ustvarite razpone in dodate logiko aplikacije po meri. Še pomembneje je, da lahko samodejno ali ročno ustvarjene razpone obogatite z atributi po meri (znanimi tudi kot oznake ali metapodatki). Ti atributi lahko vključujejo podatke, specifične za poslovno področje, vmesne izračune ali katerikoli kontekst, ki bi bil lahko uporaben pri odpravljanju napak ali analizi, na primer `user_id`, `session_id`, ali `model_version`.

Primer ročnega ustvarjanja sledi in razponov z uporabo [paketa Langfuse Python SDK](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Vrednotenje agentov

Opazljivost nam zagotavlja metrike, vrednotenje pa je postopek analize teh podatkov (in izvajanja preizkusov) z namenom ugotoviti, kako dobro deluje AI-agent in kako ga je mogoče izboljšati. Z drugimi besedami: ko imate te sledi in metrike, kako jih uporabite za ocenjevanje agenta in sprejemanje odločitev? 

Redno vrednotenje je pomembno, ker so AI-agenti pogosto nedeterministični in se lahko spreminjajo (zaradi posodobitev ali spreminjanja vedenja modela) – brez vrednotenja ne bi vedeli, ali vaš »pametni agent« res dobro opravlja svoje delo ali pa se je njegovo delovanje poslabšalo.

Obstajata dve kategoriji vrednotenja AI-agentov: **spletno vrednotenje** in **vrednotenje brez povezave**. Obe vrsti sta koristni in se dopolnjujeta. Običajno začnemo z vrednotenjem brez povezave, saj je to najmanjši nujni korak pred uvedbo katerega koli agenta.

### Vrednotenje brez povezave

![Elementi nabora podatkov v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Pri tem agentovo delovanje vrednotite v nadzorovanem okolju, običajno z uporabo testnih naborov podatkov in ne poizvedb uporabnikov v živo. Uporabite kurirane nabore podatkov, pri katerih poznate pričakovani rezultat ali pravilno vedenje, nato pa na njih zaženete agenta. 

Če ste na primer izdelali agenta za matematične besedilne naloge, bi lahko imeli [testni nabor podatkov](https://huggingface.co/datasets/openai/gsm8k) s 100 nalogami z znanimi odgovori. Vrednotenje brez povezave se pogosto izvaja med razvojem (in je lahko del cevovodov CI/CD) za preverjanje izboljšav ali preprečevanje poslabšanja delovanja. Prednost je, da je vrednotenje **ponovljivo in omogoča pridobivanje jasnih metrik natančnosti, saj poznate pravilne rezultate**. Poizvedbe uporabnikov lahko tudi simulirate in odzive agenta primerjate z idealnimi odgovori ali uporabite zgoraj opisane avtomatizirane metrike. 

Ključni izziv pri vrednotenju brez povezave je zagotoviti, da je testni nabor podatkov celovit in še vedno ustrezen – agent se lahko dobro odreže na nespremenjenem testnem naboru, v produkciji pa naleti na povsem drugačne poizvedbe. Zato testne nabore redno posodabljajte z novimi robnimi primeri in primeri, ki odražajo resnične scenarije​. Koristna je kombinacija majhnih primerov za »hiter preizkus« in večjih naborov za vrednotenje: majhni nabori za hitra preverjanja, večji pa za širše metrike zmogljivosti​.﻿

### Spletno vrednotenje 

![Pregled metrik opazljivosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

To pomeni vrednotenje agenta v živem okolju, v resničnem svetu, tj. med dejansko uporabo v produkciji. Spletno vrednotenje vključuje spremljanje delovanja agenta pri resničnih interakcijah z uporabniki in neprekinjeno analizo rezultatov. 

Spremljate lahko na primer stopnje uspešnosti, ocene zadovoljstva uporabnikov ali druge metrike pri prometu v živo. Prednost spletnega vrednotenja je, da **zajame stvari, ki jih v laboratorijskem okolju morda ne bi predvideli** – sčasoma lahko opazujete odklon modela (če se učinkovitost agenta zmanjša zaradi spreminjanja vzorcev vhodnih podatkov) in zaznate nepričakovane poizvedbe ali situacije, ki jih ni bilo v testnih podatkih​. Tako dobite resnično sliko o vedenju agenta v praksi. 

Spletno vrednotenje pogosto vključuje zbiranje posrednih in izrecnih povratnih informacij uporabnikov, kot je opisano zgoraj, in po možnosti izvajanje senčnih preizkusov ali preizkusov/A/B (pri katerih se nova različica agenta izvaja vzporedno s staro, da ju lahko primerjamo). Izziv je, da je za interakcije v živo včasih težko pridobiti zanesljive oznake ali ocene – morda se boste morali zanesti na povratne informacije uporabnikov ali nadaljnje metrike (na primer, ali je uporabnik kliknil rezultat). 

### Kombiniranje obeh pristopov

Spletno vrednotenje in vrednotenje brez povezave se ne izključujeta; pristopa se odlično dopolnjujeta. Vpogledi iz spletnega spremljanja (npr. nove vrste uporabniških poizvedb, pri katerih agent deluje slabo) lahko pomagajo razširiti in izboljšati testne nabore podatkov za vrednotenje brez povezave. Nasprotno pa lahko agente, ki se dobro odrežejo pri testih brez povezave, z večjim zaupanjem uvedemo in spremljamo v spletnem okolju. 

Številne ekipe se odločijo za ponavljajoč se cikel: 

_vrednotenje brez povezave –> uvedba –> spletno spremljanje –> zbiranje novih primerov neuspeha –> dodajanje v nabor podatkov za vrednotenje brez povezave –> izboljševanje agenta –> ponovitev_.

## Pogoste težave

Pri uvajanju AI-agentov v produkcijo lahko naletite na različne izzive. Tukaj je nekaj pogostih težav in možnih rešitev:

| **Težava**    | **Možna rešitev**   |
| ------------- | ------------------ |
| AI-agent ne izvaja opravil dosledno | - Izboljšajte poziv, ki ga prejme AI-agent; jasno opredelite cilje.<br>- Ugotovite, kje bi pomagalo razdeliti opravila na podopravila in jih dodeliti več agentom. |
| AI-agent se ujame v neskončne zanke  | - Določite jasne pogoje za ustavitev, da bo agent vedel, kdaj naj konča postopek.<br>- Pri kompleksnih opravilih, ki zahtevajo sklepanje in načrtovanje, uporabite večji model, specializiran za sklepanje. |
| Klici orodij AI-agenta niso učinkoviti   | - Preizkusite in preverite izhod orodja zunaj sistema agenta.<br>- Izboljšajte določene parametre, pozive in poimenovanja orodij.  |
| Večagentski sistem ne deluje dosledno | - Izboljšajte pozive za posamezne agente in zagotovite, da so specifični ter se med seboj razlikujejo.<br>- Z uporabo agenta za »usmerjanje« ali nadzornega agenta zgradite hierarhični sistem, ki določi, kateri agent je najprimernejši. |

Številne od teh težav lahko učinkoviteje prepoznate, če je vzpostavljena opazljivost. Sledi in metrike, o katerih smo govorili zgoraj, pomagajo natančno določiti, kje v poteku dela agenta se pojavijo težave, zato sta odpravljanje napak in optimizacija veliko učinkovitejša.

## Upravljanje stroškov

Tukaj je nekaj strategij za obvladovanje stroškov pri uvajanju AI-agentov v produkcijo:

**Uporaba manjših modelov:** Majhni jezikovni modeli (SLMs) se lahko dobro obnesejo pri nekaterih primerih uporabe agentov in znatno zmanjšajo stroške. Kot smo že omenili, je vzpostavitev sistema za vrednotenje, s katerim lahko določite in primerjate zmogljivost z večjimi modeli, najboljši način za ugotavljanje, kako dobro se bo SLM obnesel pri vašem primeru uporabe. Razmislite o uporabi SLM-jev za preprostejša opravila, kot sta razvrščanje namenov ali pridobivanje parametrov, večje modele pa prihranite za zahtevno sklepanje.

**Uporaba usmerjevalnega modela:** Podobna strategija je uporaba različnih modelov različnih velikosti. Uporabite lahko LLM,/SLM ali brezstrežniško funkcijo za usmerjanje zahtev glede na njihovo kompleksnost do najprimernejših modelov. Tako boste zmanjšali stroške in hkrati zagotovili ustrezno zmogljivost pri pravih opravilih. Preproste poizvedbe lahko na primer usmerite k manjšim, hitrejšim modelom, drage velike modele pa uporabite le za zahtevno sklepanje.

**Predpomnjenje odgovorov:** Dober način za zmanjšanje števila podobnih zahtev je prepoznavanje pogostih zahtev in opravil ter priprava odgovorov, še preden zahteve pridejo do vašega agentskega sistema. Lahko uvedete tudi postopek, ki z uporabo preprostejših modelov umetne inteligence ugotovi, kako podobna je zahteva zahtevam v predpomnilniku. Ta strategija lahko znatno zmanjša stroške pri pogosto zastavljenih vprašanjih ali običajnih potekih dela.

## Oglejmo si, kako to deluje v praksi

Za zagon [evalvacijskega zvezka Foundry](./code_samples/10-python-agent-framework.ipynb), dokončajte [nastavitev tečaja](../00-course-setup/README.md#verify-your-setup). Ocenjevalnik uporablja isto uvedbo modela in ne potrebuje zunanje storitve za telemetrijo.

V [vzorčnem zvezku tega razdelka](./code_samples/10-expense_claim-demo.ipynb)si bomo ogledali primere uporabe orodij za opazljivost pri spremljanju in vrednotenju agenta.


### Imate še vprašanja o agentih umetne inteligence v produkciji?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) in spoznajte druge udeležence, udeležite se govorilnih ur ter dobite odgovore na vprašanja o agentih umetne inteligence.

## Ste pripravljeni na uvedbo?

Zdaj veste, kako opazovati agenta s sledmi, razponi in metrikami ter kako ga vrednotiti brez povezave in na spletu. Te zamisli se nadgrajujejo v poznejših lekcijah, med drugim v lekciji 16 o uvajanju v velikem obsegu. Če želite ločen, celovit tečaj, ki združuje prakse za produkcijo pri enem agentu, si oglejte:

**[Ustvarjanje agentov umetne inteligence od začetka do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je zasnovan tako, da ga opravite po vrsti, pri čemer uporablja en primer: agenta **za uvajanje razvijalcev**. Tega agenta popelje skozi celoten življenjski cikel:

- **Načrtovanje**, nato **izgradnja** z ogrodjem Microsoft Agent Framework.
- **Vrednotenje** v okolju Microsoft Foundry z uporabo zamisli o vrednotenju brez povezave in na spletu iz te lekcije.
- **Uvajanje** kot gostujočega agenta in priprava na produkcijo: upravljanje, pomnilnik, zbirka orodij prek MCP in A2A.

Ta tečaj predstavlja koncepte za produkcijo v več lekcijah, tečaj Od začetka do produkcije pa jih združuje v celovito pot z enim agentom.

## Prejšnja lekcija

[Oblikovalski vzorec metakognicije](../09-metacognition/README.md)

## Naslednja lekcija

[Agentski protokoli](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->