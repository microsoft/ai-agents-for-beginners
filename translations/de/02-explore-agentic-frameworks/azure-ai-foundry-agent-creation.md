# Einen Agent in Microsoft Foundry erstellen

In dieser Übung erstellen Sie einen Prompt-Agenten in einem Microsoft Foundry-Projekt und testen ihn mit fiktiven Fluginformationen. Foundry speichert eine Version des Modells, der Anweisungen und der Tools und führt dann bei Ihrem Aufruf den Prompt-Agenten-Ablauf aus. Diese Übung stellt keine Verbindung zu einer echten Fluggesellschaft her und bucht keine Flüge.

## Voraussetzungen

- Ein Azure-Abonnement und ein Microsoft Foundry-Projekt mit einem bereitgestellten Chatmodell.
- Die Rolle **Foundry User** für das Projekt. Folgen Sie [Course Setup](../00-course-setup/README.md) , um sich anzumelden und den Zugriff zu überprüfen.
- Eine Modellbereitstellung, die in der Region Ihres Projekts verfügbar ist. Modellaufrufe können Kosten verursachen.

## Einen Prompt-Agenten erstellen

1. Öffnen Sie [Microsoft Foundry](https://ai.azure.com) und wählen Sie Ihr Projekt aus.
2. Wählen Sie auf der Projektstartseite unter **Einen Agent erstellen**, die Option **Agent erstellen**.
3. Geben Sie einen eindeutigen Agentennamen ein, zum Beispiel `flight-assistant-demo`.
4. Wählen Sie ein bereitgestelltes Modell aus.
5. Fügen Sie beispielsweise folgende Anweisungen hinzu:

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Wählen Sie **Erstellen** aus, um die Agent-Spielwiese zu öffnen. Überprüfen und speichern Sie die Agentendefinition, falls Sie dazu aufgefordert werden.

## Ein mehrstufiges Gespräch testen

1. Fragen Sie: `What time does Northstar 204 depart?`
2. Stellen Sie eine Rückfrage: `Which cities does it connect?`
3. Vergewissern Sie sich, dass der Agent anhand der fiktiven Anweisungen antwortet und die Rückfrage im selben Gespräch versteht.

Der Agent verfügt über keine Echtzeit-Flugdaten. Seine Antworten veranschaulichen, wie sich ein Prompt-Agent mit Anweisungen verhält; sie sind keine Reiseinformationen.

## Die Vorschau des Microsoft-Copilot-Harness ausprobieren

Das Microsoft-Copilot-Harness ist eine optionale Laufzeitumgebung für einen **neuen Prompt-Agenten**, und kein separater Agententyp. Um es im Portal auszuprobieren, erstellen Sie einen weiteren Prompt-Agenten und wählen Sie beim Erstellen **Microsoft-Copilot-Harness verwenden** aus. In der aktuellen Vorschau können Sie einen vorhandenen Agenten nicht zu dieser Laufzeitumgebung wechseln.

Das Projekt muss sich in einer unterstützten Region befinden und über ein Modell verfügen, das Reasoning und Tool-Aufrufe unterstützt. In der Vorschau sind isolierte Workspace-Tools standardmäßig aktiviert, vorbehaltlich der Dienst- und Organisationsrichtlinien. Testen Sie mit fiktiven Daten, lesen Sie die Einschränkungen der Vorschau im [Leitfaden zum Copilot-Harness](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)nach und verwenden Sie diese Vorschau nicht für Produktionsworkloads.

Den ausführbaren [Beispielcode für ein Prompt-Agent-Harness](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py)finden Sie im SDK-Ansatz. Er erstellt einen Agenten mit eindeutigem Namen, ruft ihn über einen agentenbezogenen Responses-Endpunkt auf und entfernt das Gespräch und den Agenten.

## Einen gehosteten Agenten wählen, wenn Sie eigenen Code benötigen

Ein gehosteter Agent ist ein anderer Bereitstellungspfad: Sie stellen den Anwendungscode und das Framework bereit, und Foundry führt den daraus erstellten Dienst aus. Für die Bereitstellung sind zusätzliche Projektberechtigungen und eine Dienstkonfiguration erforderlich; eine Prompt-Agent-Definition oder ein lokales `ResponsesHostServer` allein stellt keinen Code bereit.

Folgen Sie der aktuellen [Schnellstartanleitung für gehostete Agenten](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) und dem [Responses-Beispiel für das Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Darin werden Projektberechtigungen, Voraussetzungen für Modell und Tracing, Bereitstellung, Aufruf und Bereinigung beschrieben. Informationen zum Unterschied zwischen lokalen Framework-Agenten und bereitgestellten Agenten finden Sie unter [Lektion 16](../16-deploying-scalable-agents/README.md).

## Bereinigen

Löschen Sie nur den Demo-Agenten, den Sie erstellt haben, wenn Sie ihn nicht mehr benötigen. Behalten Sie das gemeinsam genutzte Projekt und die Modellbereitstellung bei, falls sie von anderen Lektionen oder Lernenden verwendet werden. Das SDK-Harness-Beispiel entfernt die von ihm erstellte Version und das Gespräch automatisch.

## Weiterführende Informationen

- [Einen Prompt-Agenten erstellen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Prompt-Agenten in Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Das Microsoft-Copilot-Harness mit Prompt-Agenten verwenden (Vorschau)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Einen gehosteten Agenten bereitstellen](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Rollenbasierte Zugriffssteuerung in Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->