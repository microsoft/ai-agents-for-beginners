# Uporaba agentnih protokolov (MCP, A2A in NLWeb)

[![Agentni protokoli](../../../translated_images/sl/lesson-11-thumbnail.b6c742949cf1ce2a.webp)](https://youtu.be/X-Dh9R3Opn8)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

Z vse pogostejšo uporabo agentov umetne inteligence narašča tudi potreba po protokolih, ki zagotavljajo standardizacijo in varnost ter podpirajo odprte inovacije. V tej lekciji bomo obravnavali tri protokole, ki želijo zadovoljiti to potrebo – Model Context Protocol (MCP), Agent to Agent (A2A) in Natural Language Web (NLWeb).

## Uvod

V tej lekciji bomo obravnavali:

• Kako **MCP** omogoča agentom umetne inteligence dostop do zunanjih orodij in podatkov za izpolnjevanje uporabniških nalog.

• Kako **A2A** omogoča komunikacijo in sodelovanje med različnimi agenti umetne inteligence.

• Kako **NLWeb** na katero koli spletno mesto prinaša vmesnike za naravni jezik ter agentom umetne inteligence omogoča odkrivanje vsebine in interakcijo z njo.

## Cilji učenja

• **Prepoznati** osnovni namen in prednosti protokolov MCP, A2A in NLWeb v kontekstu agentov umetne inteligence.

• **Razložiti** kako vsak protokol omogoča komunikacijo in interakcijo med LLM-ji, orodji in drugimi agenti.

• **Prepoznati** različne vloge posameznih protokolov pri gradnji zapletenih agentnih sistemov.

## Model Context Protocol

Protokol **Model Context Protocol (MCP)** je odprt standard, ki aplikacijam omogoča standardiziran način posredovanja konteksta in orodij LLM-jem. Tako ponuja »univerzalni adapter« za različne vire podatkov in orodja, s katerimi se lahko agenti umetne inteligence povezujejo na enoten način.

Oglejmo si komponente MCP, njegove prednosti v primerjavi z neposredno uporabo API-jev in primer, kako bi agenti umetne inteligence lahko uporabljali strežnik MCP.

### Osnovne komponente MCP

MCP deluje po **arhitekturi odjemalec-strežnik** in njegove osnovne komponente so:

• **Gostitelji** so aplikacije LLM, (na primer urejevalnik kode, kot je VSCode,) ki vzpostavijo povezave s strežnikom MCP.

• **Odjemalci** so komponente znotraj gostiteljske aplikacije, ki vzdržujejo povezave ena-na-ena s strežniki.

• **Strežniki** so lahki programi, ki zagotavljajo določene zmogljivosti.

Protokol vključuje tri osnovne primitive, ki predstavljajo zmogljivosti strežnika MCP:

• **Orodja**: To so posamezna dejanja ali funkcije, ki jih lahko pokliče agent umetne inteligence, da izvede določeno dejanje. Storitev za vreme lahko na primer ponuja orodje »pridobi vreme«, strežnik za e-trgovino pa orodje »kupi izdelek«. Strežniki MCP v seznamu svojih zmogljivosti oglašujejo ime in opis vsakega orodja ter njegovo vhodno/in izhodno shemo.

• **Viri**: To so podatkovni elementi ali dokumenti, namenjeni samo branju, ki jih lahko zagotovi strežnik MCP, odjemalci pa jih lahko pridobijo na zahtevo. Primeri vključujejo vsebino datotek, zapise v zbirkah podatkov in dnevniške datoteke. Viri so lahko besedilni, (na primer koda ali JSON,) ali binarni, (na primer slike ali PDF-ji.).

• **Pozivi**: To so vnaprej določene predloge s predlaganimi pozivi, ki omogočajo kompleksnejše poteke dela.

### Prednosti MCP

MCP prinaša agentom umetne inteligence pomembne prednosti:

• **Dinamično odkrivanje orodij**: Agenti lahko od strežnika dinamično prejmejo seznam razpoložljivih orodij in opise njihovega delovanja. To se razlikuje od tradicionalnih API-jev, ki pogosto zahtevajo statično programiranje integracij, zato je treba ob vsaki spremembi API-ja posodobiti kodo. MCP ponuja pristop »integriraj enkrat«, ki omogoča večjo prilagodljivost.

• **Interoperabilnost med LLM-ji**: MCP deluje z različnimi LLM-ji, zato lahko osnovne modele prilagodljivo zamenjate in preverite, kateri zagotavlja boljšo zmogljivost.

• **Standardizirana varnost**: MCP vključuje standardno metodo preverjanja pristnosti, kar olajša širitev ob dodajanju dostopa do dodatnih strežnikov MCP. To je preprosteje kot upravljanje različnih ključev in vrst preverjanja pristnosti za različne tradicionalne API-je.

### Primer MCP

![Diagram MCP](../../../translated_images/sl/mcp-diagram.e4ca1cbd551444a1.webp)

Predstavljajte si, da želi uporabnik z uporabo pomočnika umetne inteligence, ki deluje s pomočjo MCP, rezervirati let.

1. **Povezava**: Pomočnik umetne inteligence (odjemalec MCP) se poveže s strežnikom MCP, ki ga zagotovi letalska družba.

2. **Odkrivanje orodij**: Odjemalec vpraša strežnik MCP letalske družbe: »Katera orodja so na voljo?« Strežnik odgovori z orodji, kot sta »poišči lete« in »rezerviraj lete«.

3. **Priklic orodja**: Nato pomočnika umetne inteligence prosite: »Poišči mi let iz Portlanda v Honolulu.« Pomočnik umetne inteligence s pomočjo svojega LLM-ja ugotovi, da mora poklicati orodje »poišči lete«, in mu posreduje ustrezne parametre (kraj odhoda in cilj) strežniku MCP.

4. **Izvedba in odgovor**: Strežnik MCP kot ovoj izvede dejanski klic internega API-ja letalske družbe za rezervacije. Nato prejme podatke o letu, (na primer podatke JSON,) in jih pošlje pomočniku umetne inteligence.

5. **Nadaljnja interakcija**: Pomočnik umetne inteligence prikaže možnosti letov. Ko izberete let, lahko pomočnik na istem strežniku MCP prikliče orodje »rezerviraj let« in dokonča rezervacijo.

## Protokol Agent-to-Agent (A2A)

MCP se osredotoča na povezovanje LLM-jev z orodji, medtem ko protokol **Agent-to-Agent (A2A) gre** korak dlje, saj omogoča komunikacijo in sodelovanje med različnimi agenti umetne inteligence. A2A povezuje agente umetne inteligence iz različnih organizacij, okolij in tehnoloških skladov, da skupaj opravijo nalogo.

Ogledali si bomo komponente in prednosti A2A ter primer uporabe v naši potovalni aplikaciji.

Zvezek [travel-agent](./code_samples/11-a2a-agent-framework.ipynb) posreduje sporočila med agenti v enem procesu Python. Uporablja [standardno nastavitev tečaja](../00-course-setup/README.md), ne pa odjemalca ali strežnika A2A.

Če želite namesto tega vzpostaviti povezavo z oddaljenim agentom A2A, namestite [izbirne zahteve za A2A](../../../11-agentic-protocols/code_samples/requirements-a2a.txt) v isto okolje. V korenski mapi repozitorija zaženite `python -m pip install -r 11-agentic-protocols/code_samples/requirements-a2a.txt`. S tem namestite Microsoftov predogledni `agent-framework-a2a` adapter in združljivo `a2a-sdk` knjižnico protokola. Oglejte si [Povezava z agentom A2A](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/a2a?pivots=programming-language-python) za primer odjemalca.

### Osnovne komponente A2A

A2A omogoča komunikacijo med agenti in njihovo sodelovanje pri izvedbi uporabnikove podnaloge. K temu prispeva vsaka komponenta protokola:

#### Kartica agenta

Podobno kot strežnik MCP posreduje seznam orodij, kartica agenta vsebuje:
- ime agenta.
- Splošni **opis nalog,** ki jih opravlja.
- Seznam **posameznih veščin** z opisi, ki drugim agentom (ali celo uporabnikom) pomagajo razumeti, kdaj in zakaj bi želeli poklicati tega agenta.
- Trenutni **URL končne točke** agenta
- Različico **in** zmogljivosti **agenta, kot so pretočni odgovori in potisna obvestila.** agenta.

#### Izvajalnik agenta

Izvajalnik agenta je odgovoren za **posredovanje konteksta uporabnikovega klepeta oddaljenemu agentu.**, Oddaljeni agent potrebuje ta kontekst, da razume nalogo, ki jo mora opraviti. V strežniku A2A agent za razčlenjevanje dohodnih zahtev in izvajanje nalog uporablja svoj lastni veliki jezikovni model, (LLM,) ter svoja interna orodja.

#### Artefakt

Ko oddaljeni agent opravi zahtevano nalogo, ustvari rezultat svojega dela v obliki artefakta. Artefakt **vsebuje rezultat dela agenta,**, opis **opravljenega dela**, in **besedilni kontekst,** ki se posreduje prek protokola. Ko je artefakt poslan, se povezava z oddaljenim agentom prekine do naslednje potrebe po njej.

#### Čakalna vrsta dogodkov

Ta komponenta se uporablja za **obravnavo posodobitev in posredovanje sporočil.**. V produkcijskih agentnih sistemih je še posebej pomembna, saj preprečuje prekinitev povezave med agenti, preden je naloga dokončana, zlasti kadar njeno dokončanje traja dlje časa.

### Prednosti A2A

• **Boljše sodelovanje**: Agentom različnih ponudnikov in platform omogoča interakcijo, izmenjavo konteksta in sodelovanje, s čimer omogoča nemoteno avtomatizacijo med sistemi, ki so bili tradicionalno nepovezani.

• **Prilagodljiva izbira modela**: Vsak agent A2A lahko sam izbere LLM, ki ga uporablja za obravnavo zahtev, kar omogoča optimizacijo ali prilagajanje modelov posameznim agentom, v nasprotju z uporabo enega samega LLM-ja v nekaterih primerih MCP.

• **Vgrajeno preverjanje pristnosti**: Preverjanje pristnosti je neposredno vključeno v protokol A2A, ki tako zagotavlja zanesljiv varnostni okvir za interakcije med agenti.

### Primer A2A

![Diagram A2A](../../../translated_images/sl/A2A-Diagram.8666928d648acc26.webp)

Razširimo primer rezervacije potovanja, tokrat z uporabo A2A.

1. **Uporabnikova zahteva večagentnemu sistemu**: Uporabnik komunicira z odjemalcem A2A »Travel Agent«,/na primer tako, da reče: »Rezerviraj mi celotno potovanje v Honolulu za naslednji teden, vključno z letom, hotelom in najetim avtomobilom.«

2. **Usklajevanje s Travel Agent**: Travel Agent prejme to zapleteno zahtevo. S svojim LLM-jem jo analizira in ugotovi, da mora sodelovati z drugimi specializiranimi agenti.

3. **Komunikacija med agenti**: Travel Agent nato uporabi protokol A2A za povezavo z nadaljnjimi agenti, kot so »Airline Agent«, »Hotel Agent« in »Car Rental Agent«, ki so jih ustvarila različna podjetja.

4. **Izvajanje dodeljenih nalog**: Travel Agent tem specializiranim agentom pošlje posamezne naloge, (na primer »Poišči lete v Honolulu«, »Rezerviraj hotel« ali »Najemi avtomobil«,)ki jih nato vsak od teh specializiranih agentov, opremljen z lastnim LLM-jem in lastnimi orodji, (ki so lahko tudi sami strežniki MCP,)izvede v okviru svojega dela rezervacije.

5. **Združen odgovor**: Ko vsi nadaljnji agenti opravijo svoje naloge, Travel Agent združi rezultate, (podatke o letu, potrditev hotelske rezervacije in rezervacijo najetega avtomobila,) ter uporabniku pošlje celovit odgovor v slogu klepeta.

## Splet z naravnim jezikom (NLWeb)

Spletna mesta so že dolgo glavni način, s katerim uporabniki dostopajo do informacij in podatkov na internetu.

Oglejmo si različne komponente NLWeb, njegove prednosti in primer delovanja NLWeb v naši potovalni aplikaciji.

### Komponente NLWeb

- **Aplikacija NLWeb (osnovna koda storitve)**: Sistem, ki obdeluje vprašanja v naravnem jeziku. Povezuje različne dele platforme, da ustvari odgovore. Lahko si ga predstavljate kot **mehanizem, ki poganja funkcije naravnega jezika** spletnega mesta.

- **Protokol NLWeb**: To je **osnovni nabor pravil za interakcijo v naravnem jeziku** s spletnim mestom. Odgovore pošilja v obliki JSON, (pogosto z uporabo Schema.org.)Njegov namen je ustvariti preproste temelje za »splet z umetno inteligenco«, podobno kot je HTML omogočil spletno izmenjavo dokumentov.

- **Strežnik MCP (Končna točka Model Context Protocol)**: Vsaka namestitev NLWeb deluje tudi kot **strežnik MCP.**. To pomeni, da lahko **deli orodja, (kot je metoda »ask«,) in podatke** z drugimi sistemi umetne inteligence. V praksi to pomeni, da lahko agenti umetne inteligence uporabljajo vsebino in zmogljivosti spletnega mesta, ki tako postane del širšega »ekosistema agentov«.

- **Modeli za vdelave**: Ti modeli se uporabljajo za **pretvorbo vsebine spletnega mesta v številske predstavitve, imenovane vektorji,** (oziroma vdelave.)Ti vektorji zajamejo pomen na način, ki računalnikom omogoča primerjavo in iskanje. Shranjeni so v posebni zbirki podatkov, uporabniki pa lahko izberejo, kateri model za vdelave želijo uporabiti.

- **Vektorska zbirka podatkov (Mehanizem za pridobivanje)**: Ta zbirka podatkov **shranjuje vdelave vsebine spletnega mesta.**. Ko nekdo zastavi vprašanje, NLWeb v vektorski zbirki podatkov hitro poišče najpomembnejše informacije. Prikaže hiter seznam možnih odgovorov, razvrščenih po podobnosti. NLWeb deluje z različnimi sistemi za shranjevanje vektorjev, kot so Qdrant, Snowflake, Milvus, Azure AI Search in Elasticsearch.

### NLWeb na primeru

![NLWeb](../../../translated_images/sl/nlweb-diagram.c1e2390b310e5fe4.webp)

Znova si oglejmo naše spletno mesto za rezervacije potovanj, tokrat z vgrajenim NLWeb.

1. **Zajem podatkov**: Obstoječi katalogi izdelkov na spletnem mestu za potovanja, (na primer seznami letov, opisi hotelov in turistični paketi,) so oblikovani z uporabo Schema.org ali naloženi prek virov RSS. Orodja NLWeb zajamejo te strukturirane podatke, ustvarijo vdelave in jih shranijo v lokalno ali oddaljeno vektorsko zbirko podatkov.

2. **Poizvedba v naravnem jeziku (Človek)**: Uporabnik obišče spletno mesto in namesto brskanja po menijih v vmesnik za klepet vnese: »Poišči mi družinam prijazen hotel v Honoluluju z bazenom za naslednji teden.«

3. **Obdelava v NLWeb**: Aplikacija NLWeb prejme to poizvedbo. Pošlje jo LLM-ju v razumevanje, hkrati pa v svoji vektorski zbirki podatkov poišče ustrezne hotelske ponudbe.

4. **Natančni rezultati**: LLM pomaga razložiti rezultate iskanja iz zbirke podatkov, poiskati najboljše zadetke glede na merila »družinam prijazen«, »bazen« in »Honolulu« ter nato oblikovati odgovor v naravnem jeziku. Pomembno je, da se odgovor nanaša na dejanske hotele iz kataloga spletnega mesta in ne vsebuje izmišljenih informacij.

5. **Interakcija z agentom umetne inteligence**: Ker NLWeb deluje kot strežnik MCP, se lahko z njegovo namestitvijo na tem spletnem mestu poveže tudi zunanji potovalni agent umetne inteligence. Agent lahko nato uporabi `ask` metodo MCP za neposredno poizvedbo po spletnem mestu: `ask("Are there any vegan-friendly restaurants in the Honolulu area recommended by the hotel?")`. Namestitev NLWeb bi poizvedbo obdelala z uporabo svoje zbirke podatkov o restavracijah, (če bi bila ta naložena,)in vrnila strukturiran odgovor JSON.

### Imate še vprašanja o MCP,/A2A/ali NLWeb?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ter spoznajte druge udeležence, pridružite se uradnim uram in poiščite odgovore na vprašanja o agentih umetne inteligence.

## Viri

- [MCP za začetnike](https://aka.ms/mcp-for-beginners)  
- [Orodja MCP za Agent Framework](https://learn.microsoft.com/agent-framework/agents/tools/local-mcp-tools?pivots=programming-language-python)
- [Migracija na MCP SDK 2.x](https://learn.microsoft.com/agent-framework/support/upgrade/migrate-to-mcp-2-x)
- [Repozitorij NLWeb](https://github.com/nlweb-ai/NLWeb)
- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python)

## Prejšnja lekcija

[Agenti umetne inteligence v produkciji](../10-ai-agents-production/README.md)

## Naslednja lekcija

[Kontekstno inženirstvo za agente umetne inteligence](../12-context-engineering/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->