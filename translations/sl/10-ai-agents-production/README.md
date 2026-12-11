# AI-agenti v produkciji: opazljivost in vrednotenje

[![AI-agenti v produkciji](../../../translated_images/sl/lesson-10-thumbnail.2b79a30773db093e.webp)](https://youtu.be/l4TP6IyJxmQ?si=reGOyeqjxFevyDq9)

Ko se AI-agentI iz eksperimentalnih prototipov razvijajo v aplikacije za resnično uporabo, postane pomembno, da lahko razumemo njihovo vedenje, spremljamo njihovo zmogljivost in sistematično vrednotimo njihove rezultate.

## Učni cilji

Po zaključku te lekcije boste znali/razumeti:
- Osnovne koncepte opazljivosti in vrednotenja agentov
- Tehnike za izboljšanje zmogljivosti, stroškovne učinkovitosti in učinkovitosti agentov
- Kaj in kako sistematično vrednotiti pri svojih AI-agentih
- Kako nadzorovati stroške pri uvajanju AI-agentov v produkcijo
- Kako instrumentirati agente, izdelane z ogrodjem Microsoft Agent Framework

Cilj je, da pridobite znanje za preoblikovanje svojih agentov, ki delujejo kot »črne skrinjice«, v pregledne, obvladljive in zanesljive sisteme.

_**Opomba:** Pomembno je, da uvedete varne in zaupanja vredne AI-agente. Oglejte si tudi lekcijo [Izdelava zaupanja vrednih AI-agentov](../06-building-trustworthy-agents/README.md) .._

## Sledi in razponi

Orodja za opazljivost, kot sta [Langfuse](https://langfuse.com/) ali [Microsoft Foundry](https://learn.microsoft.com/azure/foundry/what-is-foundry) , običajno predstavijo izvajanje agenta kot sledi in razpone.

- **Sled** predstavlja celotno nalogo agenta od začetka do konca (na primer obravnavo uporabniške poizvedbe).
- **Razponi** so posamezni koraki znotraj sledi (na primer klic jezikovnega modela ali pridobivanje podatkov).

![Drevo sledi v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/trace-tree.png)
<!-- Image URL retained for illustration purposes -->

Brez opazljivosti je lahko AI-agent videti kot »črna skrinjica« – njegovo notranje stanje in sklepanje sta nepregledna, zato je težko diagnosticirati težave ali optimizirati zmogljivost. Z opazljivostjo agenti postanejo »steklene skrinjice« in ponujajo preglednost, ki je ključna za vzpostavljanje zaupanja ter zagotavljanje, da delujejo po pričakovanjih. 

## Zakaj je opazljivost pomembna v produkcijskih okoljih

Prehod AI-agentov v produkcijska okolja prinaša nove izzive in zahteve. Opazljivost ni več zgolj »dobrodošla možnost«, temveč ključna zmožnost:

*   **Odpravljanje napak in analiza temeljnega vzroka**: Ko agent odpove ali ustvari nepričakovan rezultat, orodja za opazljivost zagotovijo sledi, s katerimi lahko natančno določite vir napake. To je še posebej pomembno pri kompleksnih agentih, ki lahko vključujejo več klicev LLM, interakcije z orodji in pogojno logiko.
*   **Upravljanje zakasnitev in stroškov**: AI-agenti se pogosto zanašajo na LLM-je in druge zunanje API-je, ki se obračunavajo glede na število žetonov ali klicev. Opazljivost omogoča natančno spremljanje teh klicev in pomaga prepoznati operacije, ki so pretirano počasne ali drage. Ekipe lahko tako optimizirajo pozive, izberejo učinkovitejše modele ali preoblikujejo poteke dela, da obvladujejo operativne stroške in zagotovijo dobro uporabniško izkušnjo.
*   **Zaupanje, varnost in skladnost**: V številnih aplikacijah je pomembno zagotoviti, da se agenti vedejo varno in etično. Opazljivost zagotavlja revizijsko sled dejanj in odločitev agenta. Z njo lahko zaznate in omilite težave, kot so vbrizgavanje pozivov, ustvarjanje škodljive vsebine ali neustrezno ravnanje z osebnimi podatki (PII). Sledi lahko na primer pregledate, da ugotovite, zakaj je agent podal določen odgovor ali uporabil določeno orodje.
*   **Zanke nenehnih izboljšav**: Podatki o opazljivosti so temelj iterativnega razvojnega procesa. S spremljanjem delovanja agentov v resničnem svetu lahko ekipe prepoznajo področja za izboljšave, zberejo podatke za dodatno učenje modelov in preverijo vpliv sprememb. Tako nastane povratna zanka, v kateri ugotovitve iz sprotnega vrednotenja v produkciji usmerjajo eksperimentiranje in izboljšave brez povezave, kar postopoma izboljšuje zmogljivost agenta.

## Ključne metrike za spremljanje

Za spremljanje in razumevanje vedenja agenta je treba spremljati različne metrike in signale. Čeprav se konkretne metrike lahko razlikujejo glede na namen agenta, so nekatere pomembne za vse.

Tukaj je nekaj najpogostejših metrik, ki jih spremljajo orodja za opazljivost:

**Zakasnitev:** Kako hitro se agent odzove? Dolgo čakanje negativno vpliva na uporabniško izkušnjo. Z beleženjem izvajanj agenta izmerite zakasnitev pri opravilih in posameznih korakih. Agenta, ki za vse klice modela potrebuje 20 sekund, bi lahko na primer pospešili z uporabo hitrejšega modela ali vzporednim izvajanjem klicev modela.

**Stroški:** Kolikšen je strošek posameznega izvajanja agenta? AI-agenti se zanašajo na klice LLM, ki se obračunavajo glede na število žetonov, ali na zunanje API-je. Pogosta uporaba orodij ali več pozivov lahko stroške hitro poveča. Če agent na primer petkrat pokliče LLM, da bi dosegel le malenkost boljšo kakovost, morate presoditi, ali je strošek upravičen oziroma ali lahko zmanjšate število klicev ali uporabite cenejši model. Spremljanje v realnem času lahko pomaga prepoznati tudi nepričakovane skoke (npr. napake, ki povzročajo prekomerno število klicev API-ja).

**Napake zahtev:** Koliko zahtev agentu ni uspelo obdelati? To lahko vključuje napake API-ja ali neuspešne klice orodij. Da bo vaš agent v produkciji odpornejši na te težave, lahko nastavite nadomestne možnosti ali ponovne poskuse. Če na primer ponudnik LLM A ne deluje, preklopite na ponudnika LLM B kot rezervo.

**Povratne informacije uporabnikov:** Neposredno ocenjevanje s strani uporabnikov prinaša dragocene vpoglede. To lahko vključuje izrecne ocene (👍 všeč mi je/👎 ni mi všeč, ⭐ 1–5 zvezdic) ali besedilne komentarje. Stalno negativne povratne informacije bi vas morale opozoriti, saj kažejo, da agent ne deluje po pričakovanjih. 

**Posredne povratne informacije uporabnikov:** Vedenje uporabnikov zagotavlja posredne povratne informacije tudi brez izrecnih ocen. To lahko vključuje takojšnje preoblikovanje vprašanja, ponavljajoče se poizvedbe ali klik na gumb za ponovni poskus. Če uporabniki na primer večkrat zastavijo isto vprašanje, je to znak, da agent ne deluje po pričakovanjih.

**Natančnost:** Kako pogosto agent ustvari pravilne ali zaželene rezultate? Opredelitve natančnosti se razlikujejo (npr. pravilnost reševanja problemov, natančnost iskanja informacij, zadovoljstvo uporabnikov). Najprej opredelite, kako je videti uspeh vašega agenta. Natančnost lahko spremljate z avtomatiziranimi preverjanji, ocenami vrednotenja ali oznakami dokončanja nalog. Sledi lahko na primer označite kot »uspešne« ali »neuspešne«. 

**Metrike avtomatiziranega vrednotenja:** Nastavite lahko tudi avtomatizirano vrednotenje. Rezultat agenta lahko na primer ocenite z LLM-jem in preverite, ali je koristen, natančen ali ne. Na voljo je tudi več odprtokodnih knjižnic, ki pomagajo oceniti različne vidike agenta. Na primer [RAGAS](https://docs.ragas.io/) za agente RAG ali [LLM Guard](https://github.com/protectai/llm-guard) za zaznavanje škodljivega jezika ali vbrizgavanja pozivov. 

V praksi kombinacija teh metrik najbolje zajame stanje AI-agenta. V tem poglavju [primer v zvezku](./code_samples/10-expense_claim-demo.ipynb)vam bomo pokazali, kako so te metrike videti na konkretnih primerih, najprej pa si bomo ogledali, kako je videti običajen potek vrednotenja.

## Instrumentiranje agenta

Za zbiranje podatkov o sledenju morate instrumentirati svojo kodo. Cilj je instrumentirati kodo agenta tako, da ustvarja sledi in metrike, ki jih lahko platforma za opazljivost zajame, obdela in prikaže.

**OpenTelemetry (OTel):** [OpenTelemetry](https://opentelemetry.io/) se je uveljavil kot industrijski standard za opazljivost LLM-jev. Ponuja nabor API-jev, SDK-jev in orodij za ustvarjanje, zbiranje in izvažanje telemetrijskih podatkov. 

Številne knjižnice za instrumentiranje ovijejo obstoječa ogrodja agentov in omogočajo preprost izvoz razponov OpenTelemetry v orodje za opazljivost. Microsoft Agent Framework izvorno podpira OpenTelemetry. Spodaj je prikazano, kako instrumentirati agenta MAF:

```python
from agent_framework.observability import get_tracer, get_meter

tracer = get_tracer()
meter = get_meter()

with tracer.start_as_current_span("agent_run"):
    # Agent execution is traced automatically
    pass
```

Zvezek [s primerom](./code_samples/10-expense_claim-demo.ipynb) v tem poglavju prikazuje, kako instrumentirati agenta MAF.

**Ročno ustvarjanje razponov:** Knjižnice za instrumentiranje so dobro izhodišče, vendar so pogosto potrebne podrobnejše ali prilagojene informacije. Razpone lahko ustvarite ročno in dodate lastno aplikacijsko logiko. Še pomembneje pa je, da lahko samodejno ali ročno ustvarjene razpone obogatite z atributi po meri (znanimi tudi kot oznake ali metapodatki). Ti atributi lahko vključujejo podatke, specifične za poslovno področje, vmesne izračune ali poljubni kontekst, ki je lahko uporaben pri odpravljanju napak ali analizi, na primer `user_id`, `session_id`, ali `model_version`.

Primer ročnega ustvarjanja sledi in razponov s [SDK-jem Langfuse za Python](https://langfuse.com/docs/sdk/python/sdk-v3): 

```python
from langfuse import get_client
 
langfuse = get_client()
 
span = langfuse.start_span(name="my-span")
 
span.end()
```

## Vrednotenje agentov

Opazljivost nam zagotavlja metrike, vrednotenje pa je postopek analiziranja teh podatkov (in izvajanja preizkusov) za ugotavljanje, kako dobro deluje AI-agent in kako ga je mogoče izboljšati. Z drugimi besedami, ko imate te sledi in metrike, kako jih uporabite za oceno agenta in sprejemanje odločitev? 

Redno vrednotenje je pomembno, ker AI-agenti pogosto niso deterministični in se lahko spreminjajo (zaradi posodobitev ali spreminjanja vedenja modela) – brez vrednotenja ne bi vedeli, ali vaš »pametni agent« dobro opravlja svoje delo ali pa se je njegovo delovanje poslabšalo.

Obstajata dve vrsti vrednotenja AI-agentov: **sprotno vrednotenje** in **vrednotenje brez povezave**. Obe vrsti sta koristni in se dopolnjujeta. Običajno začnemo z vrednotenjem brez povezave, saj je to najmanjši nujni korak pred uvedbo katerega koli agenta.

### Vrednotenje brez povezave

![Elementi nabora podatkov v Langfuse](https://langfuse.com/images/cookbook/example-autogen-evaluation/example-dataset.png)

Pri tem agentovo delovanje ocenjujemo v nadzorovanem okolju, običajno z uporabo testnih naborov podatkov in ne poizvedb resničnih uporabnikov. Uporabimo izbrane nabore podatkov, pri katerih poznamo pričakovani rezultat ali pravilno vedenje, nato pa na njih zaženemo agenta. 

Če ste na primer izdelali agenta za besedilne matematične naloge, lahko pripravite [testni nabor podatkov](https://huggingface.co/datasets/openai/gsm8k) s 100 nalogami z znanimi odgovori. Vrednotenje brez povezave se pogosto izvaja med razvojem (in je lahko del cevovodov CI/CD) za preverjanje izboljšav ali preprečevanje nazadovanja. Prednost je, da je postopek **ponovljiv in da lahko dobite jasne metrike natančnosti, saj poznate pravilne rezultate**. Poizvedbe uporabnikov lahko tudi simulirate in odzive agenta primerjate z idealnimi odgovori ali uporabite zgoraj opisane avtomatizirane metrike. 

Ključni izziv pri vrednotenju brez povezave je zagotoviti, da je testni nabor podatkov celovit in še vedno ustrezen – agent se lahko dobro odreže na nespremenljivem testnem naboru, v produkciji pa naleti na povsem drugačne poizvedbe. Zato posodabljajte testne nabore z novimi robnimi primeri in primeri, ki odražajo resnične scenarije. Koristna je kombinacija manjših »dimnih testov« in večjih naborov za vrednotenje: manjši nabori za hitra preverjanja, večji pa za širše metrike zmogljivosti.

### Sprotno vrednotenje 

![Pregled metrik opazljivosti](https://langfuse.com/images/cookbook/example-autogen-evaluation/dashboard.png)

To pomeni vrednotenje agenta v okolju za resnično uporabo, torej med dejansko uporabo v produkciji. Sprotno vrednotenje vključuje spremljanje delovanja agenta pri resničnih interakcijah z uporabniki in neprekinjeno analiziranje rezultatov. 

Spremljate lahko na primer stopnje uspešnosti, ocene zadovoljstva uporabnikov ali druge metrike pri prometu v živo. Prednost sprotnega vrednotenja je, da **zajame tudi pojave, ki jih v laboratorijskem okolju morda ne bi predvideli** – sčasoma lahko opazujete odklon modela (če se učinkovitost agenta zmanjša zaradi sprememb vzorcev vhodnih podatkov) in zaznate nepričakovane poizvedbe ali situacije, ki jih ni bilo v vaših testnih podatkih. Tako dobite resnično sliko vedenja agenta v praksi. 

Sprotno vrednotenje pogosto vključuje zbiranje posrednih in izrecnih povratnih informacij uporabnikov, kot smo že omenili, ter po možnosti izvajanje vzporednih preizkusov ali preizkusov A/B (pri katerih se nova različica agenta izvaja vzporedno s staro, da ju lahko primerjate). Izziv je, da je pri interakcijah v živo težko pridobiti zanesljive oznake ali ocene – morda se boste morali zanesti na povratne informacije uporabnikov ali nadaljnje metrike (na primer, ali je uporabnik kliknil rezultat). 

### Združevanje obeh pristopov

Sprotno vrednotenje in vrednotenje brez povezave se ne izključujeta, temveč se odlično dopolnjujeta. Ugotovitve iz sprotnega spremljanja (npr. nove vrste uporabniških poizvedb, pri katerih je agent neuspešen) lahko uporabite za razširitev in izboljšanje testnih naborov podatkov za vrednotenje brez povezave. Nasprotno pa lahko agente, ki se dobro odrežejo pri testih brez povezave, samozavestneje uvedete in spremljate v živo. 

Številne ekipe dejansko uporabljajo naslednji krog: 

_vrednotenje brez povezave –> uvedba –> sprotno spremljanje –> zbiranje novih primerov napak –> dodajanje v nabor podatkov za vrednotenje brez povezave –> izboljšanje agenta –> ponovitev_.

## Pogoste težave

Pri uvajanju AI-agentov v produkcijo lahko naletite na različne izzive. Tukaj je nekaj pogostih težav in možnih rešitev:

| **Težava**    | **Možna rešitev**   |
| ------------- | ------------------ |
| AI-agent nalog ne izvaja dosledno | - Izboljšajte poziv za AI-agenta in jasno opredelite cilje.<br>- Ugotovite, kje bi pomagalo razdeliti naloge na podnaloge in jih dodeliti več agentom. |
| AI-agent se zatakne v neskončnih zankah  | - Poskrbite za jasne pogoje in merila za zaključek, da bo agent vedel, kdaj mora ustaviti postopek.<br>- Pri kompleksnih nalogah, ki zahtevajo sklepanje in načrtovanje, uporabite večji model, specializiran za sklepanje. |
| Klici orodij AI-agenta ne delujejo dobro   | - Preizkusite in preverite izhod orodja zunaj sistema agenta.<br>- Izboljšajte določene parametre, pozive in poimenovanje orodij.  |
| Sistem z več agenti ne deluje dosledno | - Izboljšajte pozive za posamezne agente in poskrbite, da bodo specifični ter med seboj različni.<br>- Vzpostavite hierarhični sistem z usmerjevalnim ali nadzornim agentom, ki določa, kateri agent je najprimernejši. |

Številne od teh težav lažje prepoznate, če imate vzpostavljeno opazljivost. Obravnavane sledi in metrike pomagajo natančno določiti, kje v poteku dela agenta se pojavijo težave, zato sta odpravljanje napak in optimizacija veliko učinkovitejša.

## Upravljanje stroškov

Tukaj je nekaj strategij za upravljanje stroškov pri uvajanju AI-agentov v produkcijo:

**Uporaba manjših modelov:** Majhni jezikovni modeli (SLM) se lahko dobro obnesejo pri nekaterih agentskih primerih uporabe in znatno zmanjšajo stroške. Kot smo že omenili, je najboljši način za razumevanje, kako dobro se bo SLM obnesel pri vašem primeru uporabe, vzpostavitev evalvacijskega sistema za določanje in primerjavo učinkovitosti z večjimi modeli. Razmislite o uporabi SLM-jev za preprostejša opravila, kot sta klasifikacija namenov ali pridobivanje parametrov, večje modele pa prihranite za kompleksno sklepanje.

**Uporaba usmerjevalnega modela:** Podobna strategija je uporaba različnih modelov in velikosti. Za usmerjanje zahtev glede na njihovo kompleksnost k najprimernejšim modelom lahko uporabite LLM/SLM ali brezstrežniško funkcijo. Tako boste zmanjšali stroške in hkrati zagotovili ustrezno učinkovitost pri pravih opravilih. Preproste poizvedbe lahko na primer usmerite k manjšim in hitrejšim modelom, drage velike modele pa uporabite le za kompleksna opravila sklepanja.

**Predpomnjenje odgovorov:** Dober način za zmanjšanje števila podobnih zahtev je prepoznavanje pogostih zahtev in opravil ter priprava odgovorov nanje, še preden dosežejo vaš agentski sistem. Uvedete lahko tudi postopek, ki z uporabo preprostejših modelov UI ugotovi, kako podobna je zahteva zahtevam v predpomnilniku. Ta strategija lahko znatno zmanjša stroške pri pogosto zastavljenih vprašanjih ali pogostih potekih dela.

## Poglejmo, kako to deluje v praksi

Za zagon [zvezka za evalvacijo Foundry](./code_samples/10-python-agent-framework.ipynb), dokončajte [nastavitev tečaja](../00-course-setup/README.md#verify-your-setup). Njegov evalvator uporablja isto uvedbo modela in ne potrebuje zunanje storitve za telemetrijo.

V [vzorčnem zvezku tega razdelka](./code_samples/10-expense_claim-demo.ipynb)si bomo ogledali primere uporabe orodij za opazljivost za spremljanje in evalvacijo našega agenta.


### Imate še vprašanja o agentih UI v produkciji?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) , kjer boste spoznali druge udeležence, se udeležili uradnih ur in dobili odgovore na vprašanja o agentih UI.

## Ste pripravljeni na izdajo?

Zdaj veste, kako opazovati agenta s sledmi, razponi in metrikami ter kako ga evalvirati brez povezave in v živo. Te zamisli se nadgrajujejo v poznejših lekcijah, med drugim v lekciji 16 o uvajanju v velikem obsegu. Če želite ločen celovit tečaj, ki na enem agentu združuje produkcijske prakse, si oglejte:

**[Gradnja agentov UI od začetka do produkcije](https://github.com/microsoft/Building-AI-Agents-From-Zero-To-Production)** je zasnovan tako, da ga opravite po vrsti, pri čemer uporablja en primer: agenta za **uvajanje razvijalcev**. Agenta popelje skozi celoten življenjski cikel:

- **Načrtovanje**, in nato **izdelava** z Microsoft Agent Framework.
- **Evalvacija** v Microsoft Foundry, pri čemer uporabi zamisli iz te lekcije o evalvaciji brez povezave in v živo.
- **Uvajanje** v obliki gostovanega agenta in priprava na produkcijo: upravljanje, pomnilnik, zbirka orodij prek MCP in A2A.

Ta tečaj predstavlja produkcijske koncepte v več lekcijah, tečaj Zero To Production pa jih združuje v celovito pot z enim agentom.

## Prejšnja lekcija

[Oblikovalski vzorec metakognicije](../09-metacognition/README.md)

## Naslednja lekcija

[Agentski protokoli](../11-agentic-protocols/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->