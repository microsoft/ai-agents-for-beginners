# Gumawa ng agent sa Microsoft Foundry

Sa pagsasanay na ito, gagawa ka ng prompt agent sa isang Microsoft Foundry project at susubukan ito gamit ang kathang-isip na impormasyon tungkol sa mga flight. Nag-iimbak ang Foundry ng bersyon ng modelo, mga tagubilin at tool, at pagkatapos ay pinapatakbo ang prompt-agent loop kapag tinawag mo ito. Hindi kumokonekta ang pagsasanay na ito sa isang totoong airline o nagbu-book ng mga flight.

## Mga kinakailangan

- Isang Azure subscription at isang Microsoft Foundry project na may naka-deploy na chat model.
- Ang papel na **Foundry User** sa project. Sundin ang [Pag-setup ng kurso](../00-course-setup/README.md) para mag-sign in at tiyakin ang access.
- Isang model deployment na available sa rehiyon ng iyong project. Maaaring magkaroon ng singil ang mga pagtawag sa modelo.

## Gumawa ng prompt agent

1. Buksan ang [Microsoft Foundry](https://ai.azure.com) at piliin ang iyong project.
2. Sa home page ng project, sa ilalim ng **Bumuo ng agent**, piliin ang **Gumawa ng agent**.
3. Maglagay ng natatanging pangalan ng agent, gaya ng `flight-assistant-demo`.
4. Pumili ng naka-deploy na modelo.
5. Magdagdag ng mga tagubilin gaya ng:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Piliin ang **Gumawa** para buksan ang agent playground. Suriin at i-save ang depinisyon ng agent kung hihilingin.

## Subukan ang isang pag-uusap na may maraming palitan

1. Itanong: `What time does Northstar 204 depart?`
2. Magtanong ng follow-up: `Which cities does it connect?`
3. Tiyaking sumasagot ang agent batay sa mga kathang-isip na tagubilin at nauunawaan nito ang follow-up sa loob ng parehong pag-uusap.

Walang real-time na datos ng flight ang agent. Ipinapakita ng mga sagot nito kung paano kumikilos ang isang prompt agent na ginagabayan ng mga tagubilin; hindi impormasyon ito tungkol sa paglalakbay.

## Subukan ang preview ng Microsoft Copilot harness

Opsyonal na runtime ang Microsoft Copilot harness para sa isang **bagong prompt agent**, hindi ito hiwalay na uri ng agent. Para subukan ito sa portal, gumawa ng isa pang prompt agent at piliin ang **Gamitin ang Microsoft Copilot harness** habang ginagawa ito. Hindi mo maililipat sa runtime na ito ang isang kasalukuyang agent sa kasalukuyang preview.

Dapat nasa isang sinusuportahang rehiyon ang project at may model itong sumusuporta sa reasoning at pagtawag sa tool. Bilang default, pinapagana ng preview ang mga tool para sa nakahiwalay na workspace, alinsunod sa mga patakaran ng serbisyo at organisasyon. Subukan ito gamit ang kathang-isip na datos, tingnan ang mga limitasyon ng preview sa [gabay sa Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), at huwag gamitin ang preview na ito para sa mga production workload.

Para sa landas ng SDK, tingnan ang maaaring patakbuhing [halimbawa ng prompt-agent harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Gumagawa ito ng agent na may natatanging pangalan, tinatawag ito sa pamamagitan ng Responses endpoint na saklaw sa agent, at inaalis ang pag-uusap at agent.

## Pumili ng hosted agent kapag kailangan mo ang sarili mong code

Iba ang deployment path ng hosted agent: ikaw ang nagbibigay ng application code at framework, at pinapatakbo ng Foundry ang resultang serbisyo. Nangangailangan ang deployment ng mga karagdagang pahintulot sa project at pag-setup ng serbisyo; hindi nagde-deploy ng code ang depinisyon ng prompt agent o ang lokal na `ResponsesHostServer` lamang.

Sundin ang kasalukuyang [gabay sa mabilis na pagsisimula ng hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) at ang [halimbawa ng Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic) nito. Inilalarawan nito ang mga pahintulot sa project, mga kinakailangan para sa modelo at tracing, deployment, pagtawag at paglilinis. Para sa pagkakaiba ng mga lokal na agent ng framework at mga naka-deploy na agent, tingnan ang [Aralin 16](../16-deploying-scalable-agents/README.md).

## Maglinis

Tanggalin lamang ang demo agent na ginawa mo kung hindi mo na ito kailangan. Panatilihin ang pinagsasaluhang project at model deployment kung ginagamit ang mga ito ng ibang aralin o mag-aaral. Awtomatikong inaalis ng SDK harness sample ang bersyon at pag-uusap na ginawa nito.

## Karagdagang babasahin

- [Gumawa ng prompt agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Mga prompt agent sa Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Gamitin ang Microsoft Copilot harness kasama ng mga prompt agent (preview)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Mag-deploy ng hosted agent](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kontrol sa pag-access batay sa papel sa Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->