# Ustvarite agenta v Microsoft Foundry

V tej vaji boste v projektu Microsoft Foundry ustvarili agenta s pozivom in ga preizkusili z izmišljenimi podatki o letih. Foundry shrani različico modela, navodila in orodja, nato pa ob vašem klicu izvede zanko agenta s pozivom. Ta vaja ni povezana z resnično letalsko družbo in ne omogoča rezervacije letov.

## Predpogoji

- Naročnina Azure in projekt Microsoft Foundry z uvedenim modelom za klepet.
- Vloga **Foundry User** v projektu. Upoštevajte [navodila za nastavitev tečaja](../00-course-setup/README.md) za prijavo in preverjanje dostopa.
- Uvedeni model, ki je na voljo v regiji vašega projekta. Klici modela lahko povzročijo stroške.

## Ustvarite agenta s pozivom

1. Odprite [Microsoft Foundry](https://ai.azure.com) in izberite svoj projekt.
2. Na domači strani projekta v razdelku **Ustvarjanje agenta**, izberite **Ustvari agenta**.
3. Vnesite enolično ime agenta, na primer `flight-assistant-demo`.
4. Izberite uvedeni model.
5. Dodajte na primer navodila:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Izberite **Ustvari** za odpiranje igrišča za agente. Po potrebi preglejte in shranite definicijo agenta.

## Preizkusite večdelni pogovor

1. Vprašajte: `What time does Northstar 204 depart?`
2. Postavite dodatno vprašanje: `Which cities does it connect?`
3. Potrdite, da agent odgovarja na podlagi izmišljenih navodil in razume dodatno vprašanje v istem pogovoru.

Agent nima podatkov o letih v realnem času. Njegovi odgovori prikazujejo delovanje agenta s pozivom, podprtega z navodili; niso informacije o potovanjih.

## Preizkusite predogled ogrodja Microsoft Copilot

Ogrodje Microsoft Copilot je izbirno izvajalno okolje za **novega agenta s pozivom**, in ne ločena vrsta agenta. Če ga želite preizkusiti na portalu, ustvarite drugega agenta s pozivom in med ustvarjanjem izberite **Uporabi ogrodje Microsoft Copilot** . Obstoječega agenta v trenutnem predogledu ne morete preklopiti v to izvajalno okolje.

Projekt mora biti v podprti regiji, imeti pa mora tudi model, ki podpira sklepanje in klice orodij. Predogled privzeto omogoča orodja za izoliran delovni prostor, ob upoštevanju pravilnikov storitve in organizacije. Preizkušajte z izmišljenimi podatki, preverite omejitve predogleda v [vodniku za ogrodje Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)in tega predogleda ne uporabljajte za produkcijske delovne obremenitve.

Za uporabo SDK si oglejte delujoči vzorec [ogrodja za agente s pozivi](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Ustvari agenta z enoličnim imenom, ga pokliče prek končne točke Responses, omejene na agenta, ter odstrani pogovor in agenta.

## Izberite gostujočega agenta, kadar potrebujete lastno kodo

Gostujoči agent uporablja drugačno pot uvedbe: zagotovite kodo aplikacije in ogrodje, Foundry pa zažene nastalo storitev. Uvedba zahteva dodatna dovoljenja za projekt in nastavitev storitve; definicija agenta s pozivom ali lokalni `ResponsesHostServer` sama po sebi ne uvede kode.

Upoštevajte aktualni [hitri začetek za gostujoče agente](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) in njegov vzorec [Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). V njem so dokumentirana dovoljenja za projekt, predpogoji za model in sledenje, uvedba, priklic in čiščenje. Za razliko med lokalnimi agenti ogrodja in uvedenimi agenti glejte [lekcijo 16](../16-deploying-scalable-agents/README.md).

## Čiščenje

Če predstavitvenega agenta ne potrebujete več, izbrišite samo njega. Skupni projekt in uvedeni model obdržite, če ju uporabljajo druge lekcije ali udeleženci. Vzorec ogrodja SDK samodejno odstrani ustvarjeno različico in pogovor.

## Dodatno branje

- [Ustvarite agenta s pozivom](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agenti s pozivi v Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Uporaba ogrodja Microsoft Copilot z agenti s pozivi (predogled)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Uvedite gostujočega agenta](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Nadzor dostopa na podlagi vlog v Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->