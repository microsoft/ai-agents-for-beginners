[![Uvod v agente UI](../../../translated_images/sl/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Kliknite zgornjo sliko in si oglejte videoposnetek te lekcije)_

# Uvod v agente UI in primere njihove uporabe

Dobrodošli v tečaju **Agenti UI za začetnike** tečaju! Ta tečaj vam ponuja temeljno znanje — in delujočo kodo — za začetek ustvarjanja agentov UI od začetka.

Pridite nas pozdravit v skupnosti <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discord</a> — polna je učečih se in ustvarjalcev UI, ki z veseljem odgovorijo na vprašanja.

Preden se lotimo ustvarjanja, se prepričajmo, da res razumemo, kaj agent UI *je* in kdaj ga je smiselno uporabiti.

---

## Uvod

V tej lekciji boste spoznali:

- Kaj so agenti UI in katere različne vrste obstajajo
- Za katere vrste opravil so agenti UI najprimernejši
- Osnovne gradnike, ki jih boste uporabljali pri načrtovanju agentske rešitve

## Cilji učenja

Ob koncu te lekcije boste znali:

- Pojasniti, kaj je agent UI in kako se razlikuje od običajne rešitve UI
- Vedeti, kdaj uporabiti agenta UI (in kdaj ne)
- Zasnovati osnovno agentsko rešitev za resničen problem

---

## Opredelitev agentov UI in njihove vrste

### Kaj so agenti UI?

Preprosto si jih lahko predstavljamo takole:

> **Agenti UI so sistemi, ki velikim jezikovnim modelom (VJM) dejansko omogočajo *izvajanje dejanj* — tako, da jim ponudijo orodja in znanje, s katerimi lahko delujejo v svetu, namesto da le odgovarjajo na pozive.**

Poglejmo si to podrobneje:

- **Sistem** — Agent UI ni le ena sama stvar. Gre za skupek delov, ki delujejo skupaj. Vsak agent ima v svojem jedru tri sestavne dele:
  - **Okolje** — Prostor, v katerem agent deluje. Pri agentu za rezervacijo potovanj bi bila to sama platforma za rezervacije.
  - **Senzorji** — Način, kako agent zaznava trenutno stanje svojega okolja. Naš potovalni agent bi lahko preveril razpoložljivost hotelov ali cene letov.
  - **Aktuatorji** — Način, kako agent izvaja dejanja. Potovalni agent bi lahko rezerviral sobo, poslal potrditev ali preklical rezervacijo.

![Kaj so agenti UI?](../../../translated_images/sl/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Veliki jezikovni modeli** — Agenti so obstajali že pred velikimi jezikovnimi modeli, vendar so prav ti tisto, zaradi česar so sodobni agenti tako zmogljivi. Razumejo naravni jezik, sklepajo o kontekstu in nejasno uporabniško zahtevo pretvorijo v konkreten načrt dejanj.

- **Izvajanje dejanj** — Brez agentskega sistema veliki jezikovni model zgolj ustvarja besedilo. V agentskem sistemu pa lahko dejansko *izvaja* korake — išče po zbirki podatkov, kliče API ali pošilja sporočilo.

- **Dostop do orodij** — Orodja, ki jih agent lahko uporablja, so odvisna od (1) okolja, v katerem deluje, in od tega, (2) kaj mu je razvijalec omogočil. Potovalni agent bi lahko iskal lete, ne pa urejal podatkov o strankah — vse je odvisno od tega, kaj mu povežete.

- **Pomnilnik in znanje** — Agenti imajo lahko kratkoročni pomnilnik (trenutni pogovor) in dolgoročni pomnilnik (zbirko podatkov o strankah, pretekle interakcije). Potovalni agent bi se lahko »spomnil«, da imate raje sedeže ob oknu.

---

### Različne vrste agentov UI

Vsi agenti niso zasnovani enako. V nadaljevanju so predstavljene glavne vrste na primeru agenta za rezervacijo potovanj:

| **Vrsta agenta** | **Kaj počne** | **Primer potovalnega agenta** |
|---|---|---|
| **Preprosti refleksni agenti** | Upoštevajo vnaprej določena pravila — brez pomnilnika in načrtovanja. | Zazna e-poštno sporočilo s pritožbo → posreduje ga službi za pomoč strankam. In to je vse. |
| **Modelno zasnovani refleksni agenti** | Vzdržujejo notranji model sveta in ga posodabljajo, ko se stvari spremenijo. | Spremlja pretekle cene letov in označi proge, na katerih so se cene nenadoma zvišale. |
| **Ciljno usmerjeni agenti** | Imajo cilj in ugotovijo, kako ga korak za korakom doseči. | Rezervira celotno potovanje (lete, avto, hotel) od vaše trenutne lokacije do želenega cilja. |
| **Agenti, ki temeljijo na uporabnosti** | Ne najdejo le *rešitve* — poiščejo *najboljšo* možnost tako, da pretehtajo kompromise. | Uravnoteži stroške in priročnost ter poišče potovanje, ki najbolje ustreza vašim željam. |
| **Učeči se agenti** | Sčasoma se izboljšujejo z učenjem iz povratnih informacij. | Priporočila za prihodnje rezervacije prilagaja glede na rezultate anket po potovanju. |
| **Hierarhični agenti** | Agent na višji ravni razdeli delo na podopravila in jih dodeli agentom na nižji ravni. | Zahteva »prekliči potovanje« se razdeli na preklic leta, hotela in najema avtomobila — vsako opravilo izvede podagent. |
| **Večagentski sistemi (MAS)** | Več neodvisnih agentov, ki sodelujejo (ali tekmujejo). | Sodelovanje: ločeni agenti skrbijo za hotele, lete in zabavo. Tekmovanje: več agentov tekmuje za rezervacijo hotelskih sob po najugodnejši ceni. |

Microsoftove platforme razvrščajo agente tudi glede na to, kdo izvaja orkestracijo — logiko, ki določa, kateri korak sledi. Te izbire platforme so ločene od zgoraj opisanih vrst, ki temeljijo na vedenju: vaš potovalni pomočnik bi lahko uporabljal Microsoftovo orkestracijo ali vašo lastno kodo. Možnosti primerjajte v razdelku [Pregled vrst agentov Microsoft v 2. lekciji](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Kdaj uporabiti agente UI

Samo zato, ker *lahko* uporabite agenta UI, še ne pomeni, da bi ga vedno *morali*. uporabiti. Agenti se zares izkažejo v teh primerih:

![Kdaj uporabiti agente UI?](../../../translated_images/sl/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Odprti problemi** — Ko korakov za rešitev problema ni mogoče vnaprej programirati. Potrebujete veliki jezikovni model, da sproti določi pot do rešitve.
- **Večstopenjski procesi** — Opravila, pri katerih je treba v več korakih uporabljati orodja, ne pa izvesti le enega iskanja ali ustvarjanja.
- **Izboljševanje skozi čas** — Ko želite, da sistem postaja pametnejši na podlagi povratnih informacij uporabnikov ali signalov iz okolja.

Podrobneje bomo obravnavali, kdaj (in kdaj *ne*) uporabiti agente UI, v poznejši lekciji tečaja **Ustvarjanje zaupanja vrednih agentov UI** .

---

## Osnove agentskih rešitev

### Razvoj agentov

Pri ustvarjanju agenta najprej določite, *kaj lahko počne* — njegova orodja, dejanja in vedenja.

V tem tečaju kot glavno platformo uporabljamo **Microsoft Foundry Agent Service** . Podpira:

- modele ponudnikov, kot so OpenAI, Mistral in Meta (Llama)
- licencirane podatke ponudnikov, kot je Tripadvisor
- standardizirane definicije orodij OpenAPI 3.0

### Agentski vzorci

Z velikimi jezikovnimi modeli komunicirate prek pozivov. Pri agentih ne morete vedno ročno pripraviti vsakega poziva — agent mora izvesti dejanja v več korakih. Tu pridejo prav **agentski vzorci** . Gre za strategije za večkratno uporabo, s katerimi lahko pozivanje in orkestracijo velikih jezikovnih modelov izvajate bolj razširljivo in zanesljivo.

Ta tečaj je zasnovan okoli najpogostejših in najuporabnejših agentskih vzorcev.

### Agentska ogrodja

Agentska ogrodja razvijalcem ponujajo že pripravljene predloge, orodja in infrastrukturo za izdelavo agentov. Olajšajo:

- povezovanje orodij in zmogljivosti
- spremljanje delovanja agenta (in odpravljanje napak, kadar gre kaj narobe)
- sodelovanje več agentov

V tem tečaju se osredotočamo na ogrodje **Microsoft Agent Framework (MAF)** za izdelavo agentov, pripravljenih za produkcijsko uporabo.

---

## Primeri kode

Pred zagonom zvezka Python opravite [pripravo tečaja in preverjanja prijave](../00-course-setup/README.md#verify-your-setup). Zadostuje osebni Microsoftov račun z dostopom do projekta Foundry.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Imate vprašanja?

Pridružite se strežniku Discord [Microsoft Foundry](https://discord.com/invite/ATgtXmAS5D) in se povežite z drugimi udeleženci, udeležite uradnih ur ter pridobite odgovore skupnosti na vprašanja o agentih UI.


---

## Preizkus agenta (Izbirno)

Ko se naučite uvajati agente v [16. lekciji](../16-deploying-scalable-agents/README.md), lahko za hitro preverjanje stanja po uvedbi v tej lekciji dodate `TravelAgent` z vnaprej pripravljenim katalogom [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Oglejte si [`tests/README.md`](../tests/README.md) navodila za zagon.

---

## Prejšnja lekcija

[Nastavitev tečaja](../00-course-setup/README.md)

## Naslednja lekcija

[Raziskovanje agentskih ogrodij](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->