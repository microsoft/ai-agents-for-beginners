[![Sissejuhatus tehisintellekti agentidesse](../../../translated_images/et/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Selle õppetunni video vaatamiseks klõpsake ülaloleval pildil)_

# Sissejuhatus tehisintellekti agentidesse ja nende kasutusjuhtumitesse

Tere tulemast kursusele **Tehisintellekti agendid algajatele**! See kursus annab teile põhiteadmised — ja töötava koodi — tehisintellekti agentide nullist ehitamise alustamiseks.

Tulge ja öelge tere <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure'i tehisintellekti Discordi kogukonnas</a> — see on täis õppijaid ja tehisintellekti arendajaid, kes vastavad hea meelega teie küsimustele.

Enne ehitamisega alustamist veendume, et mõistame päriselt, mis on tehisintellekti agent ja millal on selle kasutamine mõistlik.

---

## Sissejuhatus

Selles õppetunnis käsitletakse järgmist:

- Mis on tehisintellekti agendid ja milliseid eri tüüpe on olemas
- Milliste ülesannete jaoks sobivad tehisintellekti agendid kõige paremini
- Peamised ehitusplokid, mida kasutate agentse lahenduse kavandamisel

## Õpieesmärgid

Selle õppetunni lõpuks peaksite oskama järgmist:

- Selgitada, mis on tehisintellekti agent ja mille poolest see tavalisest tehisintellektilahendusest erineb
- Teada, millal kasutada tehisintellekti agenti (ja millal mitte)
- Visandada reaalse probleemi jaoks agentse lahenduse põhikavandi

---

## Tehisintellekti agentide ja nende tüüpide määratlus

### Mis on tehisintellekti agendid?

Lihtne viis sellest mõelda on järgmine:

> **Tehisintellekti agendid on süsteemid, mis võimaldavad suurtel keelemudelitel (LLM-idel) päriselt *tegutseda* — andes neile tööriistu ja teadmisi maailmas tegutsemiseks, mitte ainult viipadele vastamiseks.**

Vaatame seda veidi lähemalt:

- **Süsteem** — tehisintellekti agent pole lihtsalt üks asi. See koosneb osadest, mis töötavad koos. Iga agendi keskmes on kolm osa:
  - **Keskkond** — ruum, milles agent tegutseb. Reisibroneeringute agendi puhul oleks selleks broneerimisplatvorm ise.
  - **Andurid** — viis, kuidas agent loeb oma keskkonna hetkeseisu. Meie reisiagent võib kontrollida hotellide saadavust või lennupiletite hindu.
  - **Täiturid** — viis, kuidas agent tegutseb. Reisiagent võib broneerida toa, saata kinnituse või broneeringu tühistada.

![Mis on tehisintellekti agendid?](../../../translated_images/et/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Suured keelemudelid** — agendid olid olemas juba enne suuri keelemudeleid, kuid just need muudavad tänapäevased agendid nii võimsaks. Need suudavad mõista loomulikku keelt, arutleda konteksti üle ning muuta kasutaja ebamäärase soovi konkreetseks tegevuskavaks.

- **Toimingute tegemine** — ilma agendisüsteemita genereerib keelemudel ainult teksti. Agendisüsteemi osana saab keelemudel samme päriselt *täita* — otsida andmebaasist, kutsuda API-t või saata sõnumi.

- **Juurdepääs tööriistadele** — milliseid tööriistu agent kasutada saab, sõltub (1) keskkonnast, milles see töötab, ja (2) sellest, mida arendaja on otsustanud talle anda. Reisiagent võib saada otsida lende, kuid mitte muuta kliendiandmeid — kõik sõltub sellest, mida te seadistate.

- **Mälu ja teadmised** — agentidel võib olla lühiajaline mälu (praegune vestlus) ja pikaajaline mälu (kliendiandmebaas, varasemad suhtlused). Reisiagent võib „mäletada”, et eelistate aknaalust kohta.

---

### Tehisintellekti agentide eri tüübid

Kõik agente ei ehitata ühtemoodi. Siin on ülevaade peamistest tüüpidest, kasutades läbiva näitena reisibroneeringute agenti:

| **Agendi tüüp** | **Mida see teeb** | **Reisiagendi näide** |
|---|---|---|
| **Lihtsad refleksagendid** | Järgivad kõvakodeeritud reegleid — neil pole mälu ega plaanimisvõimet. | Märkab kaebusega e-kirja → edastab selle klienditeenindusele. Rohkemat ei tee. |
| **Mudelipõhised refleksagendid** | Hoiavad maailma sisemudelit ja uuendavad seda, kui asjad muutuvad. | Jälgib varasemaid lennuhindu ja annab märku marsruutidest, mille hinnad järsku tõusevad. |
| **Eesmärgipõhised agendid** | Neil on eesmärk ja nad mõtlevad samm-sammult välja, kuidas selleni jõuda. | Broneerib kogu reisi (lennud, auto, hotell), lähtudes teie praegusest asukohast, et viia teid sihtkohta. |
| **Kasulikkuspõhised agendid** | Ei leia lihtsalt *mingit* lahendust, vaid kaalub kompromisse, et leida *parim* lahendus. | Tasakaalustab kulusid ja mugavust, et leida reis, mis vastab teie eelistustele kõige paremini. |
| **Õppivad agendid** | Muutuvad aja jooksul tagasisidest õppides paremaks. | Kohandab tulevasi broneerimissoovitusi reisijärgsete küsitluste tulemuste põhjal. |
| **Hierarhilised agendid** | Kõrgema taseme agent jaotab töö alamülesanneteks ja delegeerib need madalama taseme agentidele. | „Reisi tühistamise” taotlus jagatakse osadeks: lennu, hotelli ja autorendi tühistamine — igaühega tegeleb alamagent. |
| **Mitme agendi süsteemid (MAS)** | Mitu sõltumatut agenti töötavad koos (või konkureerivad). | Koostöö: eraldi agendid tegelevad hotellide, lendude ja meelelahutusega. Konkurents: mitu agenti konkureerivad selle nimel, et täita hotellitoad parima hinnaga. |

Microsofti platvormidel liigitatakse agente ka selle järgi, kes juhib orkestreerimist — loogikat, mis otsustab, milline samm järgmisena tehakse. Need platvormivalikud erinevad eespool kirjeldatud käitumispõhistest tüüpidest: teie reisiassistent võib kasutada Microsofti orkestreerimist või teie enda koodi. Võrrelge valikuid õppetunni 02 ülevaates [Microsofti agenditüübid lühidalt](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Millal kasutada tehisintellekti agente

See, et te *saate* tehisintellekti agenti kasutada, ei tähenda, et peaksite seda alati *tegema*. Järgmistes olukordades on agendid eriti kasulikud:

![Millal kasutada tehisintellekti agente?](../../../translated_images/et/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Avatud probleemid** — kui probleemi lahendamise samme ei saa ette programmeerida. Keelemudel peab suutma teekonna dünaamiliselt välja mõelda.
- **Mitmeastmelised protsessid** — ülesanded, mille puhul tuleb kasutada tööriistu mitme käigu jooksul, mitte teha üksainus otsing või genereerimine.
- **Aja jooksul täiustamine** — kui soovite, et süsteem muutuks kasutajate tagasiside või keskkonnast saadud signaalide põhjal targemaks.

Uurime hiljem kursusel õppetunnis **Usaldusväärsete tehisintellekti agentide loomine** põhjalikumalt, millal tehisintellekti agente kasutada (ja millal *mitte*).

---

## Agentsete lahenduste alused

### Agentide arendamine

Agendi loomisel määratlete kõigepealt, *mida see teha suudab* — selle tööriistad, toimingud ja käitumisviisid.

Selles kursuses kasutame peamise platvormina **Microsoft Foundry Agent Service'i**. See toetab järgmist:

- Selliste pakkujate mudeleid nagu OpenAI, Mistral ja Meta (Llama)
- Selliste pakkujate litsentsitud andmeid nagu Tripadvisor
- Standardiseeritud OpenAPI 3.0 tööriistamääratlusi

### Agentsed mustrid

Keelemudelitega suhtlete viipade kaudu. Agentide puhul ei saa alati iga viipa käsitsi koostada — agent peab tegutsema paljude sammude jooksul. Siin tulevad mängu **agentsed mustrid**. Need on taaskasutatavad strateegiad keelemudelite viipamiseks ja orkestreerimiseks skaleeritavamal ning usaldusväärsemal viisil.

See kursus on üles ehitatud kõige levinumate ja kasulikumate agentsete mustrite ümber.

### Agentsed raamistikud

Agentsed raamistikud pakuvad arendajatele agentide loomiseks valmis malle, tööriistu ja taristut. Need lihtsustavad järgmist:

- Tööriistade ja võimaluste ühendamine
- Agendi tegevuse jälgimine (ja vigade silumine, kui midagi läheb valesti)
- Koostöö mitme agendi vahel

Selles kursuses keskendume tootmiskõlblike agentide loomisel **Microsoft Agent Frameworkile (MAF)**.

---

## Koodinäited

Enne Pythoni märkmiku käivitamist viige lõpule [kursuse seadistamine ja sisselogimise kontrollid](../00-course-setup/README.md#verify-your-setup). Piisab isiklikust Microsofti kontost, millel on juurdepääs Foundry projektile.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Kas teil on küsimusi?

Liituge [Microsoft Foundry Discordiga](https://discord.com/invite/ATgtXmAS5D), et suhelda teiste õppijatega, osaleda konsultatsioonitundides ja saada kogukonnalt vastuseid oma tehisintellekti agentidega seotud küsimustele.


---

## Selle agendi kiirtestimine (valikuline)

Kui olete õppetunnis [16](../16-deploying-scalable-agents/README.md) õppinud agente juurutama, saate lisada selle õppetunni `TravelAgent`-ile kiire juurutamisjärgse tervisekontrolli, kasutades valmis kataloogi [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Selle käivitamise kohta vaadake juhiseid siit: [`tests/README.md`](../tests/README.md).

---

## Eelmine õppetund

[Kursuse seadistamine](../00-course-setup/README.md)

## Järgmine õppetund

[Agentsete raamistike uurimine](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->