[![Uvod v AI agente](../../../translated_images/sl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite na zgornjo sliko za ogled videoposnetka za to lekcijo)_

# Uvod v AI agente in primere uporabe agentov

Dobrodošli v tečaju **AI agenti za začetnike**! Ta tečaj vam daje temeljno znanje — in dejansko delujočo kodo — za začetek gradnje AI agentov iz nič.

Pridružite se pozdravu v <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord skupnosti</a> — polni so učencev in razvijalcev AI, ki z veseljem odgovorijo na vaša vprašanja.

Preden skočimo v gradnjo, se najprej prepričajmo, da v resnici razumemo, kaj AI agent *je* in kdaj ima smisel, da ga uporabimo.

---

## Uvod

Ta lekcija zajema:

- Kaj so AI agenti in različne vrste, ki obstajajo
- Za katere vrste opravil so AI agenti najbolj primerni
- Osnovne gradnike, ki jih boste uporabili pri načrtovanju agentske rešitve

## Cilji učenja

Do konca te lekcije boste lahko:

- Pojasniti, kaj je AI agent in kako se razlikuje od običajne AI rešitve
- Vedeti, kdaj uporabiti AI agenta (in kdaj ne)
- Načrtovati osnovno zasnovo agentske rešitve za resnični problem

---

## Določitev AI agentov in vrste AI agentov

### Kaj so AI agenti?

Tukaj je enostaven način razmišljanja o tem:

> **AI agenti so sistemi, ki velikim jezikovnim modelom (LLM) dejansko omogočajo *dejanja* — tako, da jim dajo orodja in znanje za delovanje na svetu, ne samo odzivanje na pozive.**

Razčlenimo to malo:

- **Sistem** — AI agent ni samo ena stvar. Je zbirka delov, ki delujejo skupaj. Vsak agent ima v jedru tri dele:
  - **Okolje** — Prostor, v katerem agent deluje. Za potovalnega agenta bi to bila sama platforma za rezervacije.
  - **Senzorje** — Kako agent bere trenutno stanje svojega okolja. Naš potovalni agent lahko preveri razpoložljivost hotelov ali cene letov.
  - **Aktuatorje** — Kako agent ukrepa. Potovalni agent lahko rezervira sobo, pošlje potrditev ali odpove rezervacijo.

![Kaj so AI agenti?](../../../translated_images/sl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veliki jezikovni modeli** — Agenti so obstajali že pred LLM-ji, a LLM-ji so tisti, ki sodobne agente naredijo tako zmogljive. Razumejo naravni jezik, razmišljajo o kontekstu in splošno zahtevo uporabnika pretvorijo v konkreten akcijski načrt.

- **Izvajanje dejanj** — Brez sistema agentov LLM samo ustvari besedilo. V sistemu agentov lahko LLM dejansko *izvede* korake — išče v podatkovni bazi, kliče API, pošlje sporočilo.

- **Dostop do orodij** — Katere orodja lahko agent uporablja, je odvisno od (1) okolja, v katerem deluje, in (2) kaj mu je razvijalec dal. Potovalni agent lahko preišče lete, ne more pa urejati podatkov strank — vse je odvisno od povezav.

- **Spomin + Znanje** — Agenti lahko imajo kratkoročni spomin (trenutni pogovor) in dolgoročni spomin (baza podatkov strank, pretekle interakcije). Potovalni agent si lahko "zapomni", da imate raje sedež ob oknu.

---

### Različne vrste AI agentov

Agentov ni vseh zgrajenih enako. Tukaj je razčlenitev glavnih vrst na primeru potovalnega agenta:

| **Vrsta Agenta** | **Kaj počne** | **Primer potovalnega agenta** |
|---|---|---|
| **Preprosti refleksni agenti** | Sledijo trdno kodiranim pravilom — brez spomina, brez načrtovanja. | Če vidi prijavo pritožbe → jo preda službi za pomoč strankam. To je to. |
| **Model-snovalni refleksni agenti** | Ohranja notranji model sveta in ga posodablja, ko se stvari spremenijo. | Spremlja zgodovinske cene letov in opozarja na nenadno drago ceno poti. |
| **Agent s ciljem** | Ima cilj v mislih in ugotavlja, kako ga doseči korak za korakom. | Rezervira celotno potovanje (lete, avto, hotel) od vaše trenutne lokacije do cilja. |
| **Agent z optimizacijo uporabnosti** | Ne najde samo *rešitve* — najde *najboljšo* s tehtanjem kompromisov. | Uravnava stroške glede na udobje, da najde potovanje, ki najbolje ustreza vašim željam. |
| **Učeči se agenti** | Se skozi čas izboljšujejo z učenjem iz povratnih informacij. | Prilagodi prihodnja priporočila za rezervacije glede na rezultate ankete po potovanju. |
| **Hierarhični agenti** | Visokonivojski agent deli delo na podnaloge in delegira nižjim agentom. | Zahtevek "prekliči potovanje" razdeli na: prekini let, prekini hotel, prekini najem avtomobila — vsak pa obravnava podagent. |
| **Večagentni sistemi (MAS)** | Več neodvisnih agentov, ki sodelujejo (ali konkurirajo). | Sodelovanje: ločeni agenti urejajo hotele, lete in zabavo. Konkurenca: več agentov tekmuje za zapolnitev hotelskih sob po najboljši ceni. |

Microsoftove platforme tudi klasificirajo agente po tem, kdo vodi orkestracijo — logiko, ki odloča, kateri korak je naslednji. Te izbire platform so ločene od vedenjskih vrst zgoraj: vaš potovalni asistent lahko uporablja Microsoftovo orkestracijo ali vašo lastno kodo. Primerjajte možnosti v [Vrste Microsoft agentov na hitro v Lekciji 02](../02-explore-agentic-frameworks/README.md#pregled-microsoftovih-vrst-agentov).

---

## Kdaj uporabljati AI agente

Samo zato, ker *lahko* uporabite AI agenta, ne pomeni, da ga vedno *boste*. Tukaj so situacije, kjer agenti resnično izstopajo:

![Kdaj uporabiti AI agente?](../../../translated_images/sl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Odprti problemi** — Ko koraki za rešitev problema niso vnaprej programirani. Potrebujete, da LLM dinamično ugotovi pot.
- **Večstopenjski procesi** — Opravila, za katera je potrebno uporabljati orodja večkrat zaporedoma, ne samo en sam pogled ali generiranje.
- **Izboljšave v času** — Ko želite, da se sistem izboljšuje na podlagi povratnih informacij uporabnikov ali okoljskih signalov.

O tem, kdaj (in kdaj *ne*) uporabljati AI agente, bomo podrobneje govorili v lekciji **Gradnja zaupanja vrednih AI agentov** kasneje v tečaju.

---

## Osnove agentskih rešitev

### Razvoj agentov

Prvo, kar naredite pri gradnji agenta, je opredeliti *kaj lahko počne* — njegova orodja, dejanja in vedenja.

V tem tečaju uporabljamo **Microsoft Foundry Agent Service** kot glavno platformo. Podpira:

- Modele od ponudnikov, kot so OpenAI, Mistral in Meta (Llama)
- Licencirane podatke od ponudnikov, kot je Tripadvisor
- Standardizirane definicije orodij OpenAPI 3.0

### Agentski vzorci

Komunicirate z LLM-ji preko pozivov. Pri agentih ne morete vedno ročno izdelati vsakega poziva — agent mora ukrepati skozi več korakov. Tukaj pridejo na vrsto **agentski vzorci**. To so ponovno uporabne strategije za pozivanje in orkestracijo LLM-jev na bolj razširljiv in zanesljiv način.

Ta tečaj je strukturiran okoli najpogostejših in najbolj uporabnih agentskih vzorcev.

### Agentski okvirji

Agentski okvirji razvijalcem nudijo pripravljene predloge, orodja in infrastrukturo za gradnjo agentov. Olajšajo:

- Povezovanje orodij in zmogljivosti
- Opazovanje, kaj agent počne (in odpravljanje napak, ko gre kaj narobe)
- Sodelovanje med več agenti

V tem tečaju se osredotočamo na **Microsoft Agent Framework (MAF)** za gradnjo proizvodno pripravljenih agentov.

---

## Primeri kode

Pripravljeni za ogled v akciji? Tukaj so primeri kode za to lekcijo:

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Imate vprašanja?

Pridružite se [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D), da se povežete z drugimi učenci, obiskujete svetovalne ure in dobite odgovore na vprašanja o AI agentih od skupnosti.


---

## Testiranje delovanja tega agenta (neobvezno)

Ko se naučite uvajati agente v [Lekciji 16](../16-deploying-scalable-agents/README.md), lahko dodate hiter zdravstveni pregled po uvajanju za `TravelAgent` te lekcije z vnaprej pripravljeno zbirko [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Oglejte si [`tests/README.md`](../tests/README.md), kako ga zagnati.

---

## Prejšnja lekcija

[Nastavitev tečaja](../00-course-setup/README.md)

## Naslednja lekcija

[Raziskovanje agentskih okvirjev](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->