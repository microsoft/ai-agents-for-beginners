[![Večagentna zasnova](../../../translated_images/sl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Vzorci večagentne zasnove

Takoj ko začnete delati na projektu, ki vključuje več agentov, morate razmisliti o vzorcu večagentne zasnove. Vendar morda ne bo takoj jasno, kdaj preiti na več agentov in kakšne so njihove prednosti.

## Uvod

Zvezek [za večagentne sisteme](./code_samples/08-python-agent-framework.ipynb) uporablja eno uvedbo Foundry za vse agente. Dokončajte [nastavitev tečaja](../00-course-setup/README.md#verify-your-setup); za ta zvezek povezava z Bingom ni potrebna.

V tej lekciji želimo odgovoriti na naslednja vprašanja:

- V katerih primerih je uporaba več agentov smiselna?
- Kakšne so prednosti uporabe več agentov v primerjavi z enim samim agentom, ki opravlja več nalog?
- Kateri so osnovni gradniki za uvedbo vzorca večagentne zasnove?
- Kako lahko spremljamo medsebojno delovanje več agentov?

## Učni cilji

Po tej lekciji boste znali:

- prepoznati primere, v katerih je uporaba več agentov smiselna;
- prepoznati prednosti uporabe več agentov v primerjavi z enim samim agentom;
- razumeti osnovne gradnike za uvedbo vzorca večagentne zasnove.

Kakšna je širša slika?

*Več agentov je vzorec zasnove, ki omogoča, da več agentov sodeluje pri doseganju skupnega cilja*.

Ta vzorec se pogosto uporablja na različnih področjih, med drugim v robotiki, avtonomnih sistemih in porazdeljenem računalništvu.

## Primeri, v katerih je uporaba več agentov smiselna

V katerih primerih je torej uporaba več agentov smiselna? Takšnih primerov je veliko, uporaba več agentov pa je še posebej koristna v naslednjih primerih:

- **Obsežne delovne obremenitve**: Obsežne delovne obremenitve je mogoče razdeliti na manjše naloge in jih dodeliti različnim agentom, kar omogoča vzporedno obdelavo in hitrejše dokončanje. Primer je obsežna naloga obdelave podatkov.
- **Kompleksne naloge**: Kompleksne naloge je mogoče tako kot obsežne delovne obremenitve razdeliti na manjše podnaloge in jih dodeliti različnim agentom, od katerih se vsak specializira za določen vidik naloge. Dober primer so avtonomna vozila, pri katerih različni agenti upravljajo navigacijo, zaznavanje ovir in komunikacijo z drugimi vozili.
- **Raznolika strokovna znanja**: Različni agenti imajo lahko raznolika strokovna znanja, zato lahko različne vidike naloge obravnavajo učinkoviteje kot en sam agent. Dober primer je zdravstvena oskrba, pri kateri lahko agenti upravljajo diagnostiko, načrte zdravljenja in spremljanje pacientov.

## Prednosti uporabe več agentov v primerjavi z enim samim agentom

Sistem z enim agentom lahko dobro deluje pri preprostih nalogah, pri kompleksnejših pa ima uporaba več agentov več prednosti:

- **Specializacija**: Vsak agent se lahko specializira za določeno nalogo. Če se en sam agent ne specializira, lahko sicer počne vse, vendar se pri kompleksni nalogi zmede glede tega, kaj mora storiti. Lahko na primer opravi nalogo, za katero ni najprimernejši.
- **Razširljivost**: Sisteme je lažje razširiti z dodajanjem novih agentov kot s preobremenjevanjem enega samega agenta.
- **Odpornost na napake**: Če en agent odpove, lahko drugi nadaljujejo z delovanjem, kar zagotavlja zanesljivost sistema.

Oglejmo si primer: uporabniku želimo rezervirati potovanje. Sistem z enim agentom bi moral obravnavati vse vidike rezervacije potovanja, od iskanja letov do rezervacije hotelov in najetih avtomobilov. Za to bi moral imeti agent orodja za obravnavo vseh teh nalog. Tako bi lahko nastal zapleten in monoliten sistem, ki bi ga bilo težko vzdrževati in razširjati. Sistem z več agenti pa bi lahko imel različne agente, specializirane za iskanje letov, rezervacijo hotelov in najem avtomobilov. Sistem bi bil tako bolj modularen, lažji za vzdrževanje in razširljiv.

Primerjajte to z manjšo družinsko potovalno agencijo in franšizno potovalno agencijo. V manjši družinski agenciji bi en agent obravnaval vse vidike rezervacije potovanja, v franšizni agenciji pa bi različni agenti obravnavali različne vidike rezervacije.

## Osnovni gradniki za uvedbo vzorca večagentne zasnove

Preden lahko uvedete vzorec večagentne zasnove, morate razumeti osnovne gradnike, ki ga sestavljajo.

Ponazorimo to s konkretnim primerom rezervacije potovanja za uporabnika. V tem primeru bi osnovni gradniki vključevali:

- **Komunikacija med agenti**: Agenti za iskanje letov, rezervacijo hotelov in najem avtomobilov morajo komunicirati ter si izmenjevati informacije o uporabnikovih željah in omejitvah. Odločiti se morate za protokole in metode te komunikacije. Konkretno to pomeni, da mora agent za iskanje letov komunicirati z agentom za rezervacijo hotelov in tako zagotoviti, da je hotel rezerviran za iste datume kot let. Agenti si morajo torej izmenjati informacije o datumih uporabnikovega potovanja, kar pomeni, da se morate odločiti *kateri agenti si izmenjujejo informacije in kako si jih izmenjujejo*.
- **Mehanizmi usklajevanja**: Agenti morajo usklajevati svoja dejanja, da zagotovijo upoštevanje uporabnikovih želja in omejitev. Uporabnikova želja je lahko hotel v bližini letališča, omejitev pa, da so najeti avtomobili na voljo samo na letališču. Agent za rezervacijo hotelov se mora zato uskladiti z agentom za najem avtomobilov, da se upoštevajo uporabnikove želje in omejitve. To pomeni, da se morate odločiti *kako agenti usklajujejo svoja dejanja*.
- **Arhitektura agentov**: Agenti morajo imeti notranjo strukturo za sprejemanje odločitev in učenje iz interakcij z uporabnikom. To pomeni, da mora imeti agent za iskanje letov notranjo strukturo za odločanje o tem, katere lete priporoči uporabniku. Odločiti se morate torej *kako agenti sprejemajo odločitve in se učijo iz interakcij z uporabnikom*. Primer učenja in izboljševanja agenta je uporaba modela strojnega učenja pri agentu za iskanje letov, ki uporabniku priporoča lete na podlagi njegovih preteklih želja.
- **Preglednost interakcij med več agenti**: Omogočiti morate pregled nad tem, kako več agentov medsebojno deluje. Za to potrebujete orodja in tehnike za sledenje dejavnostim in interakcijam agentov. To lahko vključuje orodja za beleženje in spremljanje, orodja za vizualizacijo ter kazalnike učinkovitosti.
- **Vzorci večagentnih sistemov**: Za uvedbo večagentnih sistemov obstajajo različni vzorci, na primer centralizirane, decentralizirane in hibridne arhitekture. Odločiti se morate, kateri vzorec najbolj ustreza vašemu primeru uporabe.
- **Človek v zanki**: V večini primerov bo v proces vključen človek, agentom pa morate določiti, kdaj naj zaprosijo za človeško posredovanje. Uporabnik lahko na primer zahteva določen hotel ali let, ki ga agenti niso priporočili, ali pa želi pred rezervacijo leta ali hotela podati potrditev.

## Preglednost interakcij med več agenti

Pomembno je, da imate pregled nad tem, kako več agentov medsebojno deluje. Ta preglednost je bistvena za odpravljanje napak, optimizacijo in zagotavljanje učinkovitosti celotnega sistema. Za to potrebujete orodja in tehnike za sledenje dejavnostim in interakcijam agentov. To lahko vključuje orodja za beleženje in spremljanje, orodja za vizualizacijo ter kazalnike učinkovitosti.

Pri rezervaciji potovanja za uporabnika bi lahko imeli na primer nadzorno ploščo, ki prikazuje stanje vsakega agenta, uporabnikove želje in omejitve ter interakcije med agenti. Na njej bi bili lahko prikazani datumi uporabnikovega potovanja, leti, ki jih je priporočil agent za lete, hoteli, ki jih je priporočil hotelski agent, in najeti avtomobili, ki jih je priporočil agent za najem avtomobilov. Tako bi jasno videli, kako agenti sodelujejo in ali so uporabnikove želje in omejitve upoštevane.

Podrobneje si oglejmo vsakega od teh vidikov.

- **Orodja za beleženje in spremljanje**: Za vsako dejanje agenta želite ustvariti zapis. Vnos v dnevnik lahko vsebuje podatke o agentu, ki je izvedel dejanje, izvedenem dejanju, času njegove izvedbe in rezultatu. Te informacije lahko nato uporabite za odpravljanje napak, optimizacijo in še več.

- **Orodja za vizualizacijo**: Orodja za vizualizacijo vam lahko pomagajo na razumljivejši način prikazati interakcije med agenti. Lahko bi na primer imeli graf, ki prikazuje pretok informacij med agenti. Tako bi lahko prepoznali ozka grla, neučinkovitost in druge težave v sistemu.

- **Kazalniki učinkovitosti**: Kazalniki učinkovitosti vam lahko pomagajo spremljati uspešnost večagentnega sistema. Spremljate lahko na primer čas, potreben za dokončanje naloge, število nalog, dokončanih v časovni enoti, in točnost priporočil agentov. Te informacije vam lahko pomagajo prepoznati področja za izboljšave in optimizirati sistem.

## Vzorci večagentnih sistemov

Oglejmo si nekaj konkretnih vzorcev, s katerimi lahko ustvarimo večagentne aplikacije. Tukaj je nekaj zanimivih vzorcev, ki jih velja upoštevati:

### Skupinski klepet

Ta vzorec je uporaben, kadar želite ustvariti aplikacijo za skupinski klepet, v kateri lahko več agentov komunicira med seboj. Značilni primeri uporabe so sodelovanje v skupini, podpora strankam in družabno mreženje.

V tem vzorcu vsak agent predstavlja uporabnika v skupinskem klepetu, sporočila pa si agenti izmenjujejo z uporabo komunikacijskega protokola. Agenti lahko pošiljajo sporočila v skupinski klepet, jih prejemajo iz njega in odgovarjajo na sporočila drugih agentov.

Ta vzorec je mogoče uvesti z uporabo centralizirane arhitekture, v kateri se vsa sporočila usmerjajo prek osrednjega strežnika, ali decentralizirane arhitekture, v kateri si agenti sporočila izmenjujejo neposredno.

![Skupinski klepet](../../../translated_images/sl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Predaja nalog

Ta vzorec je uporaben, kadar želite ustvariti aplikacijo, v kateri si lahko več agentov predaja naloge.

Značilni primeri uporabe so podpora strankam, upravljanje nalog in avtomatizacija poteka dela.

V tem vzorcu vsak agent predstavlja nalogo ali korak v poteku dela, agenti pa si lahko na podlagi vnaprej določenih pravil predajajo naloge.

![Predaja naloge](../../../translated_images/sl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Sodelovalno filtriranje

Ta vzorec je uporaben, kadar želite ustvariti aplikacijo, v kateri lahko več agentov sodeluje pri pripravi priporočil za uporabnike.

Sodelovanje več agentov je smiselno, ker ima lahko vsak agent drugačno strokovno znanje in lahko k pripravi priporočila prispeva na drugačen način.

Oglejmo si primer uporabnika, ki želi priporočilo za najboljšo delnico za nakup na borzi.

- **Strokovnjak za panogo**:. Eden od agentov bi lahko bil strokovnjak za določeno panogo.
- **Tehnična analiza**: Drugi agent bi lahko bil strokovnjak za tehnično analizo.
- **Temeljna analiza**: tretji agent pa bi lahko bil strokovnjak za temeljno analizo. S sodelovanjem lahko ti agenti uporabniku pripravijo celovitejše priporočilo.

![Priporočilo](../../../translated_images/sl/multi-agent-filtering.d959cb129dc9f608.webp)

## Primer: vračilo kupnine

Predstavljajte si, da želi stranka dobiti vračilo kupnine za izdelek. V tem procesu lahko sodeluje kar nekaj agentov, vendar jih razdelimo na agente, ki so posebej namenjeni temu procesu, in splošne agente, ki jih je mogoče uporabiti tudi v drugih procesih.

**Agenti, namenjeni procesu vračila kupnine**:

V procesu vračila kupnine bi lahko sodelovali naslednji agenti:

- **Agent stranke**: Ta agent predstavlja stranko in je odgovoren za začetek postopka vračila kupnine.
- **Agent prodajalca**: Ta agent predstavlja prodajalca in je odgovoren za obdelavo vračila kupnine.
- **Plačilni agent**: Ta agent predstavlja plačilni proces in je odgovoren za vračilo plačila stranki.
- **Agent za reševanje težav**: Ta agent predstavlja proces reševanja težav in je odgovoren za reševanje morebitnih težav, ki se pojavijo med postopkom vračila kupnine.
- **Agent za skladnost**: Ta agent predstavlja proces zagotavljanja skladnosti in je odgovoren za zagotavljanje, da je postopek vračila kupnine skladen s predpisi in pravilniki.

**Splošni agenti**:

Te agente lahko uporabljajo tudi drugi deli vašega podjetja.

- **Agent za pošiljanje**: Ta agent predstavlja postopek pošiljanja in je odgovoren za pošiljanje izdelka nazaj prodajalcu. Uporabite ga lahko tako pri vračilu kupnine kot tudi pri običajnem pošiljanju izdelka, na primer ob nakupu.
- **Agent za povratne informacije**: Ta agent predstavlja proces zbiranja povratnih informacij in je odgovoren za njihovo zbiranje od stranke. Povratne informacije lahko zbirate kadar koli, ne le med postopkom vračila kupnine.
- **Agent za eskalacijo**: Ta agent predstavlja proces eskalacije in je odgovoren za posredovanje težav na višjo raven podpore. To vrsto agenta lahko uporabite pri vsakem procesu, v katerem morate težavo eskalirati.
- **Agent za obveščanje**: Ta agent predstavlja proces obveščanja in je odgovoren za pošiljanje obvestil stranki v različnih fazah postopka vračila kupnine.
- **Analitični agent**: Ta agent predstavlja analitični proces in je odgovoren za analizo podatkov, povezanih s postopkom vračila kupnine.
- **Revizijski agent**: Ta agent predstavlja revizijski proces in je odgovoren za revizijo postopka vračila kupnine ter preverjanje, ali se ta izvaja pravilno.
- **Agent za poročanje**: Ta agent predstavlja proces poročanja in je odgovoren za pripravo poročil o postopku vračila kupnine.
- **Agent za znanje**: Ta agent predstavlja proces upravljanja znanja in je odgovoren za vzdrževanje zbirke znanja z informacijami, povezanimi s postopkom vračila kupnine. Pozna lahko tako vračila kupnine kot tudi druge dele vašega poslovanja.
- **Varnostni agent**: Ta agent predstavlja varnostni proces in je odgovoren za zagotavljanje varnosti postopka vračila kupnine.
- **Agent za kakovost**: Ta agent predstavlja proces zagotavljanja kakovosti in je odgovoren za zagotavljanje kakovosti postopka vračila kupnine.

Zgoraj je navedenih kar nekaj agentov, tako tistih, ki so namenjeni posebej procesu vračila kupnine, kot splošnih agentov, ki jih je mogoče uporabiti tudi v drugih delih vašega podjetja. Upamo, da vam je to dalo predstavo o tem, kako se odločiti, katere agente uporabiti v večagentnem sistemu.

## Naloga

Oblikujte sistem z več agenti za proces podpore strankam. Določite agente, vključene v proces, njihove vloge in odgovornosti ter način njihovega medsebojnega sodelovanja. Upoštevajte tako agente, značilne za proces podpore strankam, kot splošne agente, ki jih lahko uporabite tudi v drugih delih svojega podjetja.

> Preden preberete naslednjo rešitev, malo premislite; morda boste potrebovali več agentov, kot si mislite.

> NAMIG: Razmislite o različnih fazah procesa podpore strankam in tudi o agentih, ki so potrebni za kateri koli sistem.

## Rešitev

[Rešitev](./solution/solution.md)

## Preverjanje znanja

### Vprašanje 1

Kateri scenarij je najprimernejši za sistem z več agenti?

- [ ] A1: Bot za podporo odgovarja na pogosta vprašanja z uporabo ene zbirke znanja in manjšega nabora orodij.
- [ ] A2: Potek dela za vračilo kupnine zahteva ločene vloge za preprečevanje goljufij, plačila in skladnost, vsako z lastnimi orodji, njihove rezultate pa je treba uskladiti.
- [ ] A3: Ista preprosta zahteva za klasifikacijo se pojavi tisočkrat na uro.

### Vprašanje 2

Kdaj je običajno boljša izbira en sam agent?

- [ ] A1: Nalogo je mogoče opraviti z enim sklopom navodil in orodij, brez predaj strokovnjakom.
- [ ] A2: Agent ima dostop do več kot enega orodja.
- [ ] A3: Potek dela zahteva ločene vloge z različnimi dovoljenji in neodvisnimi revizijskimi sledmi.

[Rešitve kviza](./solution/solution-quiz.md)

## Povzetek

V tej lekciji smo obravnavali oblikovalski vzorec sistema z več agenti, vključno s scenariji, v katerih je uporaba več agentov primerna, prednostmi uporabe več agentov v primerjavi z enim samim agentom, gradniki za uvedbo oblikovalskega vzorca sistema z več agenti ter načinom, kako pridobiti vpogled v medsebojno sodelovanje več agentov.

### Imate še vprašanja o oblikovalskem vzorcu sistema z več agenti?

Pridružite se [strežniku Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) ter spoznajte druge udeležence, udeležite se uradnih ur in dobite odgovore na vprašanja o agentih umetne inteligence.

## Dodatni viri

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentacija za Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Oblikovalski vzorci za agentske sisteme</a>


## Prejšnja lekcija

[Načrtovanje zasnove](../07-planning-design/README.md)

## Naslednja lekcija

[Metakognicija pri agentih umetne inteligence](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->