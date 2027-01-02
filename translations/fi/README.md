# Tekoälyagentit aloittelijoille – kurssi

![Tekoälyagentit aloittelijoille](../../translated_images/fi/repo-thumbnailv3.917487e234b90100.webp)

## Kurssi, joka opettaa kaiken, mitä sinun tarvitsee tietää tekoälyagenttien rakentamisen aloittamisesta

[![GitHub-lisenssi](https://img.shields.io/github/license/microsoft/ai-agents-for-beginners.svg)](https://github.com/microsoft/ai-agents-for-beginners/blob/master/LICENSE?WT.mc_id=academic-105485-koreyst)
[![GitHub-avustajat](https://img.shields.io/github/contributors/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/graphs/contributors/?WT.mc_id=academic-105485-koreyst)
[![GitHub-ongelmat](https://img.shields.io/github/issues/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/issues/?WT.mc_id=academic-105485-koreyst)
[![GitHubin pull-pyynnöt](https://img.shields.io/github/issues-pr/microsoft/ai-agents-for-beginners.svg)](https://GitHub.com/microsoft/ai-agents-for-beginners/pulls/?WT.mc_id=academic-105485-koreyst)
[![Pull-pyynnöt tervetulleita](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com?WT.mc_id=academic-105485-koreyst)

### 🌐 Monikielinen tuki

#### Käännöksiä ylläpitää [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerianpidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [punjabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakki](../sk/README.md) | [sloveeni](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Haluatko kloonata paikallisesti??**
>
> Tämä repositorio sisältää yli 50 kielikäännöstä, mikä kasvattaa latauskokoa huomattavasti. Voit kloonata sen ilman käännöksiä käyttämällä harvaa ulosottoa:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/ai-agents-for-beginners.git
> cd ai-agents-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/ai-agents-for-beginners.git
> cd ai-agents-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Tämä sisältää kaiken, mitä tarvitset kurssin suorittamiseen, ja lataus on paljon nopeampi.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

**Katso lisätietoja muista kielivaihtoehdoista: [Co-op Translatorin tukemat kielet](https://github.com/Azure/co-op-translator/blob/main/docs/supported-languages.md).**

[![GitHub-seuraajat](https://img.shields.io/github/watchers/microsoft/ai-agents-for-beginners.svg?style=social&label=Watch)](https://GitHub.com/microsoft/ai-agents-for-beginners/watchers/?WT.mc_id=academic-105485-koreyst)
[![GitHub-haarautumat](https://img.shields.io/github/forks/microsoft/ai-agents-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/ai-agents-for-beginners/network/?WT.mc_id=academic-105485-koreyst)
[![GitHub-tähdet](https://img.shields.io/github/stars/microsoft/ai-agents-for-beginners.svg?style=social&label=Star)](https://GitHub.com/microsoft/ai-agents-for-beginners/stargazers/?WT.mc_id=academic-105485-koreyst)

[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/ATgtXmAS5D)](https://discord.com/invite/ATgtXmAS5D)


## 🌱 Aloittaminen

Tällä kurssilla käsitellään tekoälyagenttien rakentamisen perusteita. Jokaisella oppitunnilla on oma aiheensa, joten voit aloittaa mistä haluat!

Kurssia voi käyttää useilla kielillä. Siirry [täältä saatavilla oleviin kieliversioihin](#-multi-language-support). 

Jos kaipaat suositeltua oppimispolkua ja oppituntikohtaisia kertauskysymyksiä, katso [Opiskeluopas](./STUDY_GUIDE.md).

Jos rakennat ensimmäistä kertaa generatiivisen tekoälyn malleilla, tutustu kurssiimme [Generatiivinen tekoäly aloittelijoille](https://aka.ms/genai-beginners) joka sisältää 21 oppituntia GenAI:n avulla rakentamisesta.

Muista [antaa tähti (🌟) tälle repositoriolle](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars?WT.mc_id=academic-105485-koreyst) ja [forkata tämä repositorio](https://github.com/microsoft/ai-agents-for-beginners/fork) koodin suorittamista varten.

### Tutustu muihin oppijoihin ja saat vastauksia kysymyksiisi

Jos jäät jumiin tai sinulla on kysyttävää tekoälyagenttien rakentamisesta, liity tähän tarkoitukseen varattuun Discord-kanavaamme [Microsoft Foundry Discordissa](https://aka.ms/ai-agents/discord).

### Mitä tarvitset 

Tämän kurssin jokaisella oppitunnilla on koodiesimerkkejä, jotka löytyvät kansiosta code_samples Voit [forkata tämän repositorion](https://github.com/microsoft/ai-agents-for-beginners/fork) luodaksesi oman kopiosi.  

Pythonin Jupyter-muistikirjat suorittavat Microsoft Agent Framework -agentteja Jupyter-ytimessäsi ja kutsuvat Responses APIa Microsoft Foundry -projektissa. Muistikirjan suorittaminen ei ota agenttia käyttöön. Myöhemmillä oppitunneilla käsitellään hallittuja promptiagentteja sekä oman koodin käyttöönottoa isännöitynä agenttina.

- [Microsoft Foundry](https://aka.ms/ai-agents-beginners/ai-foundry) — pilviesimerkkien käyttö edellyttää Azure-tilausta. Voit käyttää henkilökohtaista Microsoft-tiliä; työ- tai koulutiliä eikä uutta vuokraajaa tarvita. Katso [Kurssin määritys](./00-course-setup/README.md) kirjautumisesta ja projektin käyttöoikeuksista.

Tällä kurssilla käytetään seuraavia Microsoftin tekoälyagenttikehyksiä ja -palveluja:

- [Microsoft Agent Framework (MAF)](https://learn.microsoft.com/agent-framework/overview/)
- [Microsoft Foundry Agent Service](https://learn.microsoft.com/en-us/azure/foundry/agents/overview)

Jotkin koodiesimerkit tukevat myös vaihtoehtoisia OpenAI-yhteensopivia palveluntarjoajia, kuten [MiniMax](https://platform.minimaxi.com/), joka tarjoaa laajan kontekstin malleja (enintään 204 000 tokenin kokoisella kontekstilla). Katso [Kurssin määritys](./00-course-setup/README.md) määritystietoja.

Lisätietoja tämän kurssin koodin suorittamisesta saat siirtymällä sivulle [Kurssin määritys](./00-course-setup/README.md).

## 🙏 Haluatko auttaa?

Onko sinulla ehdotuksia tai oletko löytänyt kirjoitus- tai koodivirheitä? [Ilmoita ongelmasta](https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst) tai [Luo pull-pyyntö](https://github.com/microsoft/ai-agents-for-beginners/pulls?WT.mc_id=academic-105485-koreyst)



## 📂 Jokainen oppitunti sisältää

- Kirjallisen oppitunnin README-tiedostossa sekä saatavilla olevan videon
- Python- ja/tai .NET-koodiesimerkkejä; useimmissa Pythonin pilviesimerkeissä käytetään Microsoft Agent Frameworkia Microsoft Foundryn kanssa
- Linkkejä lisämateriaaleihin oppimisen jatkamiseksi


## 🗃️ Oppitunnit

| **Oppitunti**                                   | **Teksti ja koodi**                                    | **Video**                                                  | **Lisäoppimista**                                                                     |
|----------------------------------------------|----------------------------------------------------|------------------------------------------------------------|----------------------------------------------------------------------------------------|
| Johdanto tekoälyagentteihin ja niiden käyttötapauksiin       | [Linkki](./01-intro-to-ai-agents/README.md)          | [Video](https://youtu.be/3zgm60bXmQk?si=z8QygFvYQv-9WtO1)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Tekoälyagenttikehysten tarkastelu              | [Linkki](./02-explore-agentic-frameworks/README.md)  | [Video](https://youtu.be/ODwF-EZo_O8?si=Vawth4hzVaHv-u0H)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Tekoälyagenttien suunnittelumallien ymmärtäminen     | [Linkki](./03-agentic-design-patterns/README.md)     | [Video](https://youtu.be/m9lM8qqoOEA?si=BIzHwzstTPL8o9GF)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Työkalujen käytön suunnittelumalli                      | [Linkki](./04-tool-use/README.md)                    | [Video](https://youtu.be/vieRiPRx-gI?si=2z6O2Xu2cu_Jz46N)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Agenttipohjainen RAG                                  | [Linkki](./05-agentic-rag/README.md)                 | [Video](https://youtu.be/WcjAARvdL7I?si=gKPWsQpKiIlDH9A3)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Luotettavien tekoälyagenttien rakentaminen               | [Linkki](./06-building-trustworthy-agents/README.md) | [Video](https://youtu.be/iZKkMEGBCUQ?si=jZjpiMnGFOE9L8OK ) | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Suunnittelun suunnittelumalli                      | [Linkki](./07-planning-design/README.md)             | [Video](https://youtu.be/kPfJ2BrBCMY?si=6SC_iv_E5-mzucnC)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Moniagenttijärjestelmän suunnittelumalli                   | [Linkki](./08-multi-agent/README.md)                 | [Video](https://youtu.be/V6HpE9hZEx0?si=rMgDhEu7wXo2uo6g)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Metakognition suunnittelumalli                 | [Linkki](./09-metacognition/README.md)               | [Video](https://youtu.be/His9R6gw6Ec?si=8gck6vvdSNCt6OcF)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Tekoälyagentit tuotantokäytössä                      | [Linkki](./10-ai-agents-production/README.md)        | [Video](https://youtu.be/l4TP6IyJxmQ?si=31dnhexRo6yLRJDl)  | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Agenttiprotokollien käyttö (MCP, A2A ja NLWeb) | [Linkki](./11-agentic-protocols/README.md)           | [Video](https://youtu.be/X-Dh9R3Opn8)                                 | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Tekoälyagenttien kontekstisuunnittelu            | [Linkki](./12-context-engineering/README.md)         | [Video](https://youtu.be/F5zqRV7gEag)                                 | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |
| Agenttien muistin hallinta                      | [Linkki](./13-agent-memory/README.md)     |      [Video](https://youtu.be/QrYbHesIxpw?si=vZkVwKrQ4ieCcIPx)                                                      |                                                                                        |
| Microsoft Agent Frameworkin tarkastelu                         | [Linkki](./14-microsoft-agent-framework/README.md)                            |                                                            |                                                                                        |
| Tietokonetta käyttävien agenttien rakentaminen (CUA)           | [Linkki](./15-browser-use/README.md)     |                                                            | [Linkki](https://docs.browser-use.com/examples/templates/playwright-integration)         |
| Skaalautuvien agenttien käyttöönotto                    | [Linkki](./16-deploying-scalable-agents/README.md) |                                                    | [Linkki](https://learn.microsoft.com/azure/foundry/agents/overview)                      |
| Paikallisten tekoälyagenttien luominen                     | [Linkki](./17-creating-local-ai-agents/README.md)  |                                                    | [Linkki](https://learn.microsoft.com/azure/foundry-local/get-started)                   |
| Tekoälyagenttien suojaaminen                           | [Linkki](./18-securing-ai-agents/README.md)  |                                                            | [Linkki](https://aka.ms/ai-agents-beginners/collection?WT.mc_id=academic-105485-koreyst) |

## 🎒 Muut kurssit

Tiimimme tuottaa myös muita kursseja! Tutustu:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j aloittelijoille](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js aloittelijoille](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain aloittelijoille](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agentit
[![AZD aloittelijoille](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Edge-tekoäly aloittelijoille](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP aloittelijoille](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoälyagentit aloittelijoille](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Generatiivisen tekoälyn sarja
[![Generatiivinen tekoäly aloittelijoille](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![Generatiivinen tekoäly (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Keskeiset oppimateriaalit
[![Koneoppiminen aloittelijoille](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Datatiede aloittelijoille](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![Tekoäly aloittelijoille](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Kyberturvallisuus aloittelijoille](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Verkkokehitys aloittelijoille](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![Esineiden internet aloittelijoille](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![XR-kehitys aloittelijoille](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot-sarja
[![Copilot tekoälyavusteiseen pariohjelmointiin](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot-seikkailu](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

## 🌟 Kiitokset yhteisölle

Kiitokset [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) merkittävien koodiesimerkkien tarjoamisesta agenttiseen RAG:hen. 

## Osallistuminen

Tämä projekti toivottaa tervetulleiksi osallistumiset ja ehdotukset. Useimmat osallistumiset edellyttävät, että hyväksyt
avustajan lisenssisopimuksen (CLA) ja ilmoitat, että sinulla on oikeus myöntää meille ja todella myönnät meille
oikeuden käyttää tekemääsi kontribuutiota. Lisätietoja on osoitteessa <https://cla.opensource.microsoft.com>.

Kun lähetät pull requestin, CLA-botti selvittää automaattisesti, tarvitseeko sinun toimittaa
CLA ja merkitsee PR:n asianmukaisesti ((esim. tilatarkistuksella tai kommentilla)). Noudata vain
botin antamia ohjeita. Tämä tarvitsee tehdä vain kerran kaikissa CLA:ta käyttävissä repositorioissamme.

Tässä projektissa on otettu käyttöön [Microsoftin avoimen lähdekoodin käytännesäännöt](https://opensource.microsoft.com/codeofconduct/).
Lisätietoja on kohdassa [käytännesääntöjen usein kysytyt kysymykset](https://opensource.microsoft.com/codeofconduct/faq/) tai
ota yhteyttä osoitteeseen [opencode@microsoft.com](mailto:opencode@microsoft.com) jos sinulla on lisäkysymyksiä tai kommentteja.

## Tavaramerkit

Tämä projekti saattaa sisältää projekteihin, tuotteisiin tai palveluihin liittyviä tavaramerkkejä tai logoja. Microsoftin
tavaramerkkien tai logojen valtuutettuun käyttöön sovelletaan
[Microsoftin tavaramerkki- ja brändiohjeita](https://www.microsoft.com/legal/intellectualproperty/trademarks/usage/general).
Microsoftin tavaramerkkien tai logojen käyttö tämän projektin muokatuissa versioissa ei saa aiheuttaa sekaannusta eikä antaa ymmärtää, että Microsoft sponsoroi projektia.
Kolmansien osapuolten tavaramerkkien tai logojen käyttöön sovelletaan kyseisten kolmansien osapuolten käytäntöjä.

## Ohjeita ja apua


Jos jäät jumiin tai sinulla on kysyttävää tekoälysovellusten rakentamisesta, liity mukaan:

[![Microsoft Foundry Discord](https://img.shields.io/badge/Discord-Azure_AI_Foundry_Community_Discord-blue?style=for-the-badge&logo=discord&color=5865f2&logoColor=fff)](https://aka.ms/foundry/discord)

Jos haluat antaa palautetta tuotteesta tai ilmoittaa rakentamisen aikana ilmenneistä virheistä, käy osoitteessa:

[![Microsoft Foundry Developer Forum](https://img.shields.io/badge/GitHub-Azure_AI_Foundry_Developer_Forum-blue?style=for-the-badge&logo=github&color=000000&logoColor=fff)](https://aka.ms/foundry/forum)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->