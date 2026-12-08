# Agenti umetne inteligence za začetnike – študijski vodnik

Ta vodnik uporabljajte kot praktični pripomoček pri napredovanju skozi tečaj. Ni
namenjen nadomestitvi lekcij. Pomaga vam odločiti, kje začeti, na kaj
biti pozorni v posamezni lekciji in kako zamisli povezati v majhen delujoč
primer agenta.

Če ste tukaj prvič, začnite preprosto:

1. Preberite [Nastavitev tečaja](./00-course-setup/README.md).
2. Po vrsti opravite lekcije 01–06.
3. Med učenjem imejte v mislih eno preprosto zamisel za predstavitveni primer.
4. Po vsaki lekciji se vprašajte: »Kaj lahko moj agent zdaj naredi, česar
   prej ni mogel?«

## Preprost predstavitveni primer

Dober način za učenje o agentih je, da skozi celoten tečaj sledite eni zamisli za predstavitveni primer.

Primer: **agent za pomoč pri tečaju**.

Uporabnik vpraša:

> »Želim se naučiti, kako agenti uporabljajo orodja. Poišči ustrezne lekcije, povzemi,
> kaj naj najprej preberem, in mi daj kratko vajo.«

Običajen pogovorni robot lahko odgovarja na podlagi tega, kar že ve. Agent lahko naredi več:

1. **Prebere ali preišče datoteke tečaja** in poišče ustrezne lekcije.
2. **Uporabi orodja** za pridobivanje povezav do lekcij, primerov ali podpornega gradiva.
3. **Načrtuje** kratko učno pot, namesto da poda en sam dolg odgovor.
4. **Uporabi kontekst** trenutnega pogovora, da ostane osredotočen na učenčev
   cilj.
5. **Si zapomni koristne nastavitve** če aplikacija podpira pomnilnik.
6. **Prikaže sledi, navedbe virov ali dnevnike** da lahko uporabnik razume, kaj se je zgodilo.
7. **Uporabi varovalke** pred tveganimi dejanji ali uporabo občutljivih podatkov.

Pri študiju vsake lekcije se vrnite k temu primeru in se vprašajte: katero novo zmožnost
bi ta lekcija dodala?

## Kaj boste znali zgraditi

Do konca tečaja bi morali znati razložiti in zgraditi agentske sisteme,
ki združujejo te dele:

| Del | Pomen v preprostem jeziku | V primeru |
|------|------------------------|-------------|
| Model | Mehanizem za sklepanje, ki razlaga uporabnikovo zahtevo | Razume, da učenec želi lekcije o uporabi orodij |
| Orodja | Funkcije, API-ji, datoteke, brskalniki ali storitve, ki jih agent lahko uporablja | Preišče repozitorij ali pridobi vsebino lekcij |
| Znanje | Dokumenti ali podatki, na katerih temelji odgovor | Datoteke README in gradivo lekcij v tečaju |
| Kontekst | Informacije, vključene v naslednji klic modela | Uporabnikov cilj in rezultati orodij |
| Pomnilnik | Informacije, shranjene za poznejšo uporabo | Učencu so ljubši praktični primeri v Pythonu |
| Načrtovanje | Razčlenitev večjega cilja na manjše korake | Poišči lekcije, jih povzemi in predlagaj vajo |
| Orkestracija | Usmerjanje dela med orodji, koraki ali agenti | Načrtovalec pokliče orodje za iskanje, nato pa orodje za povzemanje |
| Zaupanje | Varnost, zaščita, vrednotenje in opazljivost | Beleži klice orodij in pred dejanji z velikim vplivom vpraša uporabnika |

## Modeli, ponudniki in prijava

