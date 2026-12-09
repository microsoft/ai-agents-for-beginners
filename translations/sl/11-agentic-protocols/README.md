# Uporaba agentnih protokolov (MCP, A2A in NLWeb)

[![Agentni protokoli](../../../translated_images/sl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Z vse pogostejšo uporabo agentov umetne inteligence narašča tudi potreba po protokolih, ki zagotavljajo standardizacijo, varnost in podporo odprtim inovacijam. V tej lekciji bomo obravnavali 3 protokole, ki želijo zadovoljiti to potrebo – Model Context Protocol (MCP), Agent to Agent (A2A) in Natural Language Web (NLWeb).

## Uvod

V tej lekciji bomo obravnavali:

• Kako **MCP** agentom umetne inteligence omogoča dostop do zunanjih orodij in podatkov za izvajanje uporabniških opravil.

•  Kako **A2A** omogoča komunikacijo in sodelovanje med različnimi agenti umetne inteligence.

• Kako **NLWeb** na katero koli spletno mesto prinaša vmesnike za naravni jezik, ki agentom umetne inteligence omogočajo odkrivanje vsebine in interakcijo z njo.

## Cilji učenja

• **Prepoznati** osrednji namen in prednosti MCP, A2A in NLWeb v kontekstu agentov umetne inteligence.

• **Pojasniti**, kako vsak protokol omogoča komunikacijo in interakcijo med LLM-ji, orodji in drugimi agenti.

• **Prepoznati** različne vloge, ki jih ima vsak protokol pri gradnji kompleksnih agentnih sistemov.

## Model Context Protocol

**Model Context Protocol (MCP)** je odprt standard, ki aplikacijam zagotavlja standardiziran način zagotavljanja konteksta in orodij za LLM-je. To omogoča »univerzalni vmesnik« za različne vire podatkov in orodja, s katerimi se agenti umetne inteligence lahko povežejo na dosleden način.

Oglejmo si komponente MCP, prednosti v primerjavi z neposredno uporabo API-jev in primer, kako bi lahko agenti umetne inteligence uporabljali strežnik MCP.

### Osrednje komponente MCP

MCP deluje po **arhitekturi odjemalec-strežnik**, njegove osrednje komponente pa so:

• **Gostitelji** so aplikacije LLM (na primer urejevalnik kode, kot je VSCode), ki vzpostavijo povezave s strežnikom MCP.

• **Odjemalci** so komponente v gostiteljski aplikaciji, ki vzdržujejo povezave ena na ena s strežniki.

• **Strežniki** so lahki programi, ki izpostavljajo določene zmogljivosti.

Protokol vključuje tri osrednje primitive, ki predstavljajo zmogljivosti strežnika MCP:

• **Orodja**: To so posamezna dejanja ali funkcije, ki jih lahko pokliče agent umetne inteligence za izvedbo dejanja. Na primer, vremenska storitev lahko izpostavi orodje »pridobi vreme«, strežnik za e-trgovino pa orodje »kupi izdelek«. Strežniki MCP v seznamu zmogljivosti objavijo ime, opis in shemo vhodnih/izhodnih podatkov vsakega orodja.

• **Viri**: To so elementi podatkov ali dokumenti, namenjeni samo branju, ki jih lahko zagotovi strežnik MCP, odjemalci pa jih lahko pridobijo na zahtevo. Primeri so vsebine datotek, zapisi v zbirkah podatkov ali dnevniške datoteke. Viri so lahko besedilni (na primer koda ali JSON) ali binarni (na primer slike ali PDF-ji).

• **Pozivi**: To so vnaprej določene predloge, ki ponujajo predlagane pozive in omogočajo kompleksnejše poteke dela.

### Prednosti MCP

MCP agentom umetne inteligence ponuja pomembne prednosti:

• **Dinamično odkrivanje orodij**: Agenti lahko dinamično prejmejo seznam razpoložljivih orodij strežnika skupaj z opisi njihovega delovanja. To se razlikuje od tradicionalnih API-jev, pri katerih so za integracije pogosto potrebne statične programske prilagoditve, zato je treba kodo posodobiti ob vsaki spremembi API-ja. MCP omogoča pristop »integriraj enkrat«, kar zagotavlja večjo prilagodljivost.

• **Interoperabilnost med LLM-ji**: MCP deluje z različnimi LLM-ji, kar omogoča prilagodljivost pri zamenjavi temeljnih modelov za oceno njihove zmogljivosti.

• **Standardizirana varnost**: MCP vključuje standardno metodo preverjanja pristnosti, ki izboljšuje razširljivost pri dodajanju dostopa do dodatnih strežnikov MCP. To je preprosteje kot upravljanje različnih ključev in načinov preverjanja pristnosti za različne tradicionalne API-je.

### Primer MCP

![Diagram MCP](../../../translated_images/sl/mcp-diagram.e4ca1cbd551444a1.webp)

Predstavljajte si, da želi uporabnik z uporabo pomočnika umetne inteligence, ki ga poganja MCP, rezervirati let.

1. **Povezava**: Pomočnik umetne inteligence (odjemalec MCP) se poveže s strežnikom MCP, ki ga zagotavlja letalska družba.

2. **Odkrivanje orodij**: Odjemalec vpraša strežnik MCP letalske družbe: »Katera orodja so na voljo?« Strežnik odgovori z orodji, kot sta »poišči lete« in »rezerviraj lete«.

3. **Klic orodja**: Nato pomočnika umetne inteligence prosite: »Poišči let iz Portlanda v Honolulu.« Pomočnik umetne inteligence z uporabo svojega LLM-ja prepozna, da mora poklicati orodje »poišči lete«, in strežniku MCP posreduje ustrezne parametre (kraj odhoda, cilj).

4. **Izvedba in odgovor**: Strežnik MCP, ki deluje kot ovoj, izvede dejanski klic notranjega API-ja letalske družbe za rezervacije. Nato prejme podatke o letih (npr. podatke JSON) in jih pošlje nazaj pomočniku umetne inteligence.

5. **Nadaljnja interakcija**: Pomočnik umetne inteligence prikaže možnosti letov. Ko izberete let, lahko pomočnik na istem strežniku MCP pokliče orodje »rezerviraj let« in dokonča rezervacijo.

## Agent-to-Agent Protocol (A2A)

Medtem ko se MCP osredotoča na povezovanje LLM-jev z orodji, **protokol Agent-to-Agent (A2A)** gre korak dlje, saj omogoča komunikacijo in sodelovanje med različnimi agenti umetne inteligence. A2A povezuje agente umetne inteligence v različnih organizacijah, okoljih in tehnoloških sklopih, da lahko opravijo skupno nalogo.

Ogledali si bomo komponente in prednosti A2A ter primer njegove uporabe v naši potovalni aplikaciji.

[Beležnica travel-agent](./code_samples/11-a2a-agent-framework.ipynb) posreduje sporočila med agenti v enem procesu Python. Uporablja [standardno nastavitev tečaja](../00-course-setup/README.md), ne pa odjemalca ali strežnika A2A.

Če se želite namesto tega povezati z oddaljenim agentom A2A, v istem okolju namestite [izbirne zahteve A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt). V korenski mapi repozitorija zaženite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. S tem namestite Microsoftov predogledni adapter `agent-framework-a2a` in združljivo knjižnico protokola `a2a-sdk`. Primer odjemalca najdete v razdelku [Povezava z agentom A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python).

### Osrednje komponente A2A

A2A je osredotočen na omogočanje komunikacije med agenti in njihovega sodelovanja pri dokončanju podnaloge uporabnika. K temu prispeva vsaka komponenta protokola:

#### Kartica agenta

Podobno kot strežnik MCP deli seznam orodij, kartica agenta vsebuje:
- Ime agenta.
- **Opis splošnih nalog**, ki jih opravlja.
- **Seznam specifičnih veščin** z opisi, ki drugim agentom (ali celo uporabnikom) pomagajo razumeti, kdaj in zakaj bi želeli poklicati tega agenta.
- **Trenutni URL končne točke** agenta
- **Različico** in **zmogljivosti** agenta, na primer pretočne odgovore in potisna obvestila.

#### Izvajalnik agenta

Izvajalnik agenta je odgovoren za **posredovanje konteksta uporabnikovega klepeta oddaljenemu agentu**; oddaljeni agent ga potrebuje za razumevanje naloge, ki jo mora opraviti. V strežniku A2A agent uporablja svoj veliki jezikovni model (LLM) za razčlenjevanje dohodnih zahtev in izvajanje nalog z lastnimi notranjimi orodji.

#### Artefakt

Ko oddaljeni agent opravi zahtevano nalogo, se njegov rezultat ustvari kot artefakt. Artefakt **vsebuje rezultat agentovega dela**, **opis opravljenega dela** in **besedilni kontekst**, ki se pošlje prek protokola. Ko je artefakt poslan, se povezava z oddaljenim agentom prekine, dokler je znova ne potrebujemo.

#### Čakalna vrsta dogodkov

Ta komponenta se uporablja za **obravnavo posodobitev in posredovanje sporočil**. V produkcijskih agentnih sistemih je še posebej pomembna, saj preprečuje prekinitev povezave med agenti, preden je naloga dokončana, zlasti kadar dokončanje naloge traja dlje.

### Prednosti A2A

• **Izboljšano sodelovanje**: Agentom različnih ponudnikov in platform omogoča interakcijo, izmenjavo konteksta in sodelovanje ter tako olajša nemoteno avtomatizacijo med sistemi, ki so bili tradicionalno ločeni.

• **Prilagodljivost pri izbiri modela**: Vsak agent A2A se lahko odloči, kateri LLM bo uporabljal za obravnavo zahtev, kar omogoča uporabo optimiziranih ali dodatno prilagojenih modelov za posamezne agente, v nasprotju z eno samo povezavo z LLM-jem v nekaterih scenarijih MCP.

• **Vgrajeno preverjanje pristnosti**: Preverjanje pristnosti je neposredno vključeno v protokol A2A, kar zagotavlja robusten varnostni okvir za interakcije med agenti.

### Primer A2A

![Diagram A2A](../../../translated_images/sl/A2A-Diagram.8666928d648acc26.webp)

Razširimo primer rezervacije potovanja, tokrat z uporabo A2A.

1. **Uporabniška zahteva večagentnemu sistemu**: Uporabnik komunicira z odjemalcem/agentom A2A »Potovalni agent«, na primer tako, da reče: »Prosim, rezerviraj celotno potovanje v Honolulu za naslednji teden, vključno z leti, hotelom in najetim avtomobilom.«

2. **Orkestracija s potovalnim agentom**: Potovalni agent prejme to kompleksno zahtevo. S svojim LLM-jem razmisli o nalogi in ugotovi, da mora sodelovati z drugimi specializiranimi agenti.

3. **Komunikacija med agenti**: Potovalni agent nato uporabi protokol A2A za povezavo z nadaljnjimi agenti, kot so »Letalski agent«, »Hotelski agent« in »Agent za najem avtomobilov«, ki so jih ustvarila različna podjetja.

4. **Izvajanje delegiranih nalog**: Potovalni agent pošlje tem specializiranim agentom določene naloge (npr. »Poišči lete v Honolulu«, »Rezerviraj hotel«, »Najemi avtomobil«). Vsak od teh specializiranih agentov, ki uporablja svoj LLM in svoja orodja (ki so lahko tudi strežniki MCP), opravi svoj del rezervacije.

5. **Združen odgovor**: Ko vsi nadaljnji agenti opravijo svoje naloge, potovalni agent zbere rezultate (podatke o letu, potrditev hotela, rezervacijo najetega avtomobila) in uporabniku pošlje celovit odgovor v obliki klepeta.

## Natural Language Web (NLWeb)

Spletna mesta so že dolgo glavni način, kako uporabniki dostopajo do informacij in podatkov na internetu.

Oglejmo si različne komponente NLWeb, njegove prednosti in primer delovanja NLWeb v naši potovalni aplikaciji.

### Komponente NLWeb

- **Aplikacija NLWeb (osnovna koda storitve)**: Sistem, ki obdeluje vprašanja v naravnem jeziku. Povezuje različne dele platforme za oblikovanje odgovorov. Lahko si jo predstavljate kot **mehanizem, ki poganja funkcije naravnega jezika** na spletnem mestu.

- **Protokol NLWeb**: To je **osnovni nabor pravil za interakcijo s spletnim mestom v naravnem jeziku**. Odgovore pošilja v obliki JSON (pogosto z uporabo Schema.org). Njegov namen je ustvariti preprosto osnovo za »splet umetne inteligence«, podobno kot je HTML omogočil spletno izmenjavo dokumentov.

- **Strežnik MCP (končna točka Model Context Protocol)**: Vsaka namestitev NLWeb deluje tudi kot **strežnik MCP**. To pomeni, da lahko **z drugimi sistemi umetne inteligence deli orodja (na primer metodo »vprašaj«) in podatke**. V praksi je tako vsebina in zmožnosti spletnega mesta na voljo agentom umetne inteligence, kar spletnemu mestu omogoča, da postane del širšega »ekosistema agentov«.

- **Vdelavni modeli**: Ti modeli se uporabljajo za **pretvorbo vsebine spletnega mesta v številske predstavitve, imenovane vektorji** (vdelave). Ti vektorji zajamejo pomen tako, da ga lahko računalniki primerjajo in iščejo. Shranjeni so v posebni zbirki podatkov, uporabniki pa lahko izberejo, kateri vdelavni model želijo uporabiti.

- **Vektorska zbirka podatkov (mehanizem za pridobivanje)**: Ta zbirka podatkov **shranjuje vdelave vsebine spletnega mesta**. Ko nekdo zastavi vprašanje, NLWeb preveri vektorsko zbirko podatkov, da hitro poišče najpomembnejše informacije. Prikaže hiter seznam možnih odgovorov, razvrščenih po podobnosti. NLWeb deluje z različnimi sistemi za shranjevanje vektorjev, kot so Qdrant, Snowflake, Milvus, Azure AI Search in Elasticsearch.

### Primer NLWeb

![NLWeb](../../../translated_images/sl/nlweb-diagram.c1e2390b310e5fe4.webp)

Znova si oglejmo naše spletno mesto za rezervacije potovanj, tokrat podprto z NLWeb.

1. **Zajem podatkov**: Obstoječi katalogi izdelkov na potovalnem spletnem mestu (npr. seznami letov, opisi hotelov, turistični paketi) so oblikovani s Schema.org ali naloženi prek virov RSS. Orodja NLWeb zajamejo te strukturirane podatke, ustvarijo vdelave in jih shranijo v lokalno ali oddaljeno vektorsko zbirko podatkov.

2. **Poizvedba v naravnem jeziku (človek)**: Uporabnik obišče spletno mesto in namesto krmarjenja po menijih v vmesnik za klepet vnese: »Poišči družinam prijazen hotel v Honoluluju z bazenom za naslednji teden.«

3. **Obdelava NLWeb**: Aplikacija NLWeb prejme to poizvedbo. Pošlje jo LLM-ju v razumevanje in hkrati v svoji vektorski zbirki podatkov poišče ustrezne hotelske ponudbe.

4. **Natančni rezultati**: LLM pomaga razložiti rezultate iskanja iz zbirke podatkov, prepoznati najboljše zadetke na podlagi meril »družinam prijazno«, »bazen« in »Honolulu« ter nato oblikuje odgovor v naravnem jeziku. Ključno je, da se odgovor nanaša na dejanske hotele iz kataloga spletnega mesta, s čimer se izogne izmišljenim informacijam.

5. **Interakcija z agentom umetne inteligence**: Ker NLWeb deluje kot strežnik MCP, bi se lahko z njegovo instanco na tem spletnem mestu povezal tudi zunanji potovalni agent umetne inteligence. Agent umetne inteligence bi nato lahko uporabil metodo MCP `ask` za neposredno poizvedbo po spletnem mestu: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Instanca NLWeb bi to obdelala z uporabo svoje zbirke podatkov o restavracijah (če so podatki naloženi) in vrnila strukturiran odgovor JSON.

### Imate še kakšno vprašanje o MCP/A2A/NLWeb?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer boste spoznali druge udeležence, se udeležili uradnih ur in dobili odgovore na vprašanja o agentih umetne inteligence.

## Viri

- [MCP za začetnike](https://aka.ms/mcp-for-beginners)  
- [Orodja MCP za Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Prehod na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitorij NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Prejšnja lekcija

[Agenti umetne inteligence v produkciji](../10-ai-agents-production/README.md)

## Naslednja lekcija

[Inženiring konteksta za agente umetne inteligence](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->