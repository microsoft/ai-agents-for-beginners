# Ustvarjanje agenta v okolju Microsoft Foundry

V tej vaji ustvarite pozivnega agenta v projektu Microsoft Foundry in ga preizkusite z izmišljenimi podatki o letih. Foundry shrani različico modela, navodila in orodja, nato pa ob priklicu zažene zanko pozivnega agenta. Ta vaja se ne poveže z resnično letalsko družbo in ne rezervira letov.

## Pogoji

- Naročnina na Azure in projekt Microsoft Foundry z uvedenim klepetalnim modelom.
- Vloga **Uporabnik Foundry** v projektu. Za prijavo in preverjanje dostopa upoštevajte [Nastavitev tečaja](../00-course-setup/README.md).
- Uvedba modela, ki je na voljo v regiji vašega projekta. Klici modela lahko povzročijo stroške.

## Ustvarjanje pozivnega agenta

1. Odprite [Microsoft Foundry](https://ai.azure.com) in izberite svoj projekt.
2. Na domači strani projekta v razdelku **Ustvarjanje agenta** izberite **Ustvari agenta**.
3. Vnesite enolično ime agenta, na primer `flight-assistant-demo`.
4. Izberite uvedeni model.
5. Dodajte navodila, kot so:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Izberite **Ustvari**, da odprete preizkusno okolje agenta. Preglejte in shranite definicijo agenta, če ste k temu pozvani.

## Preizkus večizmeničnega pogovora

1. Vprašajte: `What time does Northstar 204 depart?`
2. Zastavite dodatno vprašanje: `Which cities does it connect?`
3. Preverite, ali agent odgovarja na podlagi izmišljenih navodil in razume dodatno vprašanje v istem pogovoru.

Agent nima podatkov o letih v realnem času. Njegovi odgovori prikazujejo delovanje pozivnega agenta, ki temelji na navodilih; niso informacije o potovanjih.

## Preizkus predogleda izvajalnega okolja Microsoft Copilot

Izvajalno okolje Microsoft Copilot je izbirno okolje za izvajanje **novega pozivnega agenta**, ne pa ločena vrsta agenta. Če ga želite preizkusiti na portalu, ustvarite še en pozivni agent in med ustvarjanjem izberite **Uporabi izvajalno okolje Microsoft Copilot**. Obstoječega agenta v trenutnem predogledu ne morete preklopiti na to izvajalno okolje.

Projekt mora biti v podprti regiji in imeti model, ki podpira sklepanje in klicanje orodij. Predogled privzeto omogoča izolirana orodja delovnega prostora, pri čemer veljajo pravilniki storitve in organizacije. Preizkušajte z izmišljenimi podatki, preverite omejitve predogleda v [vodniku za izvajalno okolje Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) in tega predogleda ne uporabljajte za produkcijske obremenitve.

Za uporabo SDK-ja glejte izvajljivi [primer izvajalnega okolja za pozivne agente](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Ustvari agenta z enoličnim imenom, ga prikliče prek končne točke Responses, vezane na agenta, ter odstrani pogovor in agenta.

## Izberite gostovanega agenta, ko potrebujete lastno kodo

Gostovani agent uporablja drugačno pot uvajanja: vi zagotovite kodo aplikacije in ogrodje, Foundry pa zažene nastalo storitev. Uvajanje zahteva dodatna dovoljenja za projekt in nastavitev storitve; sama definicija pozivnega agenta ali lokalni `ResponsesHostServer` ne uvede kode.

Upoštevajte aktualna [navodila za hiter začetek z gostovanim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) in njihov [primer Responses za Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Vsebujejo informacije o dovoljenjih za projekt, pogojih za model in sledenje, uvajanju, priklicu in čiščenju. Razliko med lokalnimi agenti ogrodja in uvedenimi agenti si oglejte v [lekciji 16](../16-deploying-scalable-agents/README.md).

## Čiščenje

Če predstavitvenega agenta ne potrebujete več, izbrišite samo tega, ki ste ga ustvarili. Skupni projekt in uvedbo modela ohranite, če ju uporabljajo druge lekcije ali udeleženci. Primer SDK-ja za izvajalno okolje samodejno odstrani ustvarjeno različico in pogovor.

## Dodatno branje

- [Ustvarjanje pozivnega agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Pozivni agenti v okolju Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Uporaba izvajalnega okolja Microsoft Copilot s pozivnimi agenti (predogled)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Uvedba gostovanega agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Nadzor dostopa na podlagi vlog v okolju Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->