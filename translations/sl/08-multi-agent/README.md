[![Zasnova z več agenti](../../../translated_images/sl/lesson-8-thumbnail.278a3e4a59137d62.webp)](https://youtu.be/V6HpE9hZEx0?si=A7K44uMCqgvLQVCa)

> _(Kliknite zgornjo sliko za ogled videoposnetka te lekcije)_

# Vzorci zasnove z več agenti

Takoj ko začnete delati na projektu, ki vključuje več agentov, boste morali razmisliti o vzorcu zasnove z več agenti. Vendar morda ne bo takoj jasno, kdaj preiti na več agentov in kakšne so njihove prednosti.

## Uvod

[Beležnica z več agenti](./code_samples/08-python-agent-framework.ipynb) uporablja eno uvedbo Foundry za vse agente. Izvedite [nastavitev tečaja](../00-course-setup/README.md#verify-your-setup); za to beležnico ne potrebujete povezave Bing.

V tej lekciji želimo odgovoriti na naslednja vprašanja:

- V katerih scenarijih je primerna uporaba več agentov?
- Kakšne so prednosti uporabe več agentov v primerjavi z enim samim agentom, ki opravlja več nalog?
- Kateri so gradniki za implementacijo vzorca zasnove z več agenti?
- Kako lahko spremljamo medsebojno interakcijo več agentov?

## Cilji učenja

Po tej lekciji boste znali:

- Prepoznati scenarije, v katerih je primerna uporaba več agentov
- Prepoznati prednosti uporabe več agentov v primerjavi z enim samim agentom.
- Razumeti gradnike za implementacijo vzorca zasnove z več agenti.

Kakšna je širša slika?

*Več agentov je vzorec zasnove, ki več agentom omogoča sodelovanje pri doseganju skupnega cilja*.

Ta vzorec se pogosto uporablja na različnih področjih, vključno z robotiko, avtonomnimi sistemi in porazdeljenim računalništvom.

## Scenariji, primerni za uporabo več agentov

Kateri scenariji so torej primerni za uporabo več agentov? Odgovor je, da je veliko scenarijev, v katerih je uporaba več agentov koristna, zlasti v naslednjih primerih:

- **Obsežne delovne obremenitve**: Obsežne delovne obremenitve je mogoče razdeliti na manjše naloge in jih dodeliti različnim agentom, kar omogoča vzporedno obdelavo in hitrejše dokončanje. Primer tega je obsežna naloga obdelave podatkov.
- **Zapletene naloge**: Zapletene naloge je, podobno kot obsežne delovne obremenitve, mogoče razčleniti na manjše podnaloge in jih dodeliti različnim agentom, od katerih je vsak specializiran za določen vidik naloge. Dober primer so avtonomna vozila, pri katerih različni agenti upravljajo navigacijo, zaznavanje ovir in komunikacijo z drugimi vozili.
- **Raznolika strokovna znanja**: Različni agenti imajo lahko raznolika strokovna znanja, zato lahko različne vidike naloge obravnavajo učinkoviteje kot en sam agent. Dober primer tega je zdravstvo, kjer lahko agenti upravljajo diagnostiko, načrte zdravljenja in spremljanje pacientov.

## Prednosti uporabe več agentov v primerjavi z enim samim agentom

Sistem z enim agentom se lahko dobro obnese pri preprostih nalogah, pri bolj zapletenih nalogah pa lahko uporaba več agentov prinese več prednosti:

- **Specializacija**: Vsak agent je lahko specializiran za določeno nalogo. Če en sam agent ni specializiran, lahko sicer počne vse, vendar se lahko zmede, kaj naj stori, ko se sooči z zapleteno nalogo. Lahko se na primer loti naloge, za katero ni najprimernejši.
- **Razširljivost**: Sisteme je lažje razširiti z dodajanjem agentov kot s preobremenitvijo enega samega agenta.
- **Odpornost na napake**: Če en agent odpove, lahko drugi še naprej delujejo, s čimer se zagotavlja zanesljivost sistema.

Za primer vzemimo rezervacijo potovanja za uporabnika. Sistem z enim agentom bi moral obravnavati vse vidike postopka rezervacije potovanja, od iskanja letov do rezervacije hotelov in najetih avtomobilov. Da bi to dosegel, bi moral imeti en sam agent orodja za obravnavo vseh teh nalog. Tako bi lahko nastal zapleten in monoliten sistem, ki bi ga bilo težko vzdrževati in razširjati. Sistem z več agenti pa bi lahko imel različne agente, specializirane za iskanje letov, rezervacijo hotelov in najetih avtomobilov. Sistem bi bil tako bolj modularen, lažji za vzdrževanje in razširljiv.

Primerjajte to s turistično agencijo, ki jo vodi družinsko podjetje, in turistično agencijo, ki deluje kot franšiza. V družinskem podjetju bi en agent obravnaval vse vidike postopka rezervacije potovanja, medtem ko bi v franšizi različni agenti obravnavali različne vidike tega postopka.

## Gradniki za implementacijo vzorca zasnove z več agenti

Preden lahko implementirate vzorec zasnove z več agenti, morate razumeti gradnike, ki sestavljajo ta vzorec.

Konkretneje si oglejmo primer rezervacije potovanja za uporabnika. V tem primeru bi gradniki vključevali:

- **Komunikacija med agenti**: Agenti za iskanje letov, rezervacijo hotelov in najetih avtomobilov morajo komunicirati in si izmenjevati informacije o uporabnikovih željah in omejitvah. Odločiti se morate o protokolih in načinih te komunikacije. Konkretno to pomeni, da mora agent za iskanje letov komunicirati z agentom za rezervacijo hotelov, da se zagotovi rezervacija hotela za iste datume kot let. Agenti si morajo torej izmenjati informacije o uporabnikovih datumih potovanja, kar pomeni, da se morate odločiti, *kateri agenti si izmenjujejo informacije in kako si jih izmenjujejo*.
- **Mehanizmi usklajevanja**: Agenti morajo uskladiti svoja dejanja, da zagotovijo upoštevanje uporabnikovih želja in omejitev. Uporabnikova želja je lahko, da želi hotel blizu letališča, omejitev pa je lahko, da so najeti avtomobili na voljo samo na letališču. To pomeni, da mora agent za rezervacijo hotelov uskladiti svoje delovanje z agentom za rezervacijo najetih avtomobilov, da zagotovi upoštevanje uporabnikovih želja in omejitev. Zato se morate odločiti, *kako agenti usklajujejo svoja dejanja*.
- **Arhitektura agentov**: Agenti morajo imeti notranjo strukturo za sprejemanje odločitev in učenje iz interakcij z uporabnikom. To pomeni, da mora agent za iskanje letov imeti notranjo strukturo za sprejemanje odločitev o tem, katere lete priporočiti uporabniku. Zato se morate odločiti, *kako agenti sprejemajo odločitve in se učijo iz interakcij z uporabnikom*. Primer tega, kako se agent uči in izboljšuje, je uporaba modela strojnega učenja pri agentu za iskanje letov, da uporabniku priporoča lete na podlagi njegovih preteklih želja.
- **Preglednost interakcij med več agenti**: Spremljati morate, kako več agentov medsebojno komunicira. To pomeni, da potrebujete orodja in tehnike za spremljanje dejavnosti in interakcij agentov. To lahko vključuje orodja za beleženje in nadzor, orodja za vizualizacijo ter metrike učinkovitosti.
- **Vzorci za več agentov**: Za implementacijo sistemov z več agenti obstajajo različni vzorci, kot so centralizirane, decentralizirane in hibridne arhitekture. Odločiti se morate za vzorec, ki najbolj ustreza vašemu primeru uporabe.
- **Človek v zanki**: V večini primerov bo v zanki tudi človek, agentom pa morate določiti, kdaj naj zahtevajo človeško posredovanje. To se lahko zgodi, ko uporabnik zahteva določen hotel ali let, ki ga agenti niso priporočili, ali ko pred rezervacijo leta ali hotela zahteva potrditev.

## Preglednost interakcij med več agenti

Pomembno je, da lahko spremljate, kako več agentov medsebojno komunicira. Ta preglednost je bistvena za odpravljanje napak, optimizacijo in zagotavljanje učinkovitosti celotnega sistema. Za to potrebujete orodja in tehnike za spremljanje dejavnosti in interakcij agentov. To lahko vključuje orodja za beleženje in nadzor, orodja za vizualizacijo ter metrike učinkovitosti.

Na primer, pri rezervaciji potovanja za uporabnika lahko uporabite nadzorno ploščo, ki prikazuje stanje vsakega agenta, uporabnikove želje in omejitve ter interakcije med agenti. Na tej nadzorni plošči bi lahko prikazali uporabnikove datume potovanja, lete, ki jih je priporočil agent za lete, hotele, ki jih je priporočil hotelski agent, in najete avtomobile, ki jih je priporočil agent za najem avtomobilov. Tako bi dobili jasen pregled nad tem, kako agenti medsebojno komunicirajo in ali upoštevajo uporabnikove želje in omejitve.

Podrobneje si oglejmo vse te vidike.

- **Orodja za beleženje in nadzor**: Za vsako dejanje agenta je smiselno ustvariti dnevniški zapis. Vnos v dnevnik lahko vsebuje podatke o agentu, ki je izvedel dejanje, izvedenem dejanju, času izvedbe in izidu dejanja. Te informacije lahko nato uporabite za odpravljanje napak, optimizacijo in še več.

- **Orodja za vizualizacijo**: Orodja za vizualizacijo vam lahko pomagajo na bolj intuitiven način prikazati interakcije med agenti. Uporabite lahko na primer graf, ki prikazuje potek informacij med agenti. To vam lahko pomaga prepoznati ozka grla, neučinkovitosti in druge težave v sistemu.

- **Metrike učinkovitosti**: Metrike učinkovitosti vam lahko pomagajo spremljati uspešnost sistema z več agenti. Spremljate lahko na primer čas, potreben za dokončanje naloge, število dokončanih nalog na časovno enoto in točnost priporočil agentov. Te informacije vam lahko pomagajo prepoznati področja za izboljšave in optimizirati sistem.

## Vzorci za več agentov

Oglejmo si nekaj konkretnih vzorcev, ki jih lahko uporabimo za ustvarjanje aplikacij z več agenti. Tukaj je nekaj zanimivih vzorcev, o katerih je vredno razmisliti:

### Skupinski klepet

Ta vzorec je uporaben, kadar želite ustvariti aplikacijo za skupinski klepet, v kateri lahko več agentov komunicira med seboj. Tipični primeri uporabe tega vzorca vključujejo skupinsko sodelovanje, podporo strankam in družabna omrežja.

V tem vzorcu vsak agent predstavlja uporabnika v skupinskem klepetu, sporočila pa se med agenti izmenjujejo prek protokola za sporočanje. Agenti lahko pošiljajo sporočila v skupinski klepet, prejemajo sporočila iz njega in odgovarjajo na sporočila drugih agentov.

Ta vzorec je mogoče implementirati s centralizirano arhitekturo, v kateri se vsa sporočila usmerjajo prek osrednjega strežnika, ali z decentralizirano arhitekturo, v kateri se sporočila izmenjujejo neposredno.

![Skupinski klepet](../../../translated_images/sl/multi-agent-group-chat.ec10f4cde556babd.webp)

### Predaja

Ta vzorec je uporaben, kadar želite ustvariti aplikacijo, v kateri si lahko več agentov predaja naloge.

Tipični primeri uporabe tega vzorca vključujejo podporo strankam, upravljanje nalog in avtomatizacijo poteka dela.

V tem vzorcu vsak agent predstavlja nalogo ali korak v poteku dela, agenti pa lahko na podlagi vnaprej določenih pravil predajo naloge drugim agentom.

![Predaja](../../../translated_images/sl/multi-agent-hand-off.4c5fb00ba6f8750a.webp)

### Sodelovalno filtriranje

Ta vzorec je uporaben, kadar želite ustvariti aplikacijo, v kateri lahko več agentov sodeluje pri pripravi priporočil za uporabnike.

Več agentov naj sodeluje zato, ker ima lahko vsak od njih drugačna strokovna znanja in lahko na različne načine prispeva k pripravi priporočil.

Vzemimo primer uporabnika, ki želi priporočilo o najboljši delnici za nakup na borzi.

- **Strokovnjak za panogo**:. En agent je lahko strokovnjak za določeno panogo.
- **Tehnična analiza**: Drug agent je lahko strokovnjak za tehnično analizo.
- **Temeljna analiza**: še en agent pa je lahko strokovnjak za temeljno analizo. S sodelovanjem lahko ti agenti uporabniku ponudijo celovitejše priporočilo.

![Priporočilo](../../../translated_images/sl/multi-agent-filtering.d959cb129dc9f608.webp)

## Scenarij: postopek vračila kupnine

Predstavljajte si scenarij, v katerem želi stranka dobiti povračilo za izdelek. V ta postopek je lahko vključenih kar nekaj agentov, vendar jih razdelimo na agente, značilne za ta postopek, in splošne agente, ki jih je mogoče uporabiti tudi v drugih postopkih.

**Agenti, značilni za postopek vračila kupnine**:

V postopek vračila kupnine bi lahko bili vključeni naslednji agenti:

- **Agent stranke**: Ta agent predstavlja stranko in je odgovoren za začetek postopka vračila kupnine.
- **Agent prodajalca**: Ta agent predstavlja prodajalca in je odgovoren za obdelavo vračila kupnine.
- **Plačilni agent**: Ta agent predstavlja postopek plačila in je odgovoren za vračilo strankinega plačila.
- **Agent za reševanje težav**: Ta agent predstavlja postopek reševanja težav in je odgovoren za reševanje morebitnih težav, ki se pojavijo med postopkom vračila kupnine.
- **Agent za skladnost**: Ta agent predstavlja postopek zagotavljanja skladnosti in je odgovoren za zagotavljanje, da je postopek vračila kupnine skladen s predpisi in pravilniki.

**Splošni agenti**:

Te agente lahko uporabljajo tudi drugi deli vašega podjetja.

- **Agent za pošiljanje**: Ta agent predstavlja postopek pošiljanja in je odgovoren za pošiljanje izdelka nazaj prodajalcu. Ta agent se lahko uporablja tako za postopek vračila kupnine kot tudi za običajno pošiljanje izdelka, kupljenega na primer z nakupom.
- **Agent za povratne informacije**: Ta agent predstavlja postopek zbiranja povratnih informacij in je odgovoren za njihovo zbiranje od stranke. Povratne informacije je mogoče pridobiti kadar koli, ne le med postopkom vračila kupnine.
- **Agent za stopnjevanje**: Ta agent predstavlja postopek stopnjevanja in je odgovoren za posredovanje težav višji ravni podpore. To vrsto agenta lahko uporabite v vsakem postopku, pri katerem morate težavo posredovati na višjo raven.
- **Agent za obveščanje**: Ta agent predstavlja postopek obveščanja in je odgovoren za pošiljanje obvestil stranki v različnih fazah postopka vračila kupnine.
- **Analitični agent**: Ta agent predstavlja postopek analize in je odgovoren za analiziranje podatkov, povezanih s postopkom vračila kupnine.
- **Revizijski agent**: Ta agent predstavlja postopek revizije in je odgovoren za revizijo postopka vračila kupnine, da zagotovi njegovo pravilno izvajanje.
- **Agent za poročanje**: Ta agent predstavlja postopek poročanja in je odgovoren za pripravo poročil o postopku vračila kupnine.
- **Agent za znanje**: Ta agent predstavlja proces upravljanja znanja in je odgovoren za vzdrževanje zbirke znanja z informacijami, povezanimi s postopkom vračila kupnine. Ta agent lahko pozna tako vračila kupnine kot tudi druge dele vašega podjetja.
- **Varnostni agent**: Ta agent predstavlja varnostni postopek in je odgovoren za zagotavljanje varnosti postopka vračila kupnine.
- **Agent za kakovost**: Ta agent predstavlja postopek zagotavljanja kakovosti in je odgovoren za zagotavljanje kakovosti postopka vračila kupnine.

Zgoraj je naštetih kar nekaj agentov, tako tistih, ki so značilni za postopek vračila kupnine, kot tudi splošnih agentov, ki jih je mogoče uporabiti v drugih delih vašega podjetja. Upamo, da vam je to dalo predstavo o tem, kako se lahko odločite, katere agente uporabiti v sistemu z več agenti.

## Naloga

Načrtujte večagentni sistem za proces podpore strankam. Opredelite agente, vključene v proces, njihove vloge in odgovornosti ter način njihovega medsebojnega sodelovanja. Upoštevajte tako agente, značilne za proces podpore strankam, kot tudi splošne agente, ki jih je mogoče uporabiti v drugih delih vašega podjetja.

> Preden preberete naslednjo rešitev, dobro premislite; morda boste potrebovali več agentov, kot si mislite.

> NASVET: Razmislite o različnih fazah procesa podpore strankam in tudi o agentih, ki so potrebni za kateri koli sistem.

## Rešitev

[Rešitev](./solution/solution.md)

## Preverjanje znanja

### Vprašanje 1

Kateri scenarij je najprimernejši za večagentni sistem?

- [ ] A1: Bot za podporo odgovarja na pogosta vprašanja z uporabo ene zbirke znanja in manjšega nabora orodij.
- [ ] A2: Potek vračila kupnine zahteva ločene vloge za odkrivanje goljufij, plačila in skladnost, vsaka s svojimi orodji, njihove rezultate pa je treba uskladiti.
- [ ] A3: Ista preprosta zahteva za razvrščanje prispe tisočkrat na uro.

### Vprašanje 2

Kdaj je običajno boljša izbira en sam agent?

- [ ] A1: Nalogo je mogoče opraviti z enim naborom navodil in orodij, brez predaj strokovnjakom.
- [ ] A2: Agent ima dostop do več kot enega orodja.
- [ ] A3: Potek dela zahteva ločene vloge z različnimi dovoljenji in neodvisnimi revizijskimi sledmi.

[Rešitve kviza](./solution/solution-quiz.md)

## Povzetek

V tej lekciji smo si ogledali večagentni oblikovalski vzorec, vključno s scenariji, v katerih je uporaba več agentov primerna, prednostmi uporabe več agentov namesto enega samega agenta, gradniki za uvedbo večagentnega oblikovalskega vzorca in načini za spremljanje medsebojnega sodelovanja več agentov.

### Imate še vprašanja o večagentnem oblikovalskem vzorcu?

Pridružite se strežniku [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), kjer boste spoznali druge udeležence, se udeležili ur za vprašanja in dobili odgovore na vprašanja o agentih UI.

## Dodatni viri

- <a href="https://learn.microsoft.com/agent-framework/overview/" target="_blank">Dokumentacija ogrodja Microsoft Agent Framework</a>
- <a href="https://www.analyticsvidhya.com/blog/2024/10/agentic-design-patterns/" target="_blank">Oblikovalski vzorci agentnih sistemov</a>


## Prejšnja lekcija

[Načrtovanje zasnove](../07-planning-design/README.md)

## Naslednja lekcija

[Metakognicija pri agentih UI](../09-metacognition/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->