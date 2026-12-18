[![Sissejuhatus tehisintellekti agentidesse](../../../translated_images/et/lesson-1-thumbnail.d21b2c34b32d35bb.webp)](https://youtu.be/3zgm60bXmQk?si=QA4CW2-cmul5kk3D)

> _(Tunni video vaatamiseks klõpsake ülaloleval pildil)_

# Sissejuhatus tehisintellekti agentidesse ja nende kasutusjuhtudesse

Tere tulemast kursusele **Tehisintellekti agendid algajatele** !! See kursus annab teile algteadmised ja praktilise töötava koodi, mille abil alustada tehisintellekti agentide loomist täiesti algusest peale.

Tulge ja öelge tere <a href="https://discord.gg/kzRShWzttr" target="_blank">Azure AI Discordi kogukonnas</a> — seal on palju õppijaid ja tehisintellekti arendajaid, kes vastavad hea meelega teie küsimustele.

Enne ehitamisega alustamist veendume, et saame ikka aru, mis tehisintellekti agent *on* ja millal on mõistlik seda kasutada.

---

## Sissejuhatus

Selles tunnis käsitleme järgmist:

- Mis on tehisintellekti agendid ja milliseid tüüpe on olemas
- Milliste ülesannete jaoks sobivad tehisintellekti agendid kõige paremini
- Peamised ehitusplokid, mida kasutate agentse lahenduse kavandamisel

## Õpieesmärgid

Selle tunni lõpuks oskate:

- Selgitada, mis on tehisintellekti agent ja mille poolest see tavalisest tehisintellekti lahendusest erineb
- Teada, millal kasutada tehisintellekti agenti (ja millal mitte)
- Visandada tegeliku probleemi jaoks lihtsa agendipõhise lahenduse kavandi

---

## Tehisintellekti agentide määratlus ja tüübid

### Mis on tehisintellekti agendid?

Lihtne viis selle mõistmiseks on järgmine:

> **Tehisintellekti agendid on süsteemid, mis võimaldavad suurtel keelemudelitel (LLM-idel) päriselt *tegutseda* — andes neile tööriistu ja teadmisi, et nad saaksid maailmas tegutseda, mitte ainult viipadele vastata.**

Vaatame seda veidi lähemalt:

- **Süsteem** — Tehisintellekti agent ei ole üksainus asi. See koosneb mitmest koos töötavast osast. Igal agendil on kolm põhikomponenti:
  - **Keskkond** — Ruum, kus agent tegutseb. Reisibroneerimise agendi puhul oleks selleks broneerimisplatvorm ise.
  - **Andurid** — Kuidas agent loeb oma keskkonna hetkeseisu. Meie reisibot võib kontrollida hotellide saadavust või lennupileti hindu.
  - **Täiturid** — Kuidas agent tegutseb. Reisibot võib broneerida toa, saata kinnituse või broneeringu tühistada.

![Mis on tehisintellekti agendid?](../../../translated_images/et/what-are-ai-agents.1ec8c4d548af601a.webp)

- **Suured keelemudelid** — Agendid olid olemas juba enne LLM-e, kuid just LLM-id muudavad tänapäeva agendid nii võimsaks. Need suudavad mõista loomulikku keelt, arvestada kontekstiga ja muuta ebamäärase kasutajapäringu konkreetseks tegevuskavaks.

- **Tegevuste sooritamine** — Ilma agendisüsteemita genereerib LLM lihtsalt teksti. Agendisüsteemis saab LLM aga päriselt *täita* samme — otsida andmebaasist, kutsuda API-t või saata sõnumi.

- **Juurdepääs tööriistadele** — Milliseid tööriistu agent kasutada saab, sõltub (1) keskkonnast, kus see töötab, ja sellest, (2) millised tööriistad arendaja talle andis. Reisibot võib saada otsida lende, kuid mitte muuta kliendiandmeid — kõik sõltub sellest, mida te ühendate.

- **Mälu ja teadmised** — Agentidel võib olla lühiajaline mälu (praegune vestlus) ja pikaajaline mälu (kliendiandmebaas, varasemad suhtlused). Reisibot võib näiteks „mäletada“, et eelistate aknaalust kohta.

---

### Tehisintellekti agentide eri tüübid

Kõik agendid pole ühesugused. Järgnevalt vaatame peamisi tüüpe, kasutades läbiva näitena reisibroneerimise agenti:

| **Agendi tüüp** | **Mida see teeb** | **Reisiagendi näide** |
|---|---|---|
| **Lihtsad refleksagendid** | Järgivad kõvakodeeritud reegleid — puudub mälu ja planeerimisvõime. | Näeb kaebusega e-kirja → edastab selle klienditeenindusele. Rohkem midagi ei tee. |
| **Mudelipõhised refleksagendid** | Hoiavad maailma sisemudelit ja ajakohastavad seda, kui olukord muutub. | Jälgib varasemaid lennuhindu ja annab märku, kui mõne marsruudi hind järsku tõuseb. |
| **Eesmärgipõhised agendid** | Seavad endale eesmärgi ja mõtlevad sammhaaval välja, kuidas selleni jõuda. | Broneerib terve reisi (lennud, auto, hotell) alustades teie praegusest asukohast, et viia teid sihtkohta. |
| **Kasulikkuspõhised agendid** | Ei leia lihtsalt *üht* lahendust, vaid leiab *parima* kaaludes eri kompromisse. | Tasakaalustab maksumust ja mugavust, et leida teie eelistustele kõige paremini vastav reis. |
| **Õppivad agendid** | Muutuvad tagasiside põhjal aja jooksul paremaks. | Kohandab tulevasi broneerimissoovitusi reisijärgsete küsitluste tulemuste põhjal. |
| **Hierarhilised agendid** | Kõrgema taseme agent jagab töö alamülesanneteks ja delegeerib need madalama taseme agentidele. | Päring „tühista reis“ jagatakse osadeks: tühista lend, hotell ja autorent — iga ülesandega tegeleb alamagent. |
| **Mitme agendiga süsteemid (MAS)** | Mitu sõltumatut agenti, kes teevad koostööd (või konkureerivad). | Koostööpõhine: eri agendid tegelevad hotellide, lendude ja meelelahutusega. Konkurentsipõhine: mitu agenti püüavad parima hinnaga hotellitube täita. |

Microsofti platvormid liigitavad agente ka selle järgi, kes juhib orkestreerimist — loogikat, mis määrab, milline samm järgmisena tehakse. Need platvormivalikud erinevad eespool kirjeldatud käitumispõhistest tüüpidest: teie reisiassistent võib kasutada Microsofti orkestreerimist või teie enda koodi. Võrrelge võimalusi [tunni 02 ülevaates „Microsofti agenditüübid“](../02-explore-agentic-frameworks/README.md#microsoft-agent-types-at-a-glance).

---

## Millal tehisintellekti agente kasutada

See, et te *saate* tehisintellekti agenti kasutada, ei tähenda, et peaksite seda alati *tegema*. Agendid on eriti kasulikud järgmistes olukordades:

![Millal tehisintellekti agente kasutada?](../../../translated_images/et/when-to-use-ai-agents.54becb3bed74a479.webp)

- **Avatud ülesanded** — Kui probleemi lahendamise samme ei saa ette programmeerida. LLM peab ise dünaamiliselt lahenduskäigu leidma.
- **Mitmest sammust koosnevad protsessid** — Ülesanded, mille puhul on vaja kasutada tööriistu mitme vestlusvooru jooksul, mitte teha ainult üht otsingut või genereerimist.
- **Aja jooksul täiustamine** — Kui soovite, et süsteem muutuks kasutajate tagasiside või keskkonnasignaalide põhjal targemaks.

Vaatame lähemalt, millal (ja millal *mitte*) tehisintellekti agente kasutada, kursuse hilisemas tunnis **Usaldusväärsete tehisintellekti agentide loomine** .

---

## Agentsete lahenduste alused

### Agentide arendamine

Agendi loomisel määratlete kõigepealt *selle võimalused* — selle tööriistad, tegevused ja käitumise.

Sellel kursusel kasutame peamise platvormina **Microsoft Foundry Agent Service’i** . See toetab järgmist:

- Mudelid sellistelt pakkujatelt nagu OpenAI, Mistral ja Meta (Llama)
- Litsentsitud andmed sellistelt pakkujatelt nagu Tripadvisor
- Standardiseeritud OpenAPI 3.0 tööriistade määratlused

### Agendipõhised mustrid

LLM-idega suhtlete viipade kaudu. Agentide puhul ei saa alati iga viipa käsitsi koostada — agent peab saama tegutseda paljude sammude vältel. Siin tulevad appi **agendipõhised mustrid** . Need on taaskasutatavad strateegiad LLM-idele viipade koostamiseks ja nende orkestreerimiseks skaleeritavamal ning usaldusväärsemal viisil.

See kursus põhineb kõige levinumatel ja kasulikumatel agendipõhistel mustritel.

### Agendipõhised raamistikud

Agendipõhised raamistikud pakuvad arendajatele valmis malle, tööriistu ja taristut agentide loomiseks. Need lihtsustavad järgmist:

- Tööriistade ja võimaluste ühendamine
- Agendi tegevuse jälgimine (ja vigade silumine, kui midagi läheb valesti)
- Koostöö mitme agendi vahel

Sellel kursusel keskendume raamistikule **Microsoft Agent Framework (MAF)** tootmiskõlblike agentide loomiseks.

---

## Koodinäited

Enne Pythoni märkmiku käivitamist tehke läbi [kursuse seadistamise ja sisselogimise kontrollid](../00-course-setup/README.md#verify-your-setup). Piisab isiklikust Microsofti kontost, millel on juurdepääs Foundry projektile.

- 🐍 Python: [Agent Framework](./code_samples/01-python-agent-framework.ipynb)
- 🔷 .NET: [Agent Framework](./code_samples/01-dotnet-agent-framework.md)

---

## Küsimusi?

Liituge kogukonnaga [Microsoft Foundry Discordis](https://discord.com/invite/ATgtXmAS5D) et suhelda teiste õppijatega, osaleda nõustamistundides ja saada kogukonnalt vastuseid oma tehisintellekti agentidega seotud küsimustele.


---

## Selle agendi suitsutestimine (Valikuline)

Kui olete õppinud agente juurutama [tunnis 16](../16-deploying-scalable-agents/README.md), saate lisada selle tunni agendile kiire juurutamisjärgse tervisekontrolli `TravelAgent` valmis kataloogi abil [`tests/lesson-01-smoke-tests.json`](../../../tests/lesson-01-smoke-tests.json). Vaadake [`tests/README.md`](../tests/README.md) kuidas seda käivitada.

---

## Eelmine tund

[Kursuse seadistamine](../00-course-setup/README.md)

## Järgmine tund

[Agendipõhiste raamistike uurimine](../02-explore-agentic-frameworks/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->