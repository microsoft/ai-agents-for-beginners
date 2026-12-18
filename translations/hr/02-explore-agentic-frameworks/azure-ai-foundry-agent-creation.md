# Stvorite agenta u okruženju Microsoft Foundry

U ovoj ćete vježbi stvoriti prompt-agenta u projektu okruženja Microsoft Foundry i testirati ga pomoću izmišljenih informacija o letovima. Foundry pohranjuje verziju modela, upute i alate, a zatim pokreće petlju prompt-agenta kada ga pozovete. Ova vježba ne povezuje se sa stvarnim zračnim prijevoznikom niti rezervira letove.

## Preduvjeti

- Pretplata na Azure i projekt okruženja Microsoft Foundry s implementiranim chat-modelom.
- Uloga **Foundry User** u projektu. Slijedite [Postavljanje tečaja](../00-course-setup/README.md) kako biste se prijavili i provjerili pristup.
- Implementirani model dostupan u regiji vašeg projekta. Pozivi modela mogu se naplaćivati.

## Stvorite prompt-agenta

1. Otvorite [Microsoft Foundry](https://ai.azure.com) i odaberite svoj projekt.
2. Na početnoj stranici projekta, u odjeljku **Izrada agenta**, odaberite **Stvori agenta**.
3. Unesite jedinstveni naziv agenta, primjerice `flight-assistant-demo`.
4. Odaberite implementirani model.
5. Dodajte upute kao što su:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Odaberite **Stvori** da biste otvorili testno okruženje agenta. Pregledajte i spremite definiciju agenta ako se to zatraži.

## Testirajte razgovor s više izmjena

1. Pitajte: `What time does Northstar 204 depart?`
2. Postavite dodatno pitanje: `Which cities does it connect?`
3. Potvrdite da agent odgovara na temelju izmišljenih uputa i razumije dodatno pitanje u istom razgovoru.

Agent nema podatke o letovima u stvarnom vremenu. Njegovi odgovori pokazuju kako se ponaša prompt-agent koji se oslanja na upute; oni nisu informacije o putovanjima.

## Isprobajte pretpregled okruženja Microsoft Copilot harness

Microsoft Copilot harness neobavezno je okruženje za izvođenje za **novi prompt-agent**, a ne zasebna vrsta agenta. Da biste ga isprobali na portalu, stvorite još jedan prompt-agent i tijekom stvaranja odaberite **Koristi Microsoft Copilot harness** . U trenutačnom pretpregledu ne možete postojeći agent prebaciti na ovo okruženje za izvođenje.

Projekt mora biti u podržanoj regiji i imati model koji podržava zaključivanje i pozivanje alata. Pretpregled prema zadanim postavkama omogućuje alate izoliranog radnog prostora, ovisno o pravilima servisa i organizacije. Testirajte s izmišljenim podacima, provjerite ograničenja pretpregleda u [vodiču za Copilot harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)i nemojte koristiti ovaj pretpregled za produkcijska radna opterećenja.

Za pristup putem SDK-a pogledajte primjer koji se može pokrenuti: [primjer harness-a za prompt-agente](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Stvara agenta s jedinstvenim nazivom, poziva ga putem krajnje točke Responses ograničene na agenta te uklanja razgovor i agenta.

## Odaberite hostiranog agenta kada vam je potreban vlastiti kod

Hostirani agent predstavlja drukčiji način implementacije: vi isporučujete kod aplikacije i okvir, a Foundry pokreće dobivenu uslugu. Implementacija zahtijeva dodatne dozvole za projekt i postavljanje usluge; definicija prompt-agenta ili lokalni `ResponsesHostServer` sam po sebi ne implementira kod.

Slijedite aktualni [kratki vodič za hostiranog agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) i njegov [primjer Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). U njemu su opisani dozvole za projekt, preduvjeti za model i praćenje, implementacija, pozivanje i čišćenje. Razliku između lokalnih agenata okvira i implementiranih agenata potražite u [lekciji 16](../16-deploying-scalable-agents/README.md).

## Čišćenje

Izbrišite samo demo-agenta koji ste stvorili ako vam više nije potreban. Zajednički projekt i implementirani model zadržite ako ih koriste druge lekcije ili polaznici. Primjer SDK harness-a automatski uklanja verziju i razgovor koje je stvorio.

## Dodatna literatura

- [Stvaranje prompt-agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt-agenti u okruženju Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Korištenje okruženja Microsoft Copilot harness s prompt-agentima (pretpregled)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Implementacija hostiranog agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Kontrola pristupa na temelju uloga u okruženju Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->