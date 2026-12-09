# Einen Agent in Microsoft Foundry erstellen

In dieser Übung erstellen Sie einen Prompt-Agent in einem Microsoft Foundry-Projekt und testen ihn mit fiktiven Fluginformationen. Foundry speichert eine Version des Modells, Anweisungen und Tools und führt dann beim Aufrufen den Prompt-Agent-Zyklus aus. Diese Übung stellt keine Verbindung zu einer echten Fluggesellschaft her und bucht keine Flüge.

## Voraussetzungen

- Ein Azure-Abonnement und ein Microsoft Foundry-Projekt mit einem bereitgestellten Chatmodell.
- Die Rolle **Foundry User** im Projekt. Folgen Sie [Kurseinrichtung](../00-course-setup/README.md), um sich anzumelden und den Zugriff zu überprüfen.
- Eine Modellbereitstellung, die in der Region Ihres Projekts verfügbar ist. Modellaufrufe können Kosten verursachen.

## Einen Prompt-Agent erstellen

1. Öffnen Sie [Microsoft Foundry](https://ai.azure.com) und wählen Sie Ihr Projekt aus.
2. Wählen Sie auf der Startseite des Projekts unter **Build an agent** die Option **Create an agent** aus.
3. Geben Sie einen eindeutigen Agentnamen ein, z. B. `flight-assistant-demo`.
4. Wählen Sie ein bereitgestelltes Modell aus.
5. Fügen Sie Anweisungen hinzu, zum Beispiel:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Wählen Sie **Create** aus, um die Agent-Spielwiese zu öffnen. Überprüfen und speichern Sie bei Aufforderung die Agentdefinition.

## Eine Unterhaltung mit mehreren Gesprächsrunden testen

1. Fragen Sie: `What time does Northstar 204 depart?`
2. Stellen Sie eine Anschlussfrage: `Which cities does it connect?`
3. Vergewissern Sie sich, dass der Agent auf Grundlage der fiktiven Anweisungen antwortet und die Anschlussfrage innerhalb derselben Unterhaltung versteht.

Der Agent verfügt über keine Flugdaten in Echtzeit. Seine Antworten veranschaulichen das Verhalten eines Prompt-Agents, der auf Anweisungen basiert; sie sind keine Reiseinformationen.

## Die Vorschau des Microsoft Copilot-Harness ausprobieren

Das Microsoft Copilot-Harness ist eine optionale Laufzeitumgebung für einen **neuen Prompt-Agent**, kein separater Agenttyp. Um es im Portal auszuprobieren, erstellen Sie einen weiteren Prompt-Agent und wählen Sie während der Erstellung **Use the Microsoft Copilot harness** aus. In der aktuellen Vorschau können Sie einen vorhandenen Agent nicht zu dieser Laufzeitumgebung wechseln.

Das Projekt muss sich in einer unterstützten Region befinden und über ein Modell verfügen, das Reasoning und Toolaufrufe unterstützt. In der Vorschau werden standardmäßig isolierte Arbeitsbereichstools aktiviert, vorbehaltlich der Dienst- und Organisationsrichtlinien. Testen Sie mit fiktiven Daten, prüfen Sie die Einschränkungen der Vorschau im [Copilot-Harness-Leitfaden](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) und verwenden Sie diese Vorschau nicht für Produktionsworkloads.

Informationen zum SDK-Pfad finden Sie im ausführbaren [Prompt-Agent-Harness-Beispiel](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Es erstellt einen Agent mit einem eindeutigen Namen, ruft ihn über einen agentbezogenen Responses-Endpunkt auf und entfernt die Unterhaltung und den Agent.

## Einen gehosteten Agent auswählen, wenn Sie eigenen Code benötigen

Ein gehosteter Agent ist ein anderer Bereitstellungspfad: Sie stellen den Anwendungscode und das Framework bereit, und Foundry führt den resultierenden Dienst aus. Für die Bereitstellung sind zusätzliche Projektberechtigungen und eine Diensteinrichtung erforderlich; eine Prompt-Agent-Definition oder ein lokales `ResponsesHostServer` allein stellt keinen Code bereit.

Folgen Sie der aktuellen [Schnellstartanleitung für gehostete Agents](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) und ihrem [Beispiel für Microsoft Agent Framework Responses](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Dort werden Projektberechtigungen, Voraussetzungen für Modelle und Tracing, Bereitstellung, Aufruf und Bereinigung beschrieben. Informationen zum Unterschied zwischen lokalen Framework-Agents und bereitgestellten Agents finden Sie unter [Lektion 16](../16-deploying-scalable-agents/README.md).

## Bereinigen

Löschen Sie nur den Demo-Agent, den Sie erstellt haben, wenn Sie ihn nicht mehr benötigen. Behalten Sie das gemeinsame Projekt und die Modellbereitstellung bei, wenn sie von anderen Lektionen oder Lernenden verwendet werden. Das SDK-Harness-Beispiel entfernt die erstellte Version und Unterhaltung automatisch.

## Weiterführende Informationen

- [Einen Prompt-Agent erstellen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt-Agents in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Das Microsoft Copilot-Harness mit Prompt-Agents verwenden (Vorschau)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Einen gehosteten Agent bereitstellen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollenbasierte Zugriffskontrolle in Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->