Večina primerov za oblak v Pythonu uporablja **Microsoft Agent Framework (MAF)** z
`FoundryChatClient` in namestitvijo modela v projektu **Microsoft Foundry** za svoje delovanje.
Koda agenta in orodja se izvajajo v vaši aplikaciji ali jedru zvezka; klic
`as_agent()` ne ustvari shranjenega agenta Foundry. Nekatere lekcije kličejo Azure
OpenAI neposredno prek Responses API, medtem ko se lekcija 17 izvaja lokalno z
Foundry Local. Upoštevajte predpogoje posamezne lekcije in navodila v razdelku [Nastavitev tečaja](./00-course-setup/README.md).

Za Foundry se prijavite z `az login` v istem okolju kot vaše jedro
Jupyter. Podprt je osebni Microsoftov račun z naročnino Azure;
ne potrebujete službenega ali šolskega računa ali novega najemnika. Projekt Foundry
mora biti v izbranem najemniku in naročnini, prijavljeni uporabnik pa potrebuje
vlogo **Foundry User** v projektu (prej **Azure AI User**) ali enakovredna
dovoljenja za podatkovno ravnino. Nastavitev tečaja pojasnjuje izbiro najemnika, izbirno
`AZURE_TENANT_ID`, dodelitev vlog in preverjanje nastavitev.

Tečaj določa fiksne različice svojih glavnih odvisnosti SDK v [`requirements.txt`](../../requirements.txt).
Nekatere lekcije imajo dodatne predpogoje. Potek dela v lekciji 11 na primer
prikazuje sodelovanje znotraj procesa in ne zahteva A2A SDK; namestite ločeno
določene fiksne različice [izbirnih zahtev A2A](../../11-agentic-protocols/code_samples/requirements-a2a.txt)
samo pri povezovanju z oddaljenim agentom A2A.

Ponudnika izberite glede na lekcijo in svoje okolje:

- **Microsoft Foundry** — glavna pot za uporabo zvezkov agent-framework v oblaku.
- **Azure OpenAI** — nekateri primeri ga uporabljajo neposredno; nastavitve njegove končne točke in namestitve
  so ločene od nastavitev projekta Foundry.
- **Foundry Local** — izvaja modele v napravi prek API-ja, združljivega z OpenAI,
  brez projekta v oblaku. Glejte [Nastavitev tečaja](./00-course-setup/README.md).
- **MiniMax** — izbirni ponudnik, združljiv z OpenAI, za izbrane primere.

Primeri v tečaju ne uporabljajo več GitHub Models, ki je bil julija 2026 ukinjen in
ne podpira Responses API. Stare opombe ob izdajah lahko še vedno omenjajo
prehod.

Za primerjavo **pozivnih agentov Foundry**, **gostovanih agentov**, in izbirnega izvajalnega okolja
**Microsoft Copilot harness** začnite s [pregledom vrst agentov
v lekciji 02](./02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).
Harness je izbira izvajalnega okolja za pozivnega agenta, ne pa ločena vrsta agenta;
še vedno je v predogledni različici in ni priporočljiv za produkcijske obremenitve.

## Izberite svojo učno pot

Celoten tečaj lahko opravite po vrsti ali pa preskočite na pot glede na to, kaj želite
zgraditi.

| Če je vaš cilj ... | Začnite z | Nato preučite |
|-----------------------|------------|------------|
| Razumeti, kaj so agenti | 01, 02, 03 | 04, 05, 06 |
| Zgraditi agenta, ki uporablja orodja | 04 | 05, 07, 14 |
| Zgraditi agenta, ki temelji na RAG | 05 | 04, 06, 12 |
| Zasnovati večstopenjske poteke dela | 07 | 08, 09, 14 |
| Razumeti večagentske sisteme | 08 | 07, 09, 11 |
| Pripraviti agente za produkcijo | 06, 10 | 12, 13, 16, 18 |
| Namestiti in razširjati agente v Foundry | 10, 16 | 06, 13, 18 |
| Zgraditi lokalne agente / agente, zasnovane predvsem za delo brez povezave | 17 | 04, 05, 11 |
| Raziskati protokole in avtomatizacijo brskalnika | 11, 15 | 10, 18 |

