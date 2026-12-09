# Stvaranje agenta u okruženju Microsoft Foundry

U ovoj ćete vježbi stvoriti agenta s promptom u projektu Microsoft Foundry i testirati ga pomoću izmišljenih informacija o letovima. Foundry pohranjuje verziju modela, upute i alate, a zatim pokreće ciklus agenta s promptom kada ga pozovete. Ova vježba ne povezuje se sa stvarnim zrakoplovnim prijevoznikom niti rezervira letove.

## Preduvjeti

- Pretplata na Azure i projekt Microsoft Foundry s implementiranim modelom za čavrljanje.
- Uloga **Foundry User** u projektu. Slijedite [Postavljanje tečaja](../00-course-setup/README.md) da biste se prijavili i provjerili pristup.
- Implementacija modela dostupna u regiji vašeg projekta. Pozivi modela mogu uzrokovati troškove.

## Stvaranje agenta s promptom

1. Otvorite [Microsoft Foundry](https://ai.azure.com) i odaberite svoj projekt.
2. Na početnoj stranici projekta, u odjeljku **Build an agent**, odaberite **Create an agent**.
3. Unesite jedinstveni naziv agenta, na primjer `flight-assistant-demo`.
4. Odaberite implementirani model.
5. Dodajte upute, kao što su:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Odaberite **Create** da biste otvorili okruženje za testiranje agenta. Pregledajte i spremite definiciju agenta ako se to zatraži.

## Testiranje razgovora s više poruka

1. Pitajte: `What time does Northstar 204 depart?`
2. Postavite dodatno pitanje: `Which cities does it connect?`
3. Potvrdite da agent odgovara na temelju izmišljenih uputa i razumije dodatno pitanje u istom razgovoru.

Agent nema podatke o letovima u stvarnom vremenu. Njegovi odgovori pokazuju kako se ponaša agent s promptom utemeljen na uputama; oni nisu informacije o putovanjima.

## Isprobavanje pretpregleda Microsoft Copilot harness

Microsoft Copilot harness neobavezno je okruženje za izvođenje **novog agenta s promptom**, a ne zasebna vrsta agenta. Da biste ga isprobali na portalu, stvorite drugog agenta s promptom i tijekom stvaranja odaberite **Use the Microsoft Copilot harness**. U trenutačnom pretpregledu postojeći agent ne možete prebaciti na to okruženje za izvođenje.

Projekt mora biti u podržanoj regiji i imati model koji podržava zaključivanje i pozivanje alata. Pretpregled prema zadanim postavkama omogućuje alate za izolirani radni prostor, u skladu s pravilima servisa i organizacije. Testirajte s izmišljenim podacima, provjerite ograničenja pretpregleda u [vodiču za Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) i nemojte koristiti ovaj pretpregled za produkcijska radna opterećenja.

Za upotrebu SDK-a pogledajte izvršivi [primjer prompt-agent harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). On stvara agenta s jedinstvenim nazivom, poziva ga putem krajnje točke Responses za određenog agenta te uklanja razgovor i agenta.

## Odabir hostanog agenta kada vam je potreban vlastiti kod

Hostani agent koristi drukčiji put implementacije: vi isporučujete kod aplikacije i okvir, a Foundry pokreće dobivenu uslugu. Za implementaciju su potrebne dodatne dozvole za projekt i postavljanje usluge; definicija agenta s promptom ili samo lokalni `ResponsesHostServer` ne implementiraju kod.

Slijedite aktualni [vodič za brzi početak rada s hostanim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i njegov [primjer Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). U njemu su opisane dozvole za projekt, preduvjeti za model i praćenje, implementacija, pozivanje i čišćenje. Razliku između lokalnih agenata okvira i implementiranih agenata potražite u [lekciji 16](../16-deploying-scalable-agents/README.md).

## Čišćenje

Izbrišite samo oglednog agenta kojeg ste stvorili ako vam više nije potreban. Zajednički projekt i implementaciju modela ostavite ako ih koriste druge lekcije ili polaznici. Primjer SDK harness automatski uklanja verziju i razgovor koje je stvorio.

## Dodatna literatura

- [Stvaranje agenta s promptom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenti s promptom u okruženju Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Upotreba Microsoft Copilot harness s agentima s promptom (pretpregled)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Implementacija hostanog agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kontrola pristupa utemeljena na ulogama u okruženju Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->