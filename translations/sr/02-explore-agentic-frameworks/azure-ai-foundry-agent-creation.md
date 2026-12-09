# Креирајте агента у услузи Microsoft Foundry

У овој вежби креирате агента за упите у пројекту Microsoft Foundry и тестирате га помоћу измишљених информација о летовима. Foundry чува верзију модела, упутства и алатке, а затим покреће циклус агента за упите када га позовете. Ова вежба се не повезује са стварном авио-компанијом нити резервише летове.

## Предуслови

- Azure претплата и пројекат Microsoft Foundry са примењеним моделом за ћаскање.
- Улога **Foundry User** у пројекту. Пратите [Подешавање курса](../00-course-setup/README.md) да бисте се пријавили и проверили приступ.
- Примена модела доступна у региону вашег пројекта. Позиви модела могу да се наплаћују.

## Креирање агента за упите

1. Отворите [Microsoft Foundry](https://ai.azure.com) и изаберите пројекат.
2. На почетној страници пројекта, у одељку **Build an agent**, изаберите **Create an agent**.
3. Унесите јединствено име агента, на пример `flight-assistant-demo`.
4. Изаберите примењени модел.
5. Додајте упутства, као што су:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Изаберите **Create** да бисте отворили игралиште агента. Прегледајте и сачувајте дефиницију агента ако се то затражи.

## Тестирање разговора са више порука

1. Питајте: `What time does Northstar 204 depart?`
2. Поставите додатно питање: `Which cities does it connect?`
3. Потврдите да агент одговара на основу измишљених упутстава и разуме додатно питање у истом разговору.

Агент нема податке о летовима у реалном времену. Његови одговори показују како се понаша агент за упите заснован на упутствима; они нису информације о путовању.

## Испробавање прегледне верзије Microsoft Copilot harness

Microsoft Copilot harness је опционално окружење за извршавање **новог агента за упите**, а не засебан тип агента. Да бисте га испробали на порталу, креирајте још једног агента за упите и током креирања изаберите **Use the Microsoft Copilot harness**. У тренутној прегледној верзији не можете да пребаците постојећег агента у ово окружење за извршавање.

Пројекат мора да буде у подржаном региону и да има модел који подржава расуђивање и позивање алатки. Прегледна верзија подразумевано омогућава алатке изолованог радног простора, у складу са смерницама услуге и организације. Тестирајте са измишљеним подацима, проверите ограничења прегледне верзије у [водичу за Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) и немојте да користите ову прегледну верзију за производна оптерећења.

За путању SDK-а погледајте извршиви [пример за prompt-agent harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Он креира агента са јединственим именом, позива га преко крајње тачке Responses специфичне за агента и уклања разговор и агента.

## Избор хостованог агента када вам је потребан сопствени код

Хостовани агент је другачији пут примене: ви обезбеђујете код апликације и оквир, а Foundry покреће насталу услугу. За примену су потребне додатне дозволе за пројекат и подешавање услуге; дефиниција агента за упите или само локални `ResponsesHostServer` не примењују код.

Пратите актуелни [брзи почетак за хостованог агента](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) и његов [пример Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). У њему су описане дозволе за пројекат, предуслови за модел и праћење, примена, позивање и чишћење. Разлику између локалних агената оквира и примењених агената потражите у [лекцији 16](../16-deploying-scalable-agents/README.md).

## Чишћење

Избришите само демо агента који сте креирали ако вам више није потребан. Задржите дељени пројекат и примену модела ако их користе друге лекције или полазници. Пример SDK harness аутоматски уклања верзију и разговор које је креирао.

## Додатна литература

- [Креирање агента за упите](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Агенти за упите у услузи Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Коришћење Microsoft Copilot harness-а са агентима за упите (прегледна верзија)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Примена хостованог агента](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Контрола приступа заснована на улогама у услузи Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->