Namig: če ste pri agentih začetnik, ne preskočite lekcij 01–06. Spoznali boste
izrazje, ki ga boste potrebovali v preostanku tečaja.

## Vodnik po posameznih lekcijah

| Lekcija | Kaj se naučite | Poskusite po lekciji |
|--------|----------------|---------------------------|
| [01 – Uvod v agente umetne inteligence](./01-intro-to-ai-agents/README.md) | Po čem se agent razlikuje od osnovnega pogovornega robota. | Svojo zamisel za primer razložite kot agenta, ne le kot aplikacijo za klepet. |
| [02 – Agentska ogrodja](./02-explore-agentic-frameworks/README.md) | Kako ogrodja pomagajo pri modelih, orodjih, stanju in potekih dela ter kakšne so razlike med vrstami Microsoftovih agentov. | Izberite, ali vaš primer potrebuje agenta znotraj procesa, shranjenega pozivnega agenta, predogledno izvajalno okolje harness ali gostovanega agenta. |
| [03 – Vzorci agentske zasnove](./03-agentic-design-patterns/README.md) | Pogosti vzorci za zasnovo vedenja agentov. | Pred pisanjem kode skicirajte uporabniško pot. |
| [04 – Uporaba orodij](./04-tool-use/README.md) | Kako agenti kličejo orodja za pridobivanje podatkov ali izvajanje dejanj. | Določite eno orodje, ki bi ga agent v vašem primeru potreboval. |
| [05 – Agentski RAG](./05-agentic-rag/README.md) | Kako pridobivanje informacij utemelji odgovore agenta v dokumentih ali podatkih. | Odločite se, kateri vir znanja naj vaš primer preiskuje. |
| [06 – Zaupanja vredni agenti](./06-building-trustworthy-agents/README.md) | Kako dodati varovalke, nadzor in varnejše vedenje. | Dodajte eno pravilo, ki določa, kdaj naj agent najprej vpraša uporabnika. |
| [07 – Zasnova načrtovanja](./07-planning-design/README.md) | Kako agenti razčlenijo večje cilje na manjše korake. | Za zahtevo v svojem primeru napišite načrt v treh korakih. |
| [08 – Večagentska zasnova](./08-multi-agent/README.md) | Kako zaporedne odvisnosti in vzporedna razvejitev/poteki dela z združevanjem rezultatov usklajujejo specializirane agente. | Odločite se, ali lahko agenti delujejo neodvisno ali pa mora eden prejeti rezultat drugega. |
| [09 – Metakognicija](./09-metacognition/README.md) | Kako lahko agenti pregledajo in izboljšajo lastne rezultate. | Dodajte končno samopreverjanje, preden agent odgovori. |
| [10 – Agenti umetne inteligence v produkciji](./10-ai-agents-production/README.md) | Kaj se spremeni, ko agent preide iz predstavitvenega primera v produkcijo. | Navedite, kaj bi spremljali: kakovost, stroške, zakasnitev, napake. |
| [11 – Agentski protokoli](./11-agentic-protocols/README.md) | Kako MCP, A2A in NLWeb povezujejo agente z orodji, podatki in drugimi agenti. Primeri MCP uporabljajo aktualni Python SDK 2.x; potek dela v zvezku poteka znotraj procesa, odvisnosti za oddaljeni A2A pa so izbirne. | Ugotovite, kje bi standardni protokol lahko poenostavil integracijo, in razlikujte med lokalnim sodelovanjem ter oddaljeno komunikacijo A2A. |
| [12 – Kontekstni inženiring](./12-context-engineering/README.md) | Kako izbrati, skrajšati, izolirati in upravljati kontekst. | Odločite se, kaj sodi v poziv in kaj naj ostane zunaj njega. |
| [13 – Pomnilnik agentov](./13-agent-memory/README.md) | Kako lahko agenti shranjujejo koristne informacije med interakcijami. | Izberite eno varno uporabnikovo nastavitev, ki bi si jo vaš primer lahko zapomnil. |
| [14 – Microsoft Agent Framework](./14-microsoft-agent-framework/README.md) | Gradniki ogrodja za agente in poteke dela ter gostovanje agentov LangChain/LangGraph v Microsoft Foundry. | Korake svojega primera povežite s koncepti ogrodja. |
| [15 – Agenti za uporabo računalnika](./15-browser-use/README.md) | Kako lahko agenti uporabljajo brskalnik ali uporabniški vmesnik, vključno s primeri iz resničnega sveta, kot je Microsoft Project Opal. | Izberite eno opravilo v brskalniku, ki bi moralo še vedno zahtevati uporabnikovo potrditev. |
| [16 – Nameščanje razširljivih agentov](./16-deploying-scalable-agents/README.md) | Kako agenta iz prototipa prenesti v razširljivo in opazljivo produkcijsko okolje v Microsoft Foundry (gostovani agenti, usmerjanje modelov, predpomnjenje, kontrolne točke vrednotenja, osnovni preizkusi). | Naštejte produkcijske vidike, ki jih mora vaš primer še obravnavati: gostovanje, usmerjanje, stroške, vrednotenje. |
| [17 – Ustvarjanje lokalnih agentov umetne inteligence](./17-creating-local-ai-agents/README.md) | Kako zgraditi agente, zasnovane predvsem za lokalno izvajanje, ki v celoti tečejo na vašem računalniku s Foundry Local in Qwen (lokalna orodja, lokalni RAG, lokalni MCP). | Odločite se, kateri deli vašega primera naj ostanejo zasebni in se izvajajo lokalno. |
| [18 – Zaščita agentov umetne inteligence](./18-securing-ai-agents/README.md) | Kako zagotoviti boljšo sledljivost dejanj agentov in lažje zaznavanje posegov vanje. | Odločite se, katera dejanja v vašem primeru je treba beležiti ali zanje izdati potrdilo. |

