# Umetna inteligenca za začetnike – študijski vodič

Ta vodič uporabljajte kot praktično podporo med obiskovanjem tečaja. Ni
namenjen nadomeščanju lekcij. Pomaga vam izbrati, kje začeti, na kaj biti pozorni
v posamezni lekciji in kako povezati zamisli v majhen delujoč predstavitveni primer agenta
.

Če ste tukaj prvič, začnite preprosto:

1. Preberite [Nastavitev tečaja](./00-course-setup/README.md).
2. Lekcije od 01 do 06 predelajte po vrsti.
3. Med učenjem imejte v mislih eno majhno zamisel za predstavitveni primer.
4. Po vsaki lekciji se vprašajte: »Kaj lahko moj agent naredi zdaj, česar prej ni mogel
   ?«

## Preprost predstavitveni primer, ki ga imejte v mislih

Dober način za učenje o agentih je, da skozi tečaj spremljate eno zamisel za predstavitveni primer.

Primer: **agent za pomoč pri tečaju**.

Uporabnik vpraša:

> »Želim izvedeti, kako agenti uporabljajo orodja. Poišči ustrezne lekcije, povzemi, kaj
> naj najprej preberem, in mi pripravi kratko vajo.«

Običajen klepetalni robot lahko odgovarja na podlagi tega, kar že ve. Agent pa zmore več:

1. **Branje ali iskanje po datotekah tečaja** za iskanje ustreznih lekcij.
2. **Uporaba orodij** za pridobivanje povezav do lekcij, primerov ali dodatnega gradiva.
3. **Načrtovanje** kratke učne poti namesto podajanja enega dolgega odgovora.
4. **Uporaba konteksta** iz trenutnega pogovora, da ostane osredotočen na učenčev
   cilj.
5. **Pomnjenje uporabnih nastavitev** če aplikacija podpira pomnilnik.
6. **Prikaz sledi, navedkov ali dnevnikov** da uporabnik lahko razume, kaj se je zgodilo.
7. **Uveljavljanje varoval** pred tveganimi dejanji ali uporabo občutljivih podatkov.

Med učenjem posamezne lekcije se vrnite k temu predstavitvenemu primeru in se vprašajte: katero novo zmožnost
bi dodala ta lekcija?

## Čemu se boste naučili

Ob koncu tečaja boste znali razložiti in zgraditi agentske sisteme,
ki združujejo te sestavne dele:

| Del | Pomen v preprostem jeziku | V predstavitvenem primeru |
|------|------------------------|-------------|
| Model | Mehanizem za sklepanje, ki razlaga uporabnikovo zahtevo | Razume, da želi učenec lekcije o uporabi orodij |
| Orodja | Funkcije, API-ji, datoteke, brskalniki ali storitve, ki jih agent lahko uporablja | Išče po repozitoriju ali pridobiva vsebino lekcij |
| Znanje | Dokumenti ali podatki, na katerih temelji odgovor | Datoteke README tečaja in učno gradivo |
| Kontekst | Informacije, vključene v naslednji klic modela | Uporabnikov cilj in rezultati orodij |
| Pomnilnik | Informacije, shranjene za poznejšo uporabo | Učenec ima raje praktične primere v Pythonu |
| Načrtovanje | Razdelitev večjega cilja na manjše korake | Najdi lekcije, jih povzemi in predlagaj vajo |
| Orkestracija | Usmerjanje dela med orodji, koraki ali agenti | Načrtovalnik pokliče iskalno orodje, nato pa orodje za povzemanje |
| Zaupanje | Varnost, zaščita, vrednotenje in opazljivost | Beleži klice orodij in pred dejanji z velikim vplivom vpraša za dovoljenje |

## Modeli, ponudniki in prijava

