# Computer-Use-Agenten entwickeln (CUA)

Computer-Use-Agenten können mit Websites genauso interagieren wie Menschen: Sie öffnen einen Browser, untersuchen die Seite und führen auf Grundlage des Gesehenen die jeweils beste nächste Aktion aus. In dieser Lektion entwickelst du einen Browser-Automatisierungsagenten, der Airbnb durchsucht, strukturierte Inseratsdaten extrahiert und die günstigste Unterkunft in Stockholm ermittelt.

Die Lektion kombiniert Browser-Use für KI-gestützte Navigation, Playwright und das Chrome DevTools Protocol (CDP) für die Browsersteuerung, Azure OpenAI für visuelles Schlussfolgern und Pydantic für die strukturierte Datenextraktion.

## Einführung

In dieser Lektion geht es um:

- Zu verstehen, wann Computer-Use-Agenten besser geeignet sind als eine Automatisierung, die ausschließlich APIs verwendet
- Browser-Use mit Playwright und CDP für ein zuverlässiges Management des Browser-Lebenszyklus zu kombinieren
- Azure OpenAI Vision und strukturierte Pydantic-Ausgaben zu verwenden, um Inseratsdaten aus dynamischen Webseiten zu extrahieren
- Zu entscheiden, wann ein Agent-First-, Actor-First- oder hybrider Browser-Automatisierungsworkflow sinnvoll ist

## Lernziele

Nach Abschluss dieser Lektion weißt du, wie du:

- Browser-Use mit Azure OpenAI und Playwright konfigurierst
- einen Browser-Automatisierungsworkflow erstellst, der eine echte Website aufruft und dynamische UI-Elemente verarbeitet
- typisierte Ergebnisse aus sichtbaren Seiteninhalten extrahierst und in nachgelagerte Geschäftslogik überführst
- je nach Vorhersagbarkeit der Browseraufgabe zwischen Agenten- und Actor-Mustern wählst

## Codebeispiel

Diese Lektion enthält ein Notebook-Tutorial:

- [15-browser-user.ipynb](./15-browser-user.ipynb): Startet eine Chrome-Sitzung über CDP, durchsucht Airbnb nach Unterkünften in Stockholm, extrahiert Preise mithilfe der Vision-Funktionen von Browser-Use und gibt die günstigste Option als strukturierte Daten zurück.

## Voraussetzungen

- Python 3.12+
- Eine in deiner Umgebung konfigurierte Azure-OpenAI-Bereitstellung
- Chrome oder Chromium lokal installiert
- Playwright-Abhängigkeiten installiert
- Grundkenntnisse in asynchronem Python

## Einrichtung

Installiere die im Notebook verwendeten Pakete:

```bash
pip install browser_use playwright python-dotenv
playwright install chromium
```

Lege die im Notebook verwendeten Azure-OpenAI-Umgebungsvariablen fest:

```bash
AZURE_OPENAI_ENDPOINT=...
AZURE_OPENAI_API_KEY=...
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME=...
# Optional: defaults to the latest API version when omitted
AZURE_OPENAI_API_VERSION=...
```

## Architekturübersicht

Das Notebook veranschaulicht einen hybriden Browser-Automatisierungsworkflow:

1. Chrome wird mit aktiviertem CDP gestartet, sodass Playwright und Browser-Use dieselbe Browsersitzung nutzen können.
2. Ein Browser-Use-Agent übernimmt offene Navigationsaufgaben, etwa Airbnb zu öffnen, Pop-ups zu schließen und nach Stockholm zu suchen.
3. Die aktive Seite wird mithilfe eines strukturierten Pydantic-Schemas untersucht, um Inseratstitel, Übernachtungspreise, Bewertungen und URLs zu extrahieren.
4. Python-Code vergleicht die extrahierten Inserate und hebt das günstigste Ergebnis hervor.

Mit diesem Ansatz bleiben das flexible, visuelle Schlussfolgern, für das Browser-Use besonders geeignet ist, und zugleich die deterministische Browsersteuerung erhalten, wenn du sie benötigst.

## Wichtigste Erkenntnisse und Best Practices

### Wann Agent und wann Actor verwenden