## Preverjanje nameščenih agentov z osnovnimi preizkusi

Ko namestite agenta (lekcija 16), je **osnovni preizkus** najcenejše prvo
preverjanje, ali nameščeni agent dejansko odgovarja. Ta repozitorij vsebuje za izvajanje pripravljene
kataloge v mapi [tests/](./tests/README.md) za agente, primerne za namestitev, v lekcijah
01, 04, 05 in 16, povezane z GitHubovo akcijo
[AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test) za
preizkušanje. Po namestitvi agenta iz lekcije jih zaženite na zavihku **Actions** v GitHubu.
Osnovni preizkusi so prvo preverjanje — vrednotenje brez povezave in na spletu (lekciji 10 in 16)
pa vam pove, kako *dober* je agent.

## Ključne zamisli v jeziku, prijaznem začetnikom

### Orodja

Orodje je nekaj, kar lahko agent pokliče za opravljanje dela zunaj modela. Dobro orodje
ima jasno ime, ozko določeno nalogo, tipizirane vhode, predvidljiv izhod in varen način
ravnanja ob napaki.

V primeru agenta za pomoč pri tečaju bi lahko bilo orodje:

- `search_lessons(query)`
- `read_lesson(path)`
- `create_practice_task(topic)`

### RAG in znanje

RAG pomaga agentu odgovarjati na podlagi izvornega gradiva, namesto da ugiba. V tem
tečaju so lahko izvorno gradivo datoteke README lekcij, primeri kode ali zunanji
viri, do katerih vodijo povezave iz lekcij.

RAG uporabite, kadar mora odgovor temeljiti na dokumentih, podatkih ali trenutnih
projektnih datotekah.

### Načrtovanje

Načrtovanje je koristno, kadar zahteva obsega več kot en korak. Načrti naj bodo kratki in
dovolj vidni, da jih lahko razvijalec ali uporabnik pregleda.

Načrt za predstavitveni primer bi lahko bil:

1. Poišči lekcije, povezane z uporabo orodij.
2. Povzemi najpomembnejše lekcije.
3. Priporoči eno vajo.

