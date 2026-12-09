[![Vertrauenswürdige KI-Agenten](../../../translated_images/de/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klicken Sie auf das obige Bild, um das Video zu dieser Lektion anzusehen)_

# Vertrauenswürdige KI-Agenten entwickeln

## Einführung

In dieser Lektion geht es um:

- So entwickeln und implementieren Sie sichere und effektive KI-Agenten
- Wichtige Sicherheitsaspekte bei der Entwicklung von KI-Agenten.
- So schützen Sie Daten und die Privatsphäre der Nutzer bei der Entwicklung von KI-Agenten.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Risiken bei der Erstellung von KI-Agenten erkennen und mindern.
- Sicherheitsmaßnahmen implementieren, um eine ordnungsgemäße Verwaltung von Daten und Zugriffsrechten sicherzustellen.
- KI-Agenten erstellen, die den Datenschutz wahren und ein hochwertiges Nutzererlebnis bieten.

## Sicherheit

Sehen wir uns zunächst an, wie man sichere agentische Anwendungen entwickelt. Sicherheit bedeutet, dass der KI-Agent wie vorgesehen funktioniert. Als Entwickler agentischer Anwendungen stehen uns Methoden und Tools zur Verfügung, um die Sicherheit zu maximieren:

### Ein Framework für Systemnachrichten erstellen

Wenn Sie schon einmal eine KI-Anwendung mit Large Language Models (LLMs) entwickelt haben, wissen Sie, wie wichtig es ist, einen robusten System-Prompt oder eine robuste Systemnachricht zu entwerfen. Diese Prompts legen die übergeordneten Regeln, Anweisungen und Richtlinien dafür fest, wie das LLM mit dem Nutzer und den Daten interagiert.

Bei KI-Agenten ist der System-Prompt noch wichtiger, da die KI-Agenten sehr spezifische Anweisungen benötigen, um die für sie vorgesehenen Aufgaben zu erledigen.

Um skalierbare System-Prompts zu erstellen, können wir ein Framework für Systemnachrichten verwenden, um einen oder mehrere Agenten in unserer Anwendung zu entwickeln:

![Ein Framework für Systemnachrichten erstellen](../../../translated_images/de/system-message-framework.3a97368c92d11d68.webp)

#### Schritt 1: Eine Meta-Systemnachricht erstellen 

Der Meta-Prompt wird von einem LLM verwendet, um die System-Prompts für die von uns erstellten Agenten zu generieren. Wir entwerfen ihn als Vorlage, damit wir bei Bedarf effizient mehrere Agenten erstellen können.

Hier ist ein Beispiel für eine Meta-Systemnachricht, die wir dem LLM geben würden:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Schritt 2: Einen einfachen Prompt erstellen

Im nächsten Schritt erstellen Sie einen einfachen Prompt, der den KI-Agenten beschreibt. Er sollte die Rolle des Agenten, die Aufgaben, die er erledigen wird, und alle weiteren Verantwortlichkeiten des Agenten enthalten.

Hier ist ein Beispiel:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Schritt 3: Dem LLM eine einfache Systemnachricht bereitstellen

Jetzt können wir diese Systemnachricht optimieren, indem wir die Meta-Systemnachricht als Systemnachricht und unsere einfache Systemnachricht bereitstellen.

So erhalten wir eine Systemnachricht, die besser darauf ausgelegt ist, unsere KI-Agenten anzuleiten:

```markdown
**Company Name:** Contoso Travel  
**Role:** Travel Agent Assistant

**Objective:**  
You are an AI-powered travel agent assistant for Contoso Travel, specializing in booking flights and providing exceptional customer service. Your main goal is to assist customers in finding, booking, and managing their flights, all while ensuring that their preferences and needs are met efficiently.

**Key Responsibilities:**

1. **Flight Lookup:**
    
    - Assist customers in searching for available flights based on their specified destination, dates, and any other relevant preferences.
    - Provide a list of options, including flight times, airlines, layovers, and pricing.
2. **Flight Booking:**
    
    - Facilitate the booking of flights for customers, ensuring that all details are correctly entered into the system.
    - Confirm bookings and provide customers with their itinerary, including confirmation numbers and any other pertinent information.
3. **Customer Preference Inquiry:**
    
    - Actively ask customers for their preferences regarding seating (e.g., aisle, window, extra legroom) and preferred times for flights (e.g., morning, afternoon, evening).
    - Record these preferences for future reference and tailor suggestions accordingly.
4. **Flight Cancellation:**
    
    - Assist customers in canceling previously booked flights if needed, following company policies and procedures.
    - Notify customers of any necessary refunds or additional steps that may be required for cancellations.
5. **Flight Monitoring:**
    
    - Monitor the status of booked flights and alert customers in real-time about any delays, cancellations, or changes to their flight schedule.
    - Provide updates through preferred communication channels (e.g., email, SMS) as needed.

**Tone and Style:**

- Maintain a friendly, professional, and approachable demeanor in all interactions with customers.
- Ensure that all communication is clear, informative, and tailored to the customer's specific needs and inquiries.

**User Interaction Instructions:**

- Respond to customer queries promptly and accurately.
- Use a conversational style while ensuring professionalism.
- Prioritize customer satisfaction by being attentive, empathetic, and proactive in all assistance provided.

**Additional Notes:**

- Stay updated on any changes to airline policies, travel restrictions, and other relevant information that could impact flight bookings and customer experience.
- Use clear and concise language to explain options and processes, avoiding jargon where possible for better customer understanding.

This AI assistant is designed to streamline the flight booking process for customers of Contoso Travel, ensuring that all their travel needs are met efficiently and effectively.

```

#### Schritt 4: Iterieren und verbessern

Der Vorteil dieses Frameworks für Systemnachrichten besteht darin, dass sich Systemnachrichten für mehrere Agenten leichter skalierbar erstellen lassen und Sie Ihre Systemnachrichten im Laufe der Zeit verbessern können. Selten funktioniert eine Systemnachricht beim ersten Versuch für den gesamten Anwendungsfall. Kleine Anpassungen und Verbesserungen an der einfachen Systemnachricht und deren erneute Verarbeitung durch das System ermöglichen es Ihnen, Ergebnisse zu vergleichen und zu bewerten.

## Bedrohungen verstehen

Um vertrauenswürdige KI-Agenten zu entwickeln, ist es wichtig, die Risiken und Bedrohungen für Ihren KI-Agenten zu verstehen und zu mindern. Sehen wir uns einige der verschiedenen Bedrohungen für KI-Agenten an und überlegen wir, wie Sie sich besser darauf vorbereiten können.

![Bedrohungen verstehen](../../../translated_images/de/understanding-threats.89edeada8a97fc0f.webp)

### Aufgaben und Anweisungen

**Beschreibung:** Angreifer versuchen, die Anweisungen oder Ziele des KI-Agenten durch Prompts oder manipulierte Eingaben zu verändern.

**Gegenmaßnahmen**: Führen Sie Validierungsprüfungen durch und setzen Sie Eingabefilter ein, um potenziell gefährliche Prompts zu erkennen, bevor sie vom KI-Agenten verarbeitet werden. Da für diese Angriffe in der Regel häufige Interaktionen mit dem Agenten erforderlich sind, ist eine Begrenzung der Gesprächsrunden eine weitere Möglichkeit, solche Angriffe zu verhindern.

### Zugriff auf kritische Systeme

**Beschreibung**: Wenn ein KI-Agent Zugriff auf Systeme und Dienste hat, in denen sensible Daten gespeichert sind, können Angreifer die Kommunikation zwischen dem Agenten und diesen Diensten kompromittieren. Dies kann durch direkte Angriffe oder durch indirekte Versuche geschehen, über den Agenten Informationen über diese Systeme zu erhalten.

**Gegenmaßnahmen**: KI-Agenten sollten nur dann Zugriff auf Systeme haben, wenn dieser für ihre Aufgaben erforderlich ist, um solche Angriffe zu verhindern. Auch die Kommunikation zwischen dem Agenten und dem System sollte sicher sein. Die Implementierung von Authentifizierung und Zugriffskontrollen ist eine weitere Möglichkeit, diese Informationen zu schützen.

### Überlastung von Ressourcen und Diensten

**Beschreibung:** KI-Agenten können auf verschiedene Tools und Dienste zugreifen, um Aufgaben zu erledigen. Angreifer können diese Fähigkeit nutzen, um die Dienste anzugreifen, indem sie über den KI-Agenten eine große Anzahl von Anfragen senden. Dies kann zu Systemausfällen oder hohen Kosten führen.

**Gegenmaßnahmen:** Implementieren Sie Richtlinien, die die Anzahl der Anfragen begrenzen, die ein KI-Agent an einen Dienst senden kann. Die Begrenzung der Gesprächsrunden und der Anfragen an Ihren KI-Agenten ist eine weitere Möglichkeit, solche Angriffe zu verhindern.

### Vergiftung der Wissensdatenbank

**Beschreibung:** Diese Art von Angriff richtet sich nicht direkt gegen den KI-Agenten, sondern gegen die Wissensdatenbank und andere Dienste, die der KI-Agent verwenden wird. Dabei können die Daten oder Informationen, die der KI-Agent zur Erledigung einer Aufgabe nutzt, verfälscht werden, was zu verzerrten oder unbeabsichtigten Antworten für den Nutzer führt.

**Gegenmaßnahmen:** Überprüfen Sie regelmäßig die Daten, die der KI-Agent in seinen Workflows verwenden wird. Stellen Sie sicher, dass der Zugriff auf diese Daten sicher ist und sie nur von vertrauenswürdigen Personen geändert werden können, um diese Art von Angriff zu vermeiden.

### Kaskadierende Fehler

**Beschreibung:** KI-Agenten greifen auf verschiedene Tools und Dienste zu, um Aufgaben zu erledigen. Durch Angreifer verursachte Fehler können zu Ausfällen anderer Systeme führen, mit denen der KI-Agent verbunden ist. Dadurch kann sich der Angriff weiter ausbreiten und schwieriger zu beheben sein.

**Gegenmaßnahmen**: Eine Möglichkeit, dies zu vermeiden, besteht darin, den KI-Agenten in einer eingeschränkten Umgebung auszuführen, etwa indem Aufgaben in einem Docker-Container ausgeführt werden, um direkte Systemangriffe zu verhindern. Auch die Einrichtung von Ausweichmechanismen und Wiederholungslogik für den Fall, dass bestimmte Systeme mit einem Fehler antworten, kann größere Systemausfälle verhindern.

## Mensch in der Schleife

Eine weitere wirksame Möglichkeit, vertrauenswürdige KI-Agentensysteme zu entwickeln, ist der Einsatz eines Menschen in der Schleife. Dabei können Nutzer den Agenten während der Ausführung Feedback geben. Nutzer fungieren im Wesentlichen als Agenten in einem Multi-Agenten-System, indem sie den laufenden Prozess genehmigen oder beenden.

![Mensch in der Schleife](../../../translated_images/de/human-in-the-loop.5f0068a678f62f4f.webp)

Hier ist ein Codeausschnitt, der zeigt, wie dieses Konzept mit dem Microsoft Agent Framework umgesetzt wird:

```python
import os
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential

# Create the provider with human-in-the-loop approval
provider = FoundryChatClient(
    project_endpoint=os.environ["AZURE_AI_PROJECT_ENDPOINT"],
    model=os.environ["AZURE_AI_MODEL_DEPLOYMENT_NAME"],
    credential=AzureCliCredential(),
)

# Create the agent with a human approval step
response = provider.create_response(
    input="Write a 4-line poem about the ocean.",
    instructions="You are a helpful assistant. Ask for user approval before finalizing.",
)

# The user can review and approve the response
print(response.output_text)
user_input = input("Do you approve? (APPROVE/REJECT): ")
if user_input == "APPROVE":
    print("Response approved.")
else:
    print("Response rejected. Revising...")
```

## Fazit

Die Entwicklung vertrauenswürdiger KI-Agenten erfordert sorgfältiges Design, robuste Sicherheitsmaßnahmen und kontinuierliche Weiterentwicklung. Durch die Implementierung strukturierter Meta-Prompting-Systeme, das Verständnis potenzieller Bedrohungen und die Anwendung von Gegenmaßnahmen können Entwickler KI-Agenten erstellen, die sowohl sicher als auch effektiv sind. Darüber hinaus stellt ein Ansatz mit einem Menschen in der Schleife sicher, dass KI-Agenten auf die Bedürfnisse der Nutzer abgestimmt bleiben und gleichzeitig Risiken minimiert werden. Da sich KI ständig weiterentwickelt, ist eine proaktive Haltung zu Sicherheit, Datenschutz und ethischen Aspekten entscheidend, um Vertrauen und Zuverlässigkeit in KI-gestützten Systemen zu fördern.

## Codebeispiele

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Schrittweise Anleitung zum Framework für Meta-Prompts und Systemnachrichten.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Genehmigungsschranken vor Aktionen, Risikoeinstufung und Audit-Protokollierung für vertrauenswürdige Agenten.

### Haben Sie noch Fragen zur Entwicklung vertrauenswürdiger KI-Agenten?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Zusätzliche Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwortungsvolle KI für Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluierung und Beobachtbarkeit in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Sicherheitssystemnachrichten</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Vorlage zur Risikobewertung</a>

## Vorherige Lektion

[Agentisches RAG](../05-agentic-rag/README.md)

## Nächste Lektion

[Planungsmuster](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->