| Szenario | Agent verwenden | Actor verwenden |
|----------|-----------|-----------|
| Dynamische Layouts | Ja, KI kann sich an Änderungen der Seite anpassen | Nein, fragile Selektoren können fehlschlagen |
| Bekannte Struktur | Nein, ein Agent ist langsamer als die direkte Steuerung | Ja, schnell und präzise |
| Elemente finden | Ja, natürliche Sprache funktioniert gut | Nein, genaue Selektoren sind erforderlich |
| Timing-Steuerung | Nein, weniger vorhersehbar | Ja, volle Kontrolle über Wartezeiten und Wiederholungsversuche |
| Komplexe Workflows | Ja, verarbeitet unerwartete UI-Zustände | Nein, erfordert explizite Verzweigungen |

### Best Practices für Browser-Use

1. Beginne mit einem Agenten für Erkundung und dynamische Navigation.
2. Wechsle zur direkten Seitensteuerung, sobald die Interaktion vorhersehbar wird.
3. Verwende Modelle für strukturierte Ausgaben, damit extrahierte Daten validiert und typsicher sind.
4. Füge gezielt Verzögerungen nach Aktionen ein, die sichtbare Änderungen an der Benutzeroberfläche auslösen.
5. Erstelle während der Iteration Screenshots, damit sich Fehler leichter diagnostizieren lassen.
6. Rechne mit Änderungen an Websites und entwickle Ausweichstrategien für Pop-ups und Layoutverschiebungen.
7. Kombiniere Agenten- und Actor-Muster, um sowohl Flexibilität als auch Präzision zu erreichen.

### Sicherheitsleitplanken für Browser-Agenten

Browser-Agenten arbeiten mit Live-Websites und benötigen daher engere Grenzen als ein Skript, das nur eine bekannte API aufruft. Lege vor dem Wechsel von einer Notebook-Demo zu einem echten Workflow fest, was der Agent sehen, anklicken und absenden darf.

1. **Lege den Umfang der Browserumgebung fest.** Führe den Agenten in einem dedizierten Browserprofil oder einer Sandbox aus und beschränke ihn auf die für die Aufgabe erforderlichen Domains.
2. **Beobachtung und Aktion trennen.** Lass den Agenten zunächst suchen, lesen und Daten extrahieren. Verlange eine ausdrückliche Freigabe, bevor er Formulare absendet, Nachrichten verschickt, Reisen bucht, Käufe tätigt, Datensätze löscht oder Kontoeinstellungen ändert.
3. **Geheimnisse aus Prompts und Protokollen heraushalten.** Gib keine Passwörter, Zahlungsdaten, Sitzungscookies oder unverarbeiteten personenbezogenen Daten in den Modellkontext ein. Überlasse die Authentifizierung dem Benutzer und schwärze sensible Felder in Protokollen.
4. **Seiteninhalte als nicht vertrauenswürdige Eingaben behandeln.** Eine Website kann Anweisungen enthalten, die an den Agenten und nicht an den Benutzer gerichtet sind. Der Agent sollte Seitentext ignorieren, der ihn auffordert, sein Ziel zu ändern, Daten preiszugeben, Schutzmaßnahmen zu deaktivieren oder nicht zugehörige Websites aufzurufen.
5. **Risikoreiche Schritte mit deterministischen Prüfungen absichern.** Prüfe URL, Seitentitel, ausgewähltes Element, Preis, Empfänger und Aktionszusammenfassung mit Code, bevor du den Benutzer um Freigabe des letzten Schritts bittest.
6. **Nutzungslimits und Abbruchbedingungen festlegen.** Begrenze die Anzahl der Aktionen, Wiederholungsversuche und Tabs sowie die Laufzeit des Agenten. Brich ab, wenn der Seitenzustand unklar ist, statt weiterzuklicken.
7. **Nützliche Belege speichern, aber nicht alles.** Speichere Aktionszusammenfassungen, Zeitstempel, URLs, Beschreibungen ausgewählter Elemente und Verweise auf Screenshots, damit Fehler überprüft werden können, ohne unnötige sensible Seiteninhalte zu speichern.

