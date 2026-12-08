# Agendi loomine Microsoft Foundrys

Selles harjutuses lood Microsoft Foundry projektis viibaagendi ja katsetad seda fiktiivse lennuinfoga. Foundry salvestab mudeli versiooni, juhised ja tööriistad ning käivitab viibaagendi tsükli, kui selle välja kutsud. See harjutus ei loo ühendust päris lennufirmaga ega broneeri lende.

## Eeltingimused

- Azure'i tellimus ja Microsoft Foundry projekt, milles on juurutatud vestlusmudel.
- Projekti roll **Foundry User**. Järgi sisselogimiseks ja juurdepääsu kontrollimiseks juhiseid lehel [Kursuse seadistamine](../00-course-setup/README.md).
- Sinu projekti regioonis saadaval mudelijuurutus. Mudeli kasutamine võib olla tasuline.

## Viibaagendi loomine

1. Ava [Microsoft Foundry](https://ai.azure.com) ja vali oma projekt.
2. Vali projekti avalehel jaotises **Agendi loomine** käsk **Loo agent**.
3. Sisesta kordumatu agendi nimi, näiteks `flight-assistant-demo`.
4. Vali juurutatud mudel.
5. Lisa näiteks järgmised juhised:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Vali **Loo**, et avada agendi mänguväljak. Vaata agendi määratlus üle ja salvesta see, kui seda küsitakse.

## Mitme vooruga vestluse katsetamine

1. Küsi: `What time does Northstar 204 depart?`
2. Esita jätkuküsimus: `Which cities does it connect?`
3. Veendu, et agent vastab fiktiivsete juhiste põhjal ja mõistab samas vestluses esitatud jätkuküsimust.

Agendil puuduvad lennuandmed reaalajas. Selle vastused näitavad, kuidas juhistel põhinev viibaagent käitub; need ei ole reisiinfo.

## Microsoft Copiloti käituskeskkonna eelvaate proovimine

Microsoft Copiloti käituskeskkond on valikuline käituskeskkond **uue viibaagendi** jaoks, mitte eraldi agenditüüp. Selle proovimiseks portaalis loo teine viibaagent ja vali loomise ajal **Kasuta Microsoft Copiloti käituskeskkonda**. Praeguses eelvaates ei saa olemasolevat agenti sellele käituskeskkonnale üle viia.

Projekt peab asuma toetatud regioonis ja kasutama mudelit, mis toetab arutlemist ning tööriistade kasutamist. Eelvaade lubab vaikimisi kasutada eraldatud tööruumi tööriistu, järgides teenuse- ja organisatsioonipoliitikaid. Katseta fiktiivsete andmetega, tutvu eelvaate piirangutega [Copiloti käituskeskkonna juhendis](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) ning ära kasuta seda eelvaadet tootmistöökoormuste jaoks.

SDK kasutamiseks vaata käivitatavat [viibaagendi käituskeskkonna näidet](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). See loob kordumatu nimega agendi, kutsub selle välja agendipõhise Responses-lõpp-punkti kaudu ning eemaldab vestluse ja agendi.

## Oma koodi vajamisel vali majutatud agent

Majutatud agent kasutab teistsugust juurutusviisi: sina annad rakenduse koodi ja raamistiku ning Foundry käitab tulemuseks olevat teenust. Juurutamiseks on vaja projekti täiendavaid õigusi ja teenuse seadistamist; viibaagendi määratlus ega ainult kohalik `ResponsesHostServer` ei juuruta koodi.

Järgi ajakohast [majutatud agendi kiirjuhendit](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) ja selle [Microsoft Agent Frameworki Responses-näidet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Selles kirjeldatakse projektiõigusi, mudeli ja jälituse eeltingimusi, juurutamist, väljakutsumist ning koristamist. Kohalike raamistikupõhiste agentide ja juurutatud agentide erinevuse kohta vaata [16. õppetundi](../16-deploying-scalable-agents/README.md).

## Koristamine

Kui sa demoteenust enam ei vaja, kustuta ainult enda loodud demoagent. Jäta jagatud projekt ja mudelijuurutus alles, kui teised õppetunnid või õppijad neid kasutavad. SDK käituskeskkonna näidis eemaldab loodud versiooni ja vestluse automaatselt.

## Lisateave

- [Viibaagendi loomine](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Viibaagendid Microsoft Foundrys](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Microsoft Copiloti käituskeskkonna kasutamine viibaagentidega (eelvaade)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Majutatud agendi juurutamine](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Foundry rollipõhine juurdepääsu reguleerimine](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->