### Kontekst

Kontekst je tisto, kar model vidi v danem trenutku. Zaradi premalo konteksta lahko agent
spregleda pomembne podrobnosti. Zaradi preveč konteksta pa je lahko počasnejši, dražji
ali ga je lažje zmesti.

Dober kontekstni inženiring pomeni izbiro pravih informacij za naslednji klic
modela.

### Pomnilnik

Pomnilnik vsebuje informacije, shranjene za pozneje. Ne shranjujte vsega. Informacije shranite
samo, kadar so koristne, varne in jih je enostavno posodobiti ali izbrisati.

Koristno je lahko na primer, da si agent zapomni: »Učencu so ljubši primeri v Pythonu.«
Običajno si ni dobro zapomniti občutljivih osebnih podatkov.

### Vrednotenje in opazljivost

Vrednotenje odgovarja na vprašanje: ali je agent naredil pravo stvar?

Opazljivost odgovarja na vprašanje: ali lahko vidimo, kako se je to zgodilo?

Pri agentih v produkciji spremljajte klice modela, klice orodij, pridobljeni kontekst,
zakasnitve, stroške, napake in povratne informacije uporabnikov.

### Zaupanje in varnost

Zaupanja vredni agenti potrebujejo več kot le uporaben poziv. Uporabljajte orodja z najmanjšimi potrebnimi privilegiji,
človeško odobritev za dejanja z velikim učinkom, po potrebi redakcijo podatkov ter dnevnike ali
potrdila za dejanja, ki jih je treba revidirati.

## 15-minutna rutina za pregled

To rutino uporabite po vsaki lekciji:

1. **Povzemite lekcijo v enem stavku.**
2. **Poimenujte novo zmožnost agenta.** Na primer: uporaba orodij, pridobivanje informacij,
   načrtovanje, pomnilnik, opazljivost ali varnost.
3. **Dodajte jo v predstavitveni primer pomočnika za tečaj.** Kaj se zdaj spremeni v predstavitvenem primeru?
4. **Poiščite tveganje.** Kaj bi lahko šlo narobe, če bi kdo zlorabil to zmožnost?
5. **Napišite eno testno vprašanje.** Kako bi preverili, ali se agent vede ustrezno?

## Hitra samopreverba

Preden nadaljujete, poskusite odgovoriti na ta vprašanja:

1. Kaj lahko agent naredi sam, česar običajen klepetalni robot ne more?
2. Katero orodje bi vaš agent najprej potreboval in zakaj?
3. Kateri vir znanja bi moral podpreti agentov odgovor?
4. Kateri kontekst bi moral biti vključen v naslednji klic modela?
5. Česa naj se agent spominja in česa naj se izogiba shranjevanju?
6. Kdaj naj agent zaprosi za človeško odobritev?
7. Kateri dnevniki, sledi ali potrdila bi vam pozneje pomagali pri odpravljanju napak ali reviziji agenta?

## Predlagana zaključna vaja

Ob koncu tečaja izdelajte majhnega agenta, ki učencu pomaga pri krmarjenju po tem
repozitoriju.

Najmanjša različica:

- Sprejme temo od uporabnika.
- Poišče najpomembnejše lekcije.
- Povzame, kaj naj uporabnik najprej prebere.
- Predlaga eno praktično nalogo.
- Prikaže, katere datoteke z lekcijami ali povezave je uporabil.

Razširjena različica:

- Zapomni si učenčev prednostni programski jezik.
- Pred odgovorom uporabi preprost načrt.
- Pred končnim odgovorom doda korak samopreverjanja.
- Beleži klice orodij in pridobljene vire.
- Pred odpiranjem brskalnika ali izvajanjem opravil avtomatizacije uporabniškega vmesnika zaprosi za potrditev.

Tako boste na enem projektu na majhen, a realističen način vadili uporabo orodij, RAG, načrtovanje,
kontekst, pomnilnik, opazljivost in zaupanje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->