Večina primerov v Pythonu, ki uporabljajo storitve v oblaku, uporablja **Microsoft Agent Framework (MAF)** skupaj z
`FoundryChatClient` in uvedbo modela v projektu **Microsoft Foundry** .
Koda agenta in orodja se izvajajo v vaši aplikaciji ali jedru beležnice; klic
`as_agent()` ne ustvari shranjenega agenta Foundry. Nekaj lekcij neposredno kliče Azure
OpenAI prek API-ja Responses, medtem ko se lekcija 17 izvaja lokalno s
Foundry Local. Upoštevajte predpogoje posamezne lekcije in navodila za [nastavitev tečaja](./00-course-setup/README.md).

Za Foundry se prijavite z računom `az login` v istem okolju kot jedro Jupyter
. Podprt je osebni Microsoftov račun z naročnino Azure;
ne potrebujete službenega ali šolskega računa ali novega najemnika. Projekt Foundry
mora biti v izbranem najemniku in naročnini, prijavljeni uporabnik pa mora imeti
vlogo **Foundry User** ter (prej imenovano **Azure AI User**) ali enakovredna dovoljenja za podatkovno ravnino
za projekt. Nastavitev tečaja pojasnjuje izbiro najemnika, neobvezno
`AZURE_TENANT_ID`, dodelitev vloge in preverjanje nastavitve.

