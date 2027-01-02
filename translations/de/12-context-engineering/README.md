# Kontextentwicklung für KI-Agenten

[![Kontextentwicklung](../../../translated_images/de/lesson-12-thumbnail.ed19c94463e774d4.webp)](https://youtu.be/F5zqRV7gEag)

> _(Klicken Sie auf das Bild oben, um das Video zu dieser Lektion anzusehen)_

Es ist wichtig, die Komplexität der Anwendung zu verstehen, für die Sie einen KI-Agenten entwickeln, um einen zuverlässigen Agenten zu erstellen. Wir müssen KI-Agenten entwickeln, die Informationen effektiv verwalten, um komplexe Anforderungen zu erfüllen, die über Prompt Engineering hinausgehen.

In dieser Lektion sehen wir uns an, was Kontextentwicklung ist und welche Rolle sie beim Entwickeln von KI-Agenten spielt.

## Einführung

In dieser Lektion behandeln wir:

• **Was Kontextentwicklung ist** und warum sie sich von Prompt Engineering unterscheidet.

• **Strategien für eine effektive Kontextentwicklung**, einschließlich des Verfassens, Auswählens, Komprimierens und Isolierens von Informationen.

• **Häufige Kontextfehler** die Ihren KI-Agenten aus der Bahn werfen können, und wie Sie sie beheben.

## Lernziele

Nach Abschluss dieser Lektion wissen Sie, wie Sie:

• **Kontextentwicklung definieren** und sie von Prompt Engineering unterscheiden.

• **die zentralen Kontextkomponenten** in Anwendungen mit großen Sprachmodellen (LLM) identifizieren.

• **Strategien zum Verfassen, Auswählen, Komprimieren und Isolieren von Kontext anwenden** um die Leistung des Agenten zu verbessern.

• **häufige Kontextfehler erkennen** wie Vergiftung, Ablenkung, Verwirrung und Konflikte und Maßnahmen zu ihrer Vermeidung umsetzen.

## Was ist Kontextentwicklung?

Bei KI-Agenten bestimmt der Kontext, welche Aktionen ein KI-Agent plant. Kontextentwicklung ist die Praxis, sicherzustellen, dass der KI-Agent über die richtigen Informationen verfügt, um den nächsten Aufgabenschritt auszuführen. Das Kontextfenster ist in seiner Größe begrenzt. Daher müssen wir als Entwickler von Agenten Systeme und Prozesse entwickeln, mit denen sich Informationen im Kontextfenster hinzufügen, entfernen und verdichten lassen.

### Prompt Engineering vs. Kontextentwicklung

Prompt Engineering konzentriert sich auf eine einzelne, statische Anweisungssammlung, die KI-Agenten mithilfe von Regeln effektiv leitet. Kontextentwicklung befasst sich mit der Verwaltung dynamischer Informationen, einschließlich des ursprünglichen Prompts, damit der KI-Agent im Laufe der Zeit über alles Nötige verfügt. Bei der Kontextentwicklung geht es vor allem darum, diesen Prozess wiederholbar und zuverlässig zu gestalten.

### Kontextarten

[![Kontextarten](../../../translated_images/de/context-types.fc10b8927ee43f06.webp)](https://youtu.be/F5zqRV7gEag)

Wichtig ist, dass Kontext nicht nur aus einer einzigen Sache besteht. Die benötigten Informationen können aus ganz unterschiedlichen Quellen stammen. Wir müssen dafür sorgen, dass der Agent auf diese Quellen zugreifen kann:

Zu den Kontextarten, die ein KI-Agent möglicherweise verwalten muss, gehören:

• **Anweisungen:** Sie entsprechen den „Regeln“ des Agenten: Prompts, Systemnachrichten, Few-Shot-Beispiele, (die der KI zeigen, wie etwas zu tun ist), sowie Beschreibungen der Tools, die sie verwenden kann. Hier überschneiden sich die Schwerpunkte von Prompt Engineering und Kontextentwicklung.

• **Wissen:** Dazu gehören Fakten, aus Datenbanken abgerufene Informationen oder langfristige Erinnerungen, die der Agent angesammelt hat. Dazu zählt auch die Integration eines Retrieval-Augmented-Generation- (RAG-) Systems, falls ein Agent auf verschiedene Wissensspeicher und Datenbanken zugreifen muss.

• **Tools:** Dazu gehören Definitionen externer Funktionen, APIs und MCP-Server, die der Agent aufrufen kann, sowie die Rückmeldungen (und Ergebnisse,) die er durch ihre Verwendung erhält.

• **Unterhaltungsverlauf:** Der laufende Dialog mit einem Benutzer. Mit der Zeit werden diese Unterhaltungen länger und komplexer und beanspruchen dadurch Platz im Kontextfenster.

• **Benutzereinstellungen:** Im Laufe der Zeit gewonnene Informationen darüber, was einem Benutzer gefällt oder nicht gefällt. Diese können gespeichert und bei wichtigen Entscheidungen berücksichtigt werden, um dem Benutzer zu helfen.

## Strategien für eine effektive Kontextentwicklung

### Strategien zur Planung

[![Bewährte Vorgehensweisen für die Kontextentwicklung](../../../translated_images/de/best-practices.f4170873dc554f58.webp)](https://youtu.be/F5zqRV7gEag)

Eine gute Kontextentwicklung beginnt mit einer guten Planung. Dieser Ansatz hilft Ihnen dabei, darüber nachzudenken, wie Sie das Konzept der Kontextentwicklung anwenden können:

1. **Klare Ergebnisse festlegen** – Die Ergebnisse der Aufgaben, die KI-Agenten übernehmen, sollten klar definiert sein. Beantworten Sie die Frage: „Wie sieht die Welt aus, wenn der KI-Agent seine Aufgabe erledigt hat?“ Anders gesagt: Welche Änderung, Information oder Antwort sollte dem Benutzer nach der Interaktion mit dem KI-Agenten vorliegen?
2. **Den Kontext abbilden** – Nachdem Sie die Ergebnisse für den KI-Agenten festgelegt haben, müssen Sie die Frage beantworten: „Welche Informationen benötigt der KI-Agent, um diese Aufgabe zu erledigen?“ So können Sie nachverfolgen, wo sich diese Informationen befinden könnten.
3. **Kontext-Pipelines erstellen** – Da Sie nun wissen, wo sich die Informationen befinden, müssen Sie die Frage beantworten: „Wie erhält der Agent diese Informationen?“ Dafür gibt es verschiedene Möglichkeiten, darunter RAG, die Verwendung von MCP-Servern und andere Tools.

### Praktische Strategien

Die Planung ist wichtig. Sobald die Informationen jedoch in das Kontextfenster unseres Agenten einfließen, brauchen wir praktische Strategien, um sie zu verwalten:

#### Kontext verwalten

Einige Informationen werden automatisch zum Kontextfenster hinzugefügt. Bei der Kontextentwicklung geht es jedoch darum, diese Informationen aktiver zu verwalten. Dazu eignen sich einige Strategien:

 1. **Agenten-Notizblock**
 Damit kann ein KI-Agent während einer einzelnen Sitzung Notizen zu relevanten Informationen über die aktuelle Aufgabe und die Interaktionen mit dem Benutzer machen. Diese Notizen sollten außerhalb des Kontextfensters in einer Datei oder einem Laufzeitobjekt abgelegt werden, aus dem der Agent sie bei Bedarf später in der Sitzung abrufen kann.

 2. **Erinnerungen**
 Notizblöcke eignen sich gut, um Informationen außerhalb des Kontextfensters einer einzelnen Sitzung zu verwalten. Erinnerungen ermöglichen es Agenten, relevante Informationen über mehrere Sitzungen hinweg zu speichern und abzurufen. Dazu können Zusammenfassungen, Benutzereinstellungen und Feedback für zukünftige Verbesserungen gehören.

 3. **Kontext komprimieren**
  Wenn das Kontextfenster anwächst und sich seiner Grenze nähert, können Techniken wie Zusammenfassen und Kürzen eingesetzt werden. Dabei werden entweder nur die relevantesten Informationen beibehalten oder ältere Nachrichten entfernt.
  
 4. **Multi-Agenten-Systeme**
  Die Entwicklung eines Multi-Agenten-Systems ist eine Form der Kontextentwicklung, da jeder Agent über ein eigenes Kontextfenster verfügt. Wie dieser Kontext geteilt und an andere Agenten weitergegeben wird, sollte bei der Entwicklung solcher Systeme ebenfalls geplant werden.
  
 5. **Sandbox-Umgebungen**
  Wenn ein Agent Code ausführen oder große Informationsmengen in einem Dokument verarbeiten muss, kann die Verarbeitung der Ergebnisse viele Tokens beanspruchen. Statt all dies im Kontextfenster zu speichern, kann der Agent eine Sandbox-Umgebung verwenden, die den Code ausführt und nur die Ergebnisse sowie andere relevante Informationen ausliest.
  
 6. **Laufzeitstatusobjekte**
   Dazu werden Informationscontainer erstellt, um Situationen zu verwalten, in denen der Agent auf bestimmte Informationen zugreifen muss. Bei einer komplexen Aufgabe könnte ein Agent so die Ergebnisse jedes Teilschritts nach und nach speichern. Dadurch bleibt der Kontext auf diese bestimmte Teilaufgabe beschränkt.

#### Kontext überprüfen

Nachdem Sie eine dieser Strategien angewendet haben, lohnt es sich zu überprüfen, was der nächste Modellaufruf tatsächlich erhalten hat. Eine hilfreiche Frage zur Fehlersuche lautet:

> Hat der Agent zu viel oder den falschen Kontext geladen oder benötigten Kontext übersehen?

Sie müssen keine rohen Prompts, Tool-Ausgaben oder Speicherinhalte protokollieren, um diese Frage zu beantworten. Bevorzugen Sie in Produktionsumgebungen kleine Kontextprüfungsdatensätze, die Mengen, IDs, Hashes und Richtlinienkennzeichnungen erfassen:

- **Auswahl:** Erfassen Sie, wie viele mögliche Textabschnitte, Tools oder Erinnerungen berücksichtigt und wie viele ausgewählt wurden sowie welche Regel oder Bewertung dazu führte, dass die übrigen herausgefiltert wurden.
- **Komprimierung:** Erfassen Sie den Quellbereich oder die Trace-ID, die Zusammenfassungs-ID, die geschätzte Token-Anzahl vor und nach der Komprimierung und ob der Rohinhalt vom nächsten Aufruf ausgeschlossen wurde.
- **Isolierung:** Notieren Sie, welche Teilaufgabe in einem separaten Agenten, einer separaten Sitzung oder einer Sandbox ausgeführt wurde, welche begrenzte Zusammenfassung zurückgegeben wurde und ob umfangreiche Tool-Ausgaben außerhalb des Kontexts des übergeordneten Agenten blieben.
- **Speicher und RAG:** Speichern Sie IDs von abgerufenen Dokumenten und Erinnerungen, Bewertungen, ausgewählte IDs und den Schwärzungsstatus anstelle des vollständigen abgerufenen Textes.
- **Sicherheit und Datenschutz:** Bevorzugen Sie Hashes, IDs, Token-Kategorien und Richtlinienkennzeichnungen gegenüber sensiblen Prompt-Texten, Tool-Argumenten, Tool-Ergebnissen oder Inhalten aus dem Benutzerspeicher.

Ziel ist nicht, mehr Kontext zu speichern. Es geht darum, genügend Hinweise zu hinterlassen, damit ein Entwickler erkennen kann, welche Kontextstrategie ausgeführt wurde und ob sie den nächsten Modellaufruf wie beabsichtigt verändert hat.

### Beispiel für Kontextentwicklung

Angenommen, wir möchten, dass ein KI-Agent **"eine Reise nach Paris für mich bucht."**

• Ein einfacher Agent, der nur Prompt Engineering verwendet, könnte etwa antworten: **"Okay, wann möchten Sie nach Paris reisen?**". Er hat lediglich Ihre direkte Frage verarbeitet, und zwar zu dem Zeitpunkt, als der Benutzer sie gestellt hat.

• Ein Agent, der die behandelten Strategien zur Kontextentwicklung verwendet, würde viel mehr tun. Noch bevor er antwortet, könnte sein System:

  ◦ **Ihren Kalender prüfen** um verfügbare Termine zu finden (und Echtzeitdaten abrufen).

 ◦ **Sich an frühere Reisevorlieben erinnern** (aus dem Langzeitspeicher) zum Beispiel an Ihre bevorzugte Fluggesellschaft, Ihr Budget oder daran, ob Sie Direktflüge bevorzugen.

 ◦ **Verfügbare Tools ermitteln** für Flug- und Hotelbuchungen.

- Eine beispielhafte Antwort könnte dann lauten: „Hallo [Your Name]! ich sehe, dass Sie in der ersten Oktoberwoche frei haben. Soll ich nach Direktflügen nach Paris suchen mit [Preferred Airline] innerhalb Ihres üblichen Budgets von [Budget]?“ Diese umfassendere, kontextbezogene Antwort zeigt die Leistungsfähigkeit der Kontextentwicklung.

## Häufige Kontextfehler

### Kontextvergiftung

**Was ist das?:** Wenn eine Halluzination (also eine vom LLM erzeugte Falschinformation,) oder ein Fehler in den Kontext gelangt und wiederholt herangezogen wird, kann der Agent unmögliche Ziele verfolgen oder unsinnige Strategien entwickeln.

**Was ist zu tun?:** Implementieren Sie **eine Kontextvalidierung** und **Quarantäne**. Validieren Sie Informationen, bevor sie zum Langzeitspeicher hinzugefügt werden. Wird eine mögliche Vergiftung erkannt, beginnen Sie neue Kontext-Threads, um eine Ausbreitung der fehlerhaften Informationen zu verhindern.

**Beispiel: Reisebuchung:** Ihr Agent halluziniert einen **Direktflug von einem kleinen Regionalflughafen zu einer weit entfernten internationalen Stadt,** die in Wirklichkeit gar keine internationalen Flüge anbietet. Diese nicht existente Flugverbindung wird im Kontext gespeichert. Wenn Sie den Agenten später bitten, die Reise zu buchen, sucht er immer wieder nach Tickets für diese unmögliche Strecke, was zu wiederholten Fehlern führt.

**Lösung:** Fügen Sie einen Schritt hinzu, der **die Existenz des Flugs und die Flugstrecken mithilfe einer Echtzeit-API überprüft,** _bevor_ die Flugdetails zum Arbeitskontext des Agenten hinzugefügt werden. Schlägt die Validierung fehl, werden die fehlerhaften Informationen „unter Quarantäne gestellt“ und nicht weiter verwendet.

### Kontextablenkung

**Was ist das?:** Wenn der Kontext so umfangreich wird, dass sich das Modell zu sehr auf den angesammelten Verlauf konzentriert, anstatt das während des Trainings Gelernte zu nutzen. Dies führt zu wiederholten oder wenig hilfreichen Aktionen. Modelle können bereits Fehler machen, bevor das Kontextfenster voll ist.

**Was ist zu tun?:** Verwenden Sie **Kontextzusammenfassungen**. Komprimieren Sie angesammelte Informationen regelmäßig zu kürzeren Zusammenfassungen. Behalten Sie wichtige Details bei und entfernen Sie überflüssigen Verlauf. So lässt sich der Fokus „zurücksetzen“.

**Beispiel: Reisebuchung:** Sie haben lange über verschiedene Traumreiseziele gesprochen, einschließlich einer ausführlichen Schilderung Ihrer Rucksackreise vor zwei Jahren. Als Sie den Agenten schließlich bitten, **"einen günstigen Flug für** **nächsten Monat zu finden,****,"** verliert er sich in den alten, irrelevanten Details und fragt immer wieder nach Ihrer Rucksackausrüstung oder früheren Reiserouten, statt Ihre aktuelle Anfrage zu berücksichtigen.

**Lösung:** Nach einer bestimmten Anzahl von Gesprächsrunden oder wenn der Kontext zu umfangreich wird, sollte der Agent **die jüngsten und relevantesten Teile des Gesprächs zusammenfassen,** mit Schwerpunkt auf Ihren aktuellen Reisedaten und Ihrem Reiseziel. Diese komprimierte Zusammenfassung verwendet er dann für den nächsten LLM-Aufruf und verwirft dabei weniger relevante Teile des früheren Gesprächs.

### Kontextverwirrung

**Was ist das?:** Wenn unnötiger Kontext, häufig in Form einer zu großen Auswahl verfügbarer Tools, dazu führt, dass das Modell schlechte Antworten generiert oder irrelevante Tools aufruft. Kleinere Modelle sind dafür besonders anfällig.

**Was ist zu tun?:** Implementieren Sie **eine Verwaltung der verfügbaren Tools** mithilfe von RAG-Techniken. Speichern Sie Tool-Beschreibungen in einer Vektordatenbank und wählen Sie _nur_ die jeweils relevantesten Tools für eine bestimmte Aufgabe aus. Untersuchungen zeigen, dass die Auswahl auf weniger als 30 Tools begrenzt werden sollte.

**Beispiel: Reisebuchung:** Ihr Agent hat Zugriff auf Dutzende Tools: `book_flight`, `book_hotel`, `rent_car`, `find_tours`, `currency_converter`, `weather_forecast`, `restaurant_reservations`. Sie fragen: **"Wie komme ich am besten in Paris herum?"** Aufgrund der schieren Anzahl an Tools ist der Agent verwirrt und versucht, `book_flight` _innerhalb von_ Paris aufzurufen, obwohl Sie öffentliche Verkehrsmittel bevorzugen, oder `rent_car` obwohl Sie öffentliche Verkehrsmittel bevorzugen, weil sich die Tool-Beschreibungen überschneiden können oder der Agent schlicht nicht erkennt, welches Tool am besten geeignet ist.

**Lösung:** Verwenden Sie **RAG für Tool-Beschreibungen**. Wenn Sie fragen, wie Sie in Paris herumkommen, ruft das System dynamisch _nur_ die relevantesten Tools ab, etwa `rent_car` oder `public_transport_info` basierend auf Ihrer Anfrage und stellt dem LLM eine gezielte Auswahl an Tools zur Verfügung.

### Konflikte im Kontext

**Was ist das?:** Wenn widersprüchliche Informationen im Kontext vorhanden sind, führt dies zu uneinheitlichem Schlussfolgern oder schlechten Antworten. Dies geschieht oft, wenn Informationen schrittweise eintreffen und frühe, falsche Annahmen im Kontext verbleiben.

**Was ist zu tun?:** Verwenden Sie **Kontextbereinigung** und **Auslagerung**. Bei der Bereinigung werden veraltete oder widersprüchliche Informationen entfernt, sobald neue Details eintreffen. Durch die Auslagerung erhält das Modell einen separaten „Notizblock“, in dem es Informationen verarbeiten kann, ohne den Hauptkontext zu überladen.

**Beispiel für eine Reisebuchung:** Sie sagen Ihrem Agenten zunächst, **"Ich möchte Economy Class fliegen."** Später im Gespräch ändern Sie Ihre Meinung und sagen, **"Eigentlich möchte ich auf dieser Reise Business Class fliegen."** Wenn beide Anweisungen im Kontext verbleiben, erhält der Agent möglicherweise widersprüchliche Suchergebnisse oder ist sich nicht sicher, welche Präferenz Vorrang haben soll.

**Lösung:** Implementieren Sie **Kontextbereinigung**. Wenn eine neue Anweisung einer älteren widerspricht, wird die ältere Anweisung aus dem Kontext entfernt oder ausdrücklich überschrieben. Alternativ kann der Agent ein **Notizfeld** verwenden, um widersprüchliche Präferenzen abzugleichen, bevor er eine Entscheidung trifft, sodass nur die endgültige, konsistente Anweisung sein Handeln bestimmt.

## Noch Fragen zum Kontext-Engineering?

Treten Sie dem [Microsoft Foundry Discord](https://discord.com/invite/ATgtXmAS5D) bei, um andere Lernende kennenzulernen, an Sprechstunden teilzunehmen und Antworten auf Ihre Fragen zu KI-Agenten zu erhalten.
## Vorherige Lektion

[Agentische Protokolle](../11-agentic-protocols/README.md)

## Nächste Lektion

[Speicher für KI-Agenten](../13-agent-memory/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->