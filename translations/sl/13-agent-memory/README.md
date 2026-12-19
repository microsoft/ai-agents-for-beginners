# Pomnilnik za agente UI 
[![Pomnilnik agenta](../../../translated_images/sl/lesson-13-thumbnail.959e3bc52d210c64.webp)](https://youtu.be/QrYbHesIxpw?si=qNYW6PL3fb3lTPMk)

Ko govorimo o edinstvenih prednostih ustvarjanja agentov UI, običajno omenimo dve stvari: zmožnost klicanja orodij za dokončanje opravil in zmožnost izboljševanja skozi čas. Pomnilnik je temelj ustvarjanja agenta, ki se sam izboljšuje in lahko uporabnikom zagotavlja boljšo izkušnjo.

V tej lekciji bomo spoznali, kaj pomeni pomnilnik za agente UI, kako ga upravljati in kako ga uporabiti v korist naših aplikacij.

## Uvod

V tej lekciji bomo obravnavali:

• **Razumevanje pomnilnika agentov UI**: Kaj je pomnilnik in zakaj je bistven za agente.

• **Uvajanje in shranjevanje pomnilnika**: Praktične metode za dodajanje pomnilniških zmogljivosti agentom UI, s poudarkom na kratkoročnem in dolgoročnem pomnilniku.

• **Samostojno izboljševanje agentov UI**: Kako pomnilnik agentom omogoča učenje iz preteklih interakcij in izboljševanje skozi čas.

## Razpoložljive izvedbe

Ta lekcija vključuje dve obsežni vadnici v zvezkih:

• **[13-agent-memory.ipynb](./13-agent-memory.ipynb)**: Uvede pomnilnik z uporabo Mem0 in Azure AI Search z ogrodjem Microsoft Agent Framework

• **[13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)**: Uvede strukturirani pomnilnik z uporabo Cognee, samodejno izdela graf znanja, podprt z vdelavami, vizualizira graf in omogoča inteligentno pridobivanje informacij

## Cilji učenja

Po zaključku te lekcije boste znali:

• **Razlikovati med različnimi vrstami pomnilnika agentov UI**, vključno z delovnim, kratkoročnim in dolgoročnim pomnilnikom ter specializiranimi oblikami, kot sta pomnilnik persone in epizodni pomnilnik.

• **Uvesti in upravljati kratkoročni ter dolgoročni pomnilnik za agente UI** z uporabo ogrodja Microsoft Agent Framework, orodij, kot so Mem0, Cognee in pomnilnik Whiteboard, ter integracije z Azure AI Search.

• **Razumeti načela samostojnega izboljševanja agentov UI** in kako zanesljivi sistemi za upravljanje pomnilnika prispevajo k nenehnemu učenju in prilagajanju.

## Razumevanje pomnilnika agentov UI

V svojem bistvu **se pomnilnik agentov UI nanaša na mehanizme, ki jim omogočajo ohranjanje in priklic informacij**. Te informacije so lahko določene podrobnosti pogovora, uporabnikove nastavitve, pretekla dejanja ali celo naučeni vzorci.

Brez pomnilnika so aplikacije UI pogosto brez stanja, kar pomeni, da se vsaka interakcija začne od začetka. To vodi v ponavljajočo se in frustrirajočo uporabniško izkušnjo, pri kateri agent »pozabi« prejšnji kontekst ali nastavitve.

### Zakaj je pomnilnik pomemben?

Inteligenca agenta je tesno povezana z njegovo zmožnostjo priklica in uporabe preteklih informacij. Pomnilnik omogoča, da so agenti:

• **Refleksivni**: Učijo se iz preteklih dejanj in izidov.

• **Interaktivni**: Ohranjajo kontekst med pogovorom.

• **Proaktivni in odzivni**: Predvidevajo potrebe ali se ustrezno odzivajo na podlagi preteklih podatkov.

• **Avtonomni**: Delujejo bolj samostojno z uporabo shranjenega znanja.

Cilj uvedbe pomnilnika je, da agenti postanejo bolj **zanesljivi in zmogljivi**.

### Vrste pomnilnika

#### Delovni pomnilnik

Predstavljajte si ga kot list papirja, na katerega si agent zapisuje med posameznim opravilom ali miselnim procesom. V njem so neposredne informacije, potrebne za izračun naslednjega koraka.

Pri agentih UI delovni pomnilnik pogosto zajame najpomembnejše informacije iz pogovora, tudi če je celotna zgodovina klepeta dolga ali skrajšana. Osredotoča se na izluščenje ključnih elementov, kot so zahteve, predlogi, odločitve in dejanja.

**Primer delovnega pomnilnika**

Pri agentu za rezervacijo potovanj bi delovni pomnilnik lahko zajel trenutno uporabnikovo zahtevo, na primer »Rad bi rezerviral potovanje v Pariz«. Ta posebna zahteva se hrani v neposrednem kontekstu agenta in usmerja trenutno interakcijo.

#### Kratkoročni pomnilnik

Ta vrsta pomnilnika ohranja informacije med posameznim pogovorom ali sejo. Gre za kontekst trenutnega klepeta, ki agentu omogoča sklicevanje na prejšnje dele dialoga.

V [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) vzorcih SDK-ja za Python to ustreza `AgentSession`, ustvarjenemu z `agent.create_session()`. Seja je vgrajeni kratkoročni pomnilnik ogrodja: med ponovno uporabo iste seje ohranja kontekst pogovora, vendar se ta kontekst ne ohrani po koncu seje ali ponovnem zagonu aplikacije. Za dejstva in nastavitve, ki jih je treba ohraniti med sejami, uporabite dolgoročni pomnilnik, običajno prek zbirke podatkov, vektorskega indeksa ali druge trajne shrambe.

**Primer kratkoročnega pomnilnika**

Če uporabnik vpraša: »Koliko bi stal let v Pariz?« in nato nadaljuje z: »Kaj pa nastanitev tam?«, kratkoročni pomnilnik zagotovi, da agent ve, da se »tam« nanaša na »Pariz« v okviru istega pogovora.

#### Dolgoročni pomnilnik

To so informacije, ki se ohranijo med več pogovori ali sejami. Agentom omogoča, da si dlje časa zapomnijo uporabnikove nastavitve, zgodovino interakcij ali splošno znanje. To je pomembno za prilagajanje uporabniku.

**Primer dolgoročnega pomnilnika**

Dolgoročni pomnilnik bi lahko shranil, da »Ben rad smuča in se ukvarja z dejavnostmi na prostem, rad pije kavo z razgledom na gore in se želi zaradi pretekle poškodbe izogniti zahtevnim smučarskim progam«. Te informacije, pridobljene iz preteklih interakcij, vplivajo na priporočila pri prihodnjih načrtovanjih potovanj, zato so ta zelo prilagojena uporabniku.

#### Pomnilnik persone

Ta specializirana vrsta pomnilnika agentu pomaga razviti dosledno »osebnost« ali »persono«. Agentu omogoča, da si zapomni podrobnosti o sebi ali predvideni vlogi, zato so interakcije bolj tekoče in osredotočene.

**Primer pomnilnika persone**
Če je agent za potovanja zasnovan kot »strokovnjak za načrtovanje smučarskih potovanj«, lahko pomnilnik persone utrjuje to vlogo in vpliva na odgovore tako, da se ujemajo s strokovnim tonom in znanjem.

#### Potek dela//epizodni pomnilnik

Ta pomnilnik shranjuje zaporedje korakov, ki jih agent izvede med zahtevnim opravilom, vključno z uspehi in neuspehi. Podobno je pomnjenju določenih »epizod« oziroma preteklih izkušenj, iz katerih se lahko uči.

**Primer epizodnega pomnilnika**

Če je agent poskusil rezervirati določen let, vendar mu to zaradi nerazpoložljivosti ni uspelo, bi epizodni pomnilnik lahko zabeležil ta neuspeh. Ob naslednjem poskusu bi tako agent lahko poskusil najti drug let ali uporabnika bolje obveščeno seznanil s težavo.

#### Pomnilnik entitet

Ta vključuje izluščenje in pomnjenje določenih entitet (kot so ljudje, kraji ali stvari,) ter dogodkov iz pogovorov. Agentu omogoča oblikovanje strukturiranega razumevanja obravnavanih ključnih elementov.

**Primer pomnilnika entitet**

Iz pogovora o preteklem potovanju bi agent lahko izluščil entitete »Pariz«, »Eifflov stolp« in »večerja v restavraciji Le Chat Noir«. V prihodnji interakciji bi se agent lahko spomnil »Le Chat Noir« in ponudil, da tam opravi novo rezervacijo.

#### Strukturirani RAG (generiranje z razširjenim priklicem)

Čeprav je RAG širša tehnika, je »strukturirani RAG« izpostavljen kot zmogljiva tehnologija pomnilnika. Iz različnih virov izlušči obsežne strukturirane informacije (pogovore, e-pošto, slike) ter jih uporabi za izboljšanje natančnosti, priklica in hitrosti odgovorov. Za razliko od klasičnega RAG-a, ki temelji zgolj na semantični podobnosti, strukturirani RAG uporablja vgrajeno strukturo informacij.

**Primer strukturiranega RAG-a**

Namesto zgolj ujemanja ključnih besed bi strukturirani RAG lahko razčlenil podatke o letu (namembni kraj, datum, ura, letalska družba) iz e-poštnega sporočila in jih shranil strukturirano. To omogoča natančne poizvedbe, kot je: »Kateri let v Pariz sem rezerviral v torek?«

## Uvajanje in shranjevanje pomnilnika

Uvajanje pomnilnika za agente UI vključuje sistematičen proces **upravljanja pomnilnika**, ki zajema ustvarjanje, shranjevanje, pridobivanje, integracijo, posodabljanje in celo »pozabljanje« (oziroma brisanje) informacij. Pridobivanje je še posebej pomemben vidik.

### Specializirana pomnilniška orodja

#### Mem0

Eden od načinov shranjevanja in upravljanja pomnilnika agenta je uporaba specializiranih orodij, kot je Mem0. Mem0 deluje kot trajna pomnilniška plast, ki agentom omogoča priklic ustreznih interakcij, shranjevanje uporabnikovih nastavitev in dejanskega konteksta ter učenje iz uspehov in neuspehov skozi čas. Ideja je, da se agenti brez stanja spremenijo v agente s stanjem.

Deluje prek **dvostopenjskega pomnilniškega cevovoda: izluščenja in posodobitve**. Najprej se sporočila, dodana v nit agenta, pošljejo storitvi Mem0, ki uporabi veliki jezikovni model (LLM) za povzemanje zgodovine pogovora in izluščenje novih spominov. Nato faza posodobitve, ki jo vodi LLM, določi, ali naj te spomine doda, spremeni ali izbriše, in jih shrani v hibridno podatkovno shrambo, ki lahko vključuje vektorske, grafne in ključ-vrednostne zbirke podatkov. Sistem podpira tudi različne vrste pomnilnika in lahko za upravljanje odnosov med entitetami uporablja grafni pomnilnik.

#### Cognee

Drug zmogljiv pristop je uporaba **Cognee**, odprtokominskega semantičnega pomnilnika za agente UI, ki strukturirane in nestrukturirane podatke pretvori v poizvedljive grafe znanja, podprte z vdelavami. Cognee ponuja **arhitekturo z dvema shrambama** ki združuje iskanje na podlagi vektorske podobnosti z grafnimi povezavami, tako da agenti razumejo ne le, katere informacije so si podobne, temveč tudi, kako so koncepti med seboj povezani.

Odlikuje se pri **hibridnem pridobivanju** ki združuje vektorsko podobnost, grafno strukturo in sklepanje LLM – od iskanja neobdelanih odsekov do odgovarjanja na vprašanja ob upoštevanju grafa. Sistem vzdržuje **živi pomnilnik** ki se razvija in raste, hkrati pa ostaja poizvedljiv kot en povezan graf ter podpira tako kratkoročni kontekst seje kot dolgoročni trajni pomnilnik.

Vadnica v zvezku Cognee ([13-agent-memory-cognee.ipynb](./13-agent-memory-cognee.ipynb)) prikazuje izdelavo te poenotene pomnilniške plasti s praktičnimi primeri vnosa različnih virov podatkov, vizualizacije grafa znanja in poizvedovanja z različnimi strategijami iskanja, prilagojenimi potrebam posameznega agenta.

### Shranjevanje pomnilnika z RAG-om

Poleg specializiranih pomnilniških orodij, kot je Mem0, lahko uporabite tudi zmogljive iskalne storitve, kot je **Azure AI Search kot zaledni sistem za shranjevanje in pridobivanje spominov**, zlasti za strukturirani RAG.

Tako lahko odgovore agenta utemeljite z lastnimi podatki, kar zagotavlja ustreznejše in natančnejše odgovore. Azure AI Search lahko uporabite za shranjevanje uporabniku prilagojenih spominov o potovanjih, katalogov izdelkov ali katerega koli drugega znanja, značilnega za določeno področje.

Azure AI Search podpira zmogljivosti, kot je **strukturirani RAG,**, ki je odličen za izluščenje in pridobivanje obsežnih strukturiranih informacij iz velikih naborov podatkov, kot so zgodovine pogovorov, e-pošta ali celo slike. V primerjavi s tradicionalnimi pristopi razčlenjevanja besedila na odseke in uporabe vdelav omogoča »nadčloveško natančnost in priklic«.

## Samostojno izboljševanje agentov UI

Pogost vzorec za agente, ki se samostojno izboljšujejo, vključuje uvedbo **"agenta za znanje"**. Ta ločeni agent spremlja glavni pogovor med uporabnikom in primarnim agentom. Njegova vloga je:

1. **Prepoznati koristne informacije**: Ugotoviti, ali je kateri koli del pogovora vreden shranjevanja kot splošno znanje ali kot določena uporabnikova nastavitev.

2. **Izluščiti in povzeti**: Izluščiti bistveno spoznanje ali nastavitev iz pogovora.

3. **Shraniti v zbirko znanja**: Ohraniti izluščene informacije, pogosto v vektorski zbirki podatkov, da jih bo mogoče pozneje pridobiti.

4. **Obogatiti prihodnje poizvedbe**: Ko uporabnik začne novo poizvedbo, agent za znanje pridobi ustrezne shranjene informacije in jih doda uporabnikovemu pozivu ter tako primarnemu agentu zagotovi ključni kontekst (podobno kot pri RAG-u).

### Optimizacije pomnilnika

• **Upravljanje zakasnitve**: Da ne bi upočasnili interakcij z uporabniki, lahko najprej uporabimo cenejši in hitrejši model, da hitro preveri, ali je informacije vredno shraniti ali pridobiti; zahtevnejše izluščenje pa izvedemo/postopek pridobivanja le, kadar je to potrebno.

• **Vzdrževanje zbirke znanja**: Pri rastoči zbirki znanja je mogoče manj pogosto uporabljene informacije premakniti v »hladno shrambo« za obvladovanje stroškov.

## Imate še vprašanja o pomnilniku agentov?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) in se srečajte z drugimi udeleženci, udeležite uradnih ur ter dobite odgovore na vprašanja o agentih UI.
## Prejšnja lekcija

[Inženiring konteksta za agente UI](../12-context-engineering/README.md)

## Naslednja lekcija

[Raziskovanje ogrodja Microsoft Agent Framework](../14-microsoft-agent-framework/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->