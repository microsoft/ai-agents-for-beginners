[![Vertrauenswürdige KI-Agenten](../../../translated_images/de/lesson-6-thumbnail.a58ab36c099038d4.webp)](https://youtu.be/iZKkMEGBCUQ?si=Q-kEbcyHUMPoHp8L)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

# Vertrauenswürdige KI-Agenten entwickeln

## Einführung

In dieser Lektion geht es um:

- Wie Sie sichere und effektive KI-Agenten entwickeln und bereitstellen
- Wichtige Sicherheitsaspekte bei der Entwicklung von KI-Agenten
- Wie Sie bei der Entwicklung von KI-Agenten den Datenschutz und die Privatsphäre der Nutzer wahren

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

- Risiken bei der Erstellung von KI-Agenten erkennen und mindern.
- Sicherheitsmaßnahmen implementieren, um Daten und Zugriffe ordnungsgemäß zu verwalten.
- KI-Agenten erstellen, die den Datenschutz wahren und eine hochwertige Nutzererfahrung bieten.

## Sicherheit

Sehen wir uns zunächst an, wie sich sichere agentische Anwendungen entwickeln lassen. Sicherheit bedeutet, dass der KI-Agent wie vorgesehen funktioniert. Als Entwickler agentischer Anwendungen stehen uns Methoden und Tools zur Verfügung, mit denen wir die Sicherheit maximieren können:

### Ein Systemnachrichten-Framework erstellen

Wenn Sie jemals eine KI-Anwendung mit (LLMs)erstellt haben, wissen Sie, wie wichtig es ist, einen robusten System-Prompt oder eine robuste Systemnachricht zu entwerfen. Diese Prompts legen die Metaregeln, Anweisungen und Richtlinien dafür fest, wie das LLM mit dem Nutzer und den Daten interagiert.

Bei KI-Agenten ist der System-Prompt noch wichtiger, da sie sehr spezifische Anweisungen benötigen, um die von uns vorgesehenen Aufgaben zu erledigen.

Um skalierbare System-Prompts zu erstellen, können wir ein Systemnachrichten-Framework verwenden, mit dem sich ein oder mehrere Agenten in unserer Anwendung erstellen lassen:

![Ein Systemnachrichten-Framework erstellen](../../../translated_images/de/system-message-framework.3a97368c92d11d68.webp)

#### Schritt 1: Eine Meta-Systemnachricht erstellen 

Der Meta-Prompt wird von einem LLM verwendet, um die System-Prompts für die von uns erstellten Agenten zu generieren. Wir entwerfen ihn als Vorlage, damit wir bei Bedarf effizient mehrere Agenten erstellen können.

Hier sehen Sie ein Beispiel für eine Meta-Systemnachricht, die wir dem LLM geben würden:

```plaintext
You are an expert at creating AI agent assistants. 
You will be provided a company name, role, responsibilities and other
information that you will use to provide a system prompt for.
To create the system prompt, be descriptive as possible and provide a structure that a system using an LLM can better understand the role and responsibilities of the AI assistant. 
```

#### Schritt 2: Einen einfachen Prompt erstellen

Als Nächstes erstellen Sie einen einfachen Prompt, der den KI-Agenten beschreibt. Er sollte die Rolle des Agenten, die Aufgaben, die er erledigen soll, und alle weiteren Zuständigkeiten des Agenten umfassen.

Hier ist ein Beispiel:

```plaintext
You are a travel agent for Contoso Travel that is great at booking flights for customers. To help customers you can perform the following tasks: lookup available flights, book flights, ask for preferences in seating and times for flights, cancel any previously booked flights and alert customers on any delays or cancellations of flights.  
```

#### Schritt 3: Dem LLM eine einfache Systemnachricht bereitstellen

Nun können wir diese Systemnachricht optimieren, indem wir die Meta-Systemnachricht als Systemnachricht und unsere einfache Systemnachricht bereitstellen.

So erhalten wir eine Systemnachricht, die unsere KI-Agenten besser anleitet:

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

Der Vorteil dieses Systemnachrichten-Frameworks besteht darin, dass sich damit Systemnachrichten für mehrere Agenten leichter erstellen und im Laufe der Zeit verbessern lassen. Nur selten funktioniert eine Systemnachricht gleich beim ersten Versuch für den gesamten Anwendungsfall. Wenn Sie kleine Anpassungen und Verbesserungen an der einfachen Systemnachricht vornehmen und sie erneut durch das System laufen lassen, können Sie die Ergebnisse vergleichen und bewerten.

## Bedrohungen verstehen

Um vertrauenswürdige KI-Agenten zu entwickeln, müssen Sie die Risiken und Bedrohungen für Ihren KI-Agenten verstehen und mindern. Sehen wir uns nur einige der verschiedenen Bedrohungen für KI-Agenten an und wie Sie sich besser darauf vorbereiten können.

![Bedrohungen verstehen](../../../translated_images/de/understanding-threats.89edeada8a97fc0f.webp)

### Aufgaben und Anweisungen

**Beschreibung:** Angreifer versuchen, die Anweisungen oder Ziele des KI-Agenten durch Prompts oder manipulierte Eingaben zu ändern.

**Risikominderung**: Führen Sie Validierungsprüfungen durch und verwenden Sie Eingabefilter, um potenziell gefährliche Prompts zu erkennen, bevor der KI-Agent sie verarbeitet. Da diese Angriffe in der Regel häufige Interaktionen mit dem Agenten erfordern, können Sie sie außerdem verhindern, indem Sie die Anzahl der Gesprächsrunden begrenzen.

### Zugriff auf kritische Systeme

**Beschreibung**: Hat ein KI-Agent Zugriff auf Systeme und Dienste, in denen vertrauliche Daten gespeichert sind, können Angreifer die Kommunikation zwischen dem Agenten und diesen Diensten kompromittieren. Dabei kann es sich um direkte Angriffe oder um indirekte Versuche handeln, über den Agenten Informationen über diese Systeme zu erlangen.

**Risikominderung**: KI-Agenten sollten nur dann Zugriff auf Systeme erhalten, wenn er erforderlich ist, um solche Angriffe zu verhindern. Auch die Kommunikation zwischen Agent und System sollte sicher sein. Authentifizierung und Zugriffskontrollen sind weitere Möglichkeiten, diese Informationen zu schützen.

### Überlastung von Ressourcen und Diensten

**Beschreibung:** KI-Agenten können auf verschiedene Tools und Dienste zugreifen, um Aufgaben zu erledigen. Angreifer können diese Fähigkeit ausnutzen, indem sie über den KI-Agenten eine große Anzahl von Anfragen senden. Dies kann zu Systemausfällen oder hohen Kosten führen.

**Risikominderung:** Legen Sie Richtlinien fest, um die Anzahl der Anfragen zu begrenzen, die ein KI-Agent an einen Dienst senden kann. Auch eine Begrenzung der Gesprächsrunden und Anfragen an Ihren KI-Agenten kann solche Angriffe verhindern.

### Vergiftung der Wissensdatenbank

**Beschreibung:** Bei dieser Art von Angriff wird nicht der KI-Agent direkt angegriffen, sondern die Wissensdatenbank und andere Dienste, die der KI-Agent nutzen wird. Dabei können die Daten oder Informationen verfälscht werden, auf die der KI-Agent zur Erledigung einer Aufgabe zurückgreift. Dies kann zu voreingenommenen oder unbeabsichtigten Antworten für den Nutzer führen.

**Risikominderung:** Überprüfen Sie regelmäßig die Daten, die der KI-Agent in seinen Workflows verwendet. Stellen Sie sicher, dass der Zugriff auf diese Daten geschützt ist und dass sie nur von vertrauenswürdigen Personen geändert werden können, um diese Art von Angriff zu vermeiden.

### Kaskadierende Fehler

**Beschreibung:** KI-Agenten greifen auf verschiedene Tools und Dienste zu, um Aufgaben zu erledigen. Von Angreifern verursachte Fehler können zu Ausfällen anderer Systeme führen, mit denen der KI-Agent verbunden ist. Dadurch kann sich der Angriff weiter ausbreiten und schwieriger zu beheben sein.

**Risikominderung**: Eine Möglichkeit, dies zu verhindern, besteht darin, den KI-Agenten in einer eingeschränkten Umgebung auszuführen, beispielsweise in einem Docker-Container, um direkte Systemangriffe zu verhindern. Auch Rückfallmechanismen und Wiederholungslogik für den Fall, dass bestimmte Systeme mit einem Fehler antworten, können größere Systemausfälle verhindern.

## Mensch in der Schleife

Eine weitere wirksame Möglichkeit, vertrauenswürdige KI-Agentensysteme zu entwickeln, ist die Einbindung eines Menschen in die Schleife. Dadurch können Nutzer den Agenten während der Ausführung Feedback geben. Im Grunde übernehmen die Nutzer die Rolle von Agenten in einem Multi-Agenten-System, indem sie den laufenden Prozess genehmigen oder beenden.

![Mensch in der Schleife](../../../translated_images/de/human-in-the-loop.5f0068a678f62f4f.webp)

Hier sehen Sie einen Codeausschnitt, der anhand des Microsoft Agent Frameworks zeigt, wie dieses Konzept umgesetzt wird:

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

Die Entwicklung vertrauenswürdiger KI-Agenten erfordert sorgfältiges Design, robuste Sicherheitsmaßnahmen und kontinuierliche Verbesserungen. Durch strukturierte Meta-Prompting-Systeme, das Verständnis potenzieller Bedrohungen und die Anwendung von Risikominderungsstrategien können Entwickler sichere und effektive KI-Agenten erstellen. Darüber hinaus sorgt die Einbindung eines Menschen in die Schleife dafür, dass KI-Agenten an den Bedürfnissen der Nutzer ausgerichtet bleiben und Risiken minimiert werden. Während sich KI weiterentwickelt, sind eine proaktive Haltung zu Sicherheit, Datenschutz und ethischen Aspekten entscheidend, um Vertrauen und Zuverlässigkeit in KI-gestützten Systemen zu fördern.

## Codebeispiele

- [`code_samples/06-system-message-framework.ipynb`](code_samples/06-system-message-framework.ipynb): Schritt-für-Schritt-Demonstration des Systemnachrichten-Frameworks mit Meta-Prompts.
- [`code_samples/06-human-in-the-loop.ipynb`](code_samples/06-human-in-the-loop.ipynb): Genehmigungsschranken vor Aktionen, Risikoeinstufung und Audit-Protokollierung für vertrauenswürdige Agenten.

### Weitere Fragen zur Entwicklung vertrauenswürdiger KI-Agenten?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.

## Weitere Ressourcen

- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">Verantwortungsvolle KI für Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/foundry/concepts/observability" target="_blank">Evaluierung und Beobachtbarkeit in Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/azure/ai-services/openai/concepts/system-message?context=%2Fazure%2Fai-studio%2Fcontext%2Fcontext&tabs=top-techniques" target="_blank">Systemnachrichten zur Sicherheit</a>
- <a href="https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-RAI-Impact-Assessment-Template.pdf?culture=en-us&country=us" target="_blank">Vorlage zur Risikobewertung</a>

## Vorherige Lektion

[Agentic RAG](../05-agentic-rag/README.md)

## Nächste Lektion

[Entwurfsmuster für die Planung](../07-planning-design/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->