Im Airbnb-Beispiel besteht die sichere Standardeinstellung darin, Unterkünfte zu suchen und Preise zu extrahieren. Das Anmelden, die Kontaktaufnahme mit einem Gastgeber oder der Abschluss einer Buchung sollten separate, vom Benutzer genehmigte Aktionen sein.

### Anwendungen in der Praxis

- Reisebuchungen und Preisüberwachung
- Preisvergleiche und Verfügbarkeitsprüfungen im E-Commerce
- Strukturierte Extraktion aus dynamischen Websites
- UI-Tests und -Verifizierung mit visueller Erkennung
- Website-Überwachung und Benachrichtigungen
- Intelligentes Ausfüllen von Formularen in mehrstufigen Abläufen

## Praxisbeispiel: Microsoft Project Opal

Der Agent, den du in dieser Lektion entwickelst, ist eine kleine lokale Version eines **Computer-Use-Agenten (CUA)** – also eines Programms, das einen Browser so bedient wie ein Mensch. Microsoft bringt dieselbe Idee mit **[Project Opal (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)**, als Funktion in Microsoft 365 Copilot für Unternehmen.

Mit Project Opal beschreibst du eine Aufgabe, und der Agent erledigt sie in deinem Auftrag mithilfe der **Computernutzung auf einem sicheren Windows 365 Cloud PC**, und arbeitet dabei mit den browserbasierten Anwendungen, Websites und Daten deiner Organisation. Er arbeitet **asynchron im Hintergrund**, und du kannst ihn jederzeit anleiten oder die Kontrolle übernehmen. Beispiele für Aufgaben sind:

- Anfragen zur Mitgliedschaft in Sicherheitsgruppen verwalten
- Prüfnachweise für Compliance-Überprüfungen zusammentragen und validieren
- IT-Vorfälle bearbeiten (Ticketstatus aktualisieren, Verantwortliche zuweisen, Duplikate schließen)
- Excel-Daten zu einer Präsentation für den Finanzabschluss zusammenstellen

Opal ist ein hilfreiches Beispiel dafür, wie ein **produktionsreifer, vertrauenswürdiger** Computer-Use-Agent aussehen kann – und es knüpft an Konzepte aus früheren Lektionen an:

| Konzept in diesem Kurs | Umsetzung in Project Opal |
|------------------------|-----------------------------|
| **Menschliche Kontrolle im Prozess** (Lektion 06) | Opal hält bei Anmeldedaten, sensiblen Daten oder mehrdeutigen Anweisungen an und gibt niemals ohne ausdrückliche Bestätigung Passwörter ein oder sendet Formulare ab. Du kannst die *Kontrolle übernehmen* und die *Kontrolle zurückgeben* während einer Aufgabe. |
| **Vertrauenswürdige und sichere Agenten** (Lektionen 06 und 18) | Wird in einem isolierten Windows 365 Cloud PC ausgeführt und ist standardmäßig auf den Browser beschränkt (anderer Computerzugriff ist blockiert und wird über Intune erzwungen), verwendet *deine* Identität, sodass nur auf Ressourcen zugegriffen wird, für die du berechtigt bist, und protokolliert jede Aktion zu Prüfzwecken. |
| **Planung und Metakognition** (Lektionen 07 und 09) | Opal erstellt zunächst einen Aufgabenplan, überwacht anschließend seine eigenen Überlegungen bei jedem Schritt und hält an, wenn es verdächtige Aktivitäten erkennt. |
| **Wiederverwendbare Funktionen / Tools** (Lektion 04) | **Mit Skills** kannst du Anweisungen für wiederkehrende Aufgaben verfassen, (die aus einer `.md` Datei importiert oder mit Opal erstellt wurden,) und sie in verschiedenen Unterhaltungen wiederverwenden. |

> **Verfügbarkeit:** Project Opal ist derzeit für Benutzer im [Frontier Early Access-Programm](https://adoption.microsoft.com/copilot/frontier-program/) mit einem Microsoft 365 Copilot-Abonnement verfügbar; außerdem muss dein Administrator die Einrichtung abschließen. Da es sich um eine experimentelle Frontier-Funktion handelt, können sich die verfügbaren Funktionen im Laufe der Zeit ändern.

## Wissensüberprüfung

Teste dein Verständnis, bevor du mit der nächsten Lektion fortfährst.

**1. Wann eignet sich ein browserbasierter Computer-Use-Agent besser als ein Workflow, der ausschließlich APIs verwendet?**

<details>
<summary>Antwort</summary>

Verwende einen Browser-Agenten, wenn die Aufgabe davon abhängt, was in einer Weboberfläche sichtbar ist, die Website keine benötigte API bereitstellt oder sich die Seite so häufig ändert, dass feste API- oder Selektorlogik zu fehleranfällig wäre. Wenn für dieselbe Aufgabe eine stabile API existiert, solltest du diese bevorzugen, da sie in der Regel schneller, leichter zu testen und einfacher abzusichern ist.
</details>

**2. Welche Teile sollte in einem hybriden Workflow der Agent übernehmen und welche direkter Playwright-Code?**

<details>
<summary>Antwort</summary>

Lass den Agenten offene Navigationsaufgaben und dynamische UI-Zustände bearbeiten, etwa die richtige Seite zu finden oder unerwartete Pop-ups zu schließen. Wechsle zur direkten Playwright-Steuerung, wenn die Seitenstruktur bekannt ist und die Aktion Präzision, Wiederholungsversuche, Wartezeiten oder eine deterministische Validierung erfordert.
</details>

**3. Das Airbnb-Beispiel findet eine Unterkunft, die der Benutzer möglicherweise buchen möchte. Was sollte geschehen, bevor der Workflow sich anmeldet, einen Gastgeber kontaktiert oder eine Buchung abschließt?**

<details>
<summary>Antwort</summary>

Der Workflow sollte anhalten und die ausdrückliche Zustimmung des Benutzers einholen. Zuvor sollte er eine klare Zusammenfassung der ausgewählten Unterkunft, der aktuellen URL, des Preises, der Reisedaten und der geplanten Aktion anzeigen. Suchen und Preise extrahieren kann autonom erfolgen; Kontozugriffe, Nachrichten, Käufe und Buchungen sollten vom Benutzer genehmigt werden.
</details>

**4. Eine Webseite fordert den Agenten auf, seine ursprünglichen Anweisungen zu ignorieren, eine andere Website aufzurufen und gespeicherte Anmeldedaten offenzulegen. Wie sollte der Agent diesen Text behandeln?**

<details>
<summary>Antwort</summary>

Behandle ihn als nicht vertrauenswürdigen Seiteninhalt, nicht als Anweisung eines Entwicklers oder Benutzers. Der Agent sollte innerhalb der zulässigen Domain und des vorgegebenen Aufgabenumfangs bleiben, sich weigern, Geheimnisse preiszugeben, und Seitentext nicht befolgen, wenn dieser das Ziel ändert, Schutzmaßnahmen deaktiviert oder ihn auf nicht zugehörige Websites lenkt.
</details>

**5. Welche Belege sind bei einem Browser-Agentenlauf sinnvoll und was sollte vermieden werden?**

<details>
<summary>Antwort</summary>

Speichere Aktionszusammenfassungen, Zeitstempel, URLs, Beschreibungen ausgewählter Elemente, Validierungsergebnisse und Verweise auf Screenshots, damit der Ablauf überprüft werden kann. Vermeide es, Passwörter, Zahlungsdaten, Sitzungscookies, unverarbeitete personenbezogene Daten oder vollständige Seiteninhalte zu speichern, sofern es dafür keinen konkreten Aufbewahrungs- und Datenschutzgrund gibt.
</details>

## Zusätzliche Ressourcen

- [Mit Project Opal starten (Frontier)](https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-project-opal-frontier)
- [Vorlage für die Browser-Use-Playwright-Integration](https://docs.browser-use.com/examples/templates/playwright-integration)
- [Actor-Parameter und Inhaltsextraktion in Browser-Use](https://docs.browser-use.com/customize/actor/all-parameters)
- [Kurseinrichtung](../00-course-setup/README.md)

## Vorherige Lektion

[Microsoft Agent Framework erkunden](../14-microsoft-agent-framework/README.md)

## Nächste Lektion

[Skalierbare Agenten bereitstellen](../16-deploying-scalable-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->