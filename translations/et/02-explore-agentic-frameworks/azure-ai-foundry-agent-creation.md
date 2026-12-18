# Loo agent Microsoft Foundrys

Selles harjutuses loote Microsoft Foundry projektis viibaagendi ja katsetate seda väljamõeldud lennuinfoga. Foundry salvestab mudeli versiooni, juhised ja tööriistad ning käivitab viibaagendi tsükli, kui selle välja kutsute. See harjutus ei ühendu päris lennufirmaga ega broneeri lende.

## Eeltingimused

- Azure'i tellimus ja Microsoft Foundry projekt, kus on juurutatud vestlusmudel.
- Projekti roll **Foundry User** projektis. Järgige juhendit [Kursuse seadistamine](../00-course-setup/README.md) sisselogimiseks ja juurdepääsu kontrollimiseks.
- Teie projekti piirkonnas saadaolev mudelijuurutus. Mudelikutsed võivad olla tasulised.

## Viibaagendi loomine

1. Avage [Microsoft Foundry](https://ai.azure.com) ja valige oma projekt.
2. Projekti avalehel jaotises **Agendi loomine**, valige **Loo agent**.
3. Sisestage kordumatu agendi nimi, näiteks `flight-assistant-demo`.
4. Valige juurutatud mudel.
5. Lisage näiteks järgmised juhised:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Valige **Loo** viibaagendi mänguväljaku avamiseks. Vaadake agendi määratlus üle ja salvestage see, kui seda küsitakse.

## Mitmevoorulise vestluse katsetamine

1. Küsige: `What time does Northstar 204 depart?`
2. Esitage jätkuküsimus: `Which cities does it connect?`
3. Veenduge, et agent vastab väljamõeldud juhiste põhjal ja mõistab jätkuküsimust samas vestluses.

Agendil puuduvad reaalajas lennuandmed. Selle vastused näitavad, kuidas juhistega viibaagent käitub; need ei ole reisiteave.

## Microsoft Copilot harnessi eelversiooni proovimine

Microsoft Copilot harness on valikuline käituskeskkond **uue viibaagendi jaoks**, mitte eraldi agenditüüp. Selle proovimiseks portaalis looge veel üks viibaagent ja valige **Kasuta Microsoft Copilot harnessit** loomise ajal. Olemasolevat agenti ei saa praeguses eelversioonis sellele käituskeskkonnale ümber lülitada.

Projekt peab asuma toetatud piirkonnas ja kasutama mudelit, mis toetab arutlemist ja tööriistakutseid. Eelversioon lubab vaikimisi kasutada eraldatud tööruumi tööriistu, arvestades teenuse ja organisatsiooni eeskirju. Katsetage väljamõeldud andmetega, vaadake eelversiooni piiranguid juhendist [Copilot harnessi juhend](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)ning ärge kasutage seda eelversiooni tootmiskoormuste jaoks.

SDK-lahenduse kohta vaadake käivitatavat näidet [viibaagendi harnessi näide](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). See loob kordumatu nimega agendi, kutsub selle välja agendipõhise Responsesi lõpp-punkti kaudu ning kustutab vestluse ja agendi.

## Valige majutatud agent, kui vajate oma koodi

Majutatud agent on teistsugune juurutusviis: teie annate rakenduse koodi ja raamistiku ning Foundry käitab nende põhjal loodud teenust. Juurutamiseks on vaja projekti lisaõigusi ja teenuse täiendavat seadistamist; viibaagendi määratlus ega kohalik `ResponsesHostServer` üksi ei juuruta koodi.

Järgige kehtivat juhendit [majutatud agendi kiirstart](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja selle [Microsoft Agent Frameworki Responsesi näide](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Selles kirjeldatakse projekti õigusi, mudeli ja jälgimise eeltingimusi, juurutamist, väljakutsumist ja puhastamist. Kohalike raamistikuagentide ja juurutatud agentide erinevuse kohta vaadake [õppetundi 16](../16-deploying-scalable-agents/README.md).

## Puhastamine

Kui te demoagenti enam ei vaja, kustutage ainult enda loodud agent. Jätke jagatud projekt ja mudelijuurutus alles, kui neid kasutavad teised õppetunnid või õppijad. SDK harnessi näidis eemaldab loodud versiooni ja vestluse automaatselt.

## Lisalugemist

- [Viibaagendi loomine](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Viibaagendid Microsoft Foundrys](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Microsoft Copilot harnessi kasutamine viibaagentidega (eelversioon)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Majutatud agendi juurutamine](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry rollipõhine juurdepääsu reguleerimine](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->