Tečaj določa različice osrednjih odvisnosti SDK v datoteki [`requirements.txt`](../../requirements.txt).
Nekatere lekcije imajo ločene predpogoje. Na primer, potek dela v lekciji 11
prikazuje sodelovanje znotraj procesa in ne zahteva SDK-ja A2A; namestite
ločeno določene [neobvezne zahteve za A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
samo pri povezovanju z oddaljenim agentom A2A.

Ponudnika izberite glede na lekcijo in svoje okolje:

- **Microsoft Foundry** – glavna pot v oblaku za beležnice agent-framework.
- **Azure OpenAI** – uporablja se neposredno v posameznih primerih; njegove nastavitve končne točke in uvedbe
  so ločene od nastavitev projekta Foundry.
- **Foundry Local** – izvaja modele v napravi prek API-ja, združljivega z OpenAI,
  brez projekta v oblaku. Oglejte si [Nastavitev tečaja](./00-course-setup/README.md).
- **MiniMax** – neobvezni ponudnik, združljiv z OpenAI, za izbrane primere.

Primeri v tečaju ne uporabljajo več GitHub Models, ki je bil ukinjen julija 2026 in
ne podpira API-ja Responses. Zgodovinski zapiski ob izdajah lahko še vedno omenjajo
selitev.

Za primerjavo **agentskih pozivov Foundry**, **gostovanih agentov**, in neobveznega izvajalnega okolja
**Microsoft Copilot harness** začnite z [pregledom vrst agentov v lekciji 02
»Vrste agentov«](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je izbira izvajalnega okolja za agenta s pozivom, ne ločena vrsta agenta;
še vedno je v predogledu in ni priporočljiv za produkcijske obremenitve.

## Izberite svojo učno pot

Tečaj lahko predelate v celoti po vrsti ali pa izberete pot glede na to, kaj želite
zgraditi.

| Če želite ... | začnite z | nato predelajte |
|-----------------------|------------|------------|
| Razumeti, kaj so agenti | 01, 02, 03 | 04, 05, 06 |
| Zgraditi agenta, ki uporablja orodja | 04 | 05, 07, 14 |
| Zgraditi agenta na podlagi RAG | 05 | 04, 06, 12 |
| Načrtovati večstopenjske poteke dela | 07 | 08, 09, 14 |
| Razumeti večagentske sisteme | 08 | 07, 09, 11 |
| Pripraviti agente za produkcijo | 06, 10 | 12, 13, 16, 18 |
| Uvesti in povečati obseg agentov v Foundry | 10, 16 | 06, 13, 18 |
| Zgraditi lokalne / agente z lokalnim delovanjem na prvem mestu | 17 | 04, 05, 11 |
| Raziščite protokole in avtomatizacijo brskalnika | 11, 15 | 10, 18 |

Nasvet: če ste novi pri agentih, ne preskočite lekcij 01–06. Zagotovijo vam
besedišče, ki ga boste potrebovali v preostalem delu tečaja.

## Vodnik po posameznih lekcijah

| Lekcija | Kaj se naučite | Kaj poskusiti po lekciji |
|--------|----------------|---------------------------|
| [01 - Uvod v agente umetne inteligence](./01-intro-to-ai-agents/README.md) | Po čem se agent razlikuje od osnovnega klepetalnega robota. | Svojo zamisel za predstavitveni primer opišite kot agenta, ne le kot klepetalno aplikacijo. |
| [02 - Agentska ogrodja](./02-explore-agentic-frameworks/README.md) | Kako ogrodja pomagajo pri modelih, orodjih, stanju in potekih dela ter kakšne so razlike med vrstami agentov Microsoft. | Odločite se, ali vaš predstavitveni primer potrebuje agenta znotraj procesa, shranjenega agenta s pozivom, izvajalno okolje harness v predogledu ali gostovanega agenta. |
| [03 - Vzorci načrtovanja agentov](./03-agentic-design-patterns/README.md) | Pogosti vzorci za načrtovanje vedenja agentov. | Pred pisanjem kode skicirajte uporabniško pot. |
| [04 - Uporaba orodij](./04-tool-use/README.md) | Kako agenti kličejo orodja za pridobivanje podatkov ali izvajanje dejanj. | Določite eno orodje, ki bi ga potreboval vaš predstavitveni agent. |
| [05 - Agentski RAG](./05-agentic-rag/README.md) | Kako pridobivanje podatkov utemelji odgovore agenta z dokumenti ali podatki. | Odločite se, kateri vir znanja naj išče vaš predstavitveni primer. |
| [06 - Zaupanja vredni agenti](./06-building-trustworthy-agents/README.md) | Kako dodati varovala, nadzor in varnejše vedenje. | Dodajte pravilo, kdaj mora agent najprej vprašati uporabnika. |
| [07 - Načrtovanje načrtovanja](./07-planning-design/README.md) | Kako agenti razdelijo večje cilje na manjše korake. | Za zahtevo v predstavitvenem primeru napišite načrt v treh korakih. |
| [08 - Načrtovanje večagentnih sistemov](./08-multi-agent/README.md) | Kako zaporedne odvisnosti ter sočasni poteki dela z razvejano obdelavo/in združevanjem rezultatov usklajujejo specializirane agente. | Odločite se, ali lahko agenti delujejo neodvisno ali pa mora eden prejeti rezultat drugega. |
| [09 - Metakognicija](./09-metacognition/README.md) | Kako lahko agenti pregledajo in izboljšajo lastne rezultate. | Preden agent odgovori, dodajte končno samopreverjanje. |
| [10 - Agenti umetne inteligence v produkciji](./10-ai-agents-production/README.md) | Kaj se spremeni, ko agent preide iz predstavitvenega primera v produkcijo. | Naštejte, kaj bi spremljali: kakovost, stroške, zakasnitev, napake. |
| [11 - Agentski protokoli](./11-agentic-protocols/README.md) | Kako MCP, A2A in NLWeb povezujejo agente z orodji, podatki in drugimi agenti. Primeri MCP uporabljajo trenutno različico 2.x Python SDK-ja; potek dela v beležnici poteka znotraj procesa, odvisnosti za oddaljeni A2A pa so neobvezne. | Ugotovite, kje bi standardni protokol poenostavil integracijo, in razlikujte med lokalnim sodelovanjem ter oddaljeno komunikacijo A2A. |
| [12 - Inženirstvo konteksta](./12-context-engineering/README.md) | Kako izbirati, krajšati, izolirati in upravljati kontekst. | Odločite se, kaj sodi v poziv in kaj naj ostane zunaj njega. |
| [13 - Pomnilnik agentov](./13-agent-memory/README.md) | Kako lahko agenti shranijo uporabne informacije za prihodnje interakcije. | Izberite eno varno nastavitev, ki bi si jo vaš predstavitveni primer lahko zapomnil. |
| [14 - Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Gradniki za agente in poteke dela, specifični za ogrodje, ter gostovanje agentov LangChain/in LangGraph v Microsoft Foundry. | Korake v svojem predstavitvenem primeru povežite s koncepti ogrodja. |
| [15 - Agenti za uporabo računalnika](./15-browser-use/README.md) | Kako lahko agenti uporabljajo brskalnik ali uporabniški vmesnik, vključno s primeri iz resničnega sveta, kot je Microsoft Project Opal. | Izberite eno opravilo v brskalniku, za katero bi morala biti še vedno potrebna potrditev uporabnika. |
| [16 - Uvajanje razširljivih agentov](./16-deploying-scalable-agents/README.md) | Kako agenta iz prototipa pretvoriti v razširljivo in opazljivo produkcijsko uvedbo v Microsoft Foundry (gostovani agenti, usmerjanje modelov, predpomnjenje, vrata za vrednotenje, preizkusi delovanja). | Naštejte produkcijske vidike, ki jih vaš predstavitveni primer še ne pokriva: gostovanje, usmerjanje, stroški, vrednotenje. |
| [17 - Ustvarjanje lokalnih agentov umetne inteligence](./17-creating-local-ai-agents/README.md) | Kako zgraditi agente, ki dajejo prednost lokalnemu delovanju in se v celoti izvajajo v vaši napravi s Foundry Local in Qwen (lokalna orodja, lokalni RAG, lokalni MCP). | Odločite se, kateri deli vašega predstavitvenega primera naj ostanejo zasebni in se izvajajo lokalno. |
| [18 - Zaščita agentov umetne inteligence](./18-securing-ai-agents/README.md) | Kako poskrbeti, da je mogoče dejanja agenta bolje revidirati in zaznati posege vanje. | Odločite se, katera dejanja v vašem predstavitvenem primeru je treba beležiti ali zanje ustvariti potrdila. |

## Preverjanje uvedenih agentov s preizkusi delovanja

Ko uvedete agenta (iz lekcije 16), je **preizkus delovanja** najcenejši prvi
preizkus, ali uvedba dejansko odgovarja. Ta repozitorij vsebuje kataloge, pripravljene za izvajanje,
v mapi [tests/](./tests/README.md) za agente, ki jih je mogoče uvesti, iz lekcij
01, 04, 05 in 16, povezane z
[GitHubovim dejanjem](https://github.com/marketplace/actions/ai-smoke-test) AI Smoke Test
. Zaženite jih na zavihku **Actions** po uvedbi agenta iz lekcije.
Preizkusi delovanja so prvo preverjanje – načini vrednotenja brez povezave in s povezavo (v lekcijah 10 in 16)
vam povedo, kako *dober* je agent.

## Ključne zamisli, razložene preprosto

### Orodja

Orodje je nekaj, kar lahko agent pokliče za izvedbo dela zunaj modela. Dobro orodje
ima jasno ime, ozko opredeljeno nalogo, tipizirane vhode, predvidljiv izhod in varen način
obravnave napak.

Za predstavitveni primer pomočnika pri tečaju bi bilo orodje lahko:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG in znanje

RAG agentu pomaga odgovarjati na podlagi izvornega gradiva, namesto da ugiba. V tem
tečaju bi lahko bilo to gradivo v datotekah README lekcij, vzorčni kodi ali zunanjih
virih, povezanih z lekcijami.

Uporabite RAG, kadar mora odgovor temeljiti na dokumentih, podatkih ali trenutnih
projektnih datotekah.

### Načrtovanje

Načrtovanje je uporabno, kadar ima zahteva več kot en korak. Načrti naj bodo kratki in
dovolj pregledni, da jih lahko razvijalec ali uporabnik preveri.

Načrt za predstavitveni primer bi lahko bil:

1. Poišči lekcije, povezane z uporabo orodij.
2. Povzemi najpomembnejše lekcije.
3. Predlagaj eno praktično vajo.

### Kontekst

Kontekst je tisto, kar model vidi v tem trenutku. Zaradi premalo konteksta lahko agent
spregleda pomembne podrobnosti. Zaradi preveč konteksta je lahko agent počasnejši, dražji
ali bolj dovzeten za zmedo.

Dobro inženirstvo konteksta pomeni, da za naslednji klic modela izberete prave informacije
.

### Pomnilnik

Pomnilnik so informacije, shranjene za poznejšo uporabo. Ne shranjujte vsega. Informacije shranite
le, če so uporabne in varne ter jih je mogoče preprosto posodobiti ali izbrisati.

Koristno je lahko na primer pomnjenje, da ima učenec raje primere v Pythonu.
Običajno si ni treba zapomniti občutljivih osebnih podatkov.

### Vrednotenje in opazljivost

Vrednotenje odgovarja na vprašanje: ali je agent ravnal pravilno?

Opazljivost odgovarja na vprašanje: ali lahko vidimo, kako se je to zgodilo?

Pri agentih v produkciji spremljajte klice modela, klice orodij, pridobljeni kontekst,
zakasnitve, stroške, napake in povratne informacije uporabnikov.

### Zaupanje in varnost

Zaupanja vredni agenti potrebujejo več kot le koristen poziv. Uporabljajte orodja z najmanjšimi potrebnimi pravicami,
človeško odobritev za dejanja z velikim učinkom, po potrebi anonimizacijo podatkov ter dnevnike ali
potrdila za dejanja, ki jih je treba revidirati.

## 15-minutna rutina za ponovitev

Po vsaki lekciji uporabite to rutino:

1. **Povzemite lekcijo v enem stavku.**
2. **Poimenujte novo zmožnost agenta.** Na primer: uporaba orodij, pridobivanje informacij,
   načrtovanje, pomnjenje, opazljivost ali varnost.
3. **Dodajte jo v predstavitveni primer pomočnika za tečaj.** Kaj se zdaj spremeni v predstavitvenem primeru?
4. **Poiščite tveganje.** Kaj bi lahko šlo narobe, če bi kdo zlorabil to zmožnost?
5. **Zapišite eno testno vprašanje.** Kako bi preverili, ali se agent vede ustrezno?

## Hitra samoocena

Preden nadaljujete, poskusite odgovoriti na ta vprašanja:

1. Kaj lahko agent naredi sam, česar običajen klepetalni robot ne more?
2. Katero orodje bi vaš agent najprej potreboval in zakaj?
3. Kateri vir znanja bi moral biti podlaga za odgovor agenta?
4. Kateri kontekst bi moral biti vključen v naslednji klic modela?
5. Česa naj si agent zapomni in česa naj ne shranjuje?
6. Kdaj naj agent zaprosi za človeško odobritev?
7. Kateri dnevniki, sledi ali potrdila bi vam pozneje pomagali odpraviti napake v agentu ali ga revidirati?

## Predlagana zaključna vaja

Ob koncu tečaja izdelajte majhnega agenta, ki učencu pomaga pri navigaciji po tem
repozitoriju.

Osnovna različica:

- Sprejmite temo, ki jo vnese uporabnik.
- Poiščite najpomembnejše lekcije.
- Povzemite, kaj naj uporabnik najprej prebere.
- Predlagajte eno praktično nalogo.
- Pokažite, katere datoteke z lekcijami ali povezave so bile uporabljene.

Naprednejša različica:

- Zapomnite si, kateri programski jezik ima učenec najraje.
- Pred odgovorom uporabite preprost načrt.
- Pred končnim odgovorom dodajte korak za samopreverjanje.
- Zabeležite klice orodij in pridobljene vire.
- Pred odpiranjem brskalnika ali izvajanjem nalog avtomatizacije uporabniškega vmesnika prosite za potrditev.

Tako lahko na majhnem, a realističnem projektu vadite uporabo orodij, RAG, načrtovanje,
kontekst, pomnjenje, opazljivost in zaupanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->