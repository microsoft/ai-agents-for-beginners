---
name: testing-course-samples
description: Verwenden, wenn darum gebeten wird, das Notebook und die Codebeispiele
  des Kurses mit einer aktiven Microsoft-Foundry-/Azure-OpenAI-Konfiguration zu validieren,
  zu testen, einem Smoke-Test zu unterziehen oder auszuführen. Behandelt die Umgebungseinrichtung
  (.env, az login, Pakete), den Runner scripts/validate-notebooks.ps1, die Interpretation
  von PASS/FAIL-Ergebnissen und die Lektionen, für die zusätzliche Ressourcen erforderlich
  sind (Azure AI Search, GitHub MCP, Foundry Local, Playwright).
---
# Kursbeispiele testen

Stellen Sie sicher, dass die Kursnotizbücher und Codebeispiele mit einer aktiven
Microsoft Foundry / Azure OpenAI-Konfiguration ausgeführt werden. Das Repository enthält einen Runner unter
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) der
alle Python-Notebooks ohne Benutzeroberfläche ausführt und eine PASS-/FAIL-Matrix ausgibt.

## Wann Sie dies verwenden sollten
- „Alle Notebooks / und Beispiele mit meinem Azure-Abonnement validieren.“
- „Den Kurs nach dem Aktualisieren von Paketen oder Ändern von Modellen einem Smoke-Test unterziehen.“
- „Welche Lektionen bestehen / fallen bei Live-Tests durch?“

Verwenden Sie dies **nicht** für die GitHub-Aktion „AI Smoke Test“ (die *bereitgestellte*
gehostete Agents validiert – siehe [`tests/README.md`](../../../tests/README.md)). Diese Anleitung
führt die Notebooks lokal aus.

## Voraussetzungen (zuerst prüfen)
Bevor Sie Python starten oder Abhängigkeiten installieren, überprüfen Sie den Runner und den
Inhalt jedes Notebooks, das Sie ausführen möchten. Verwenden Sie `-List` um die Auswahl in der Vorschau anzuzeigen
ohne Python zu starten. Führen Sie keine ungeprüften PR-Branches oder manipulierten Klone
in einer Umgebung mit Anmeldeinformationen aus.

1. **Python 3.12+** mit Kursabhängigkeiten: `python -m pip install -r requirements.txt`
   sowie den Executor: `python -m pip install nbconvert ipykernel`.
2. **`.env` im Stammverzeichnis des Repositorys** (Kopie aus [`.env.example`](../../../../../.env.example)) mit mindestens:
   - `AZURE_AI_PROJECT_ENDPOINT` — Foundry-Projektendpunkt
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — eine nicht veraltete Bereitstellung (z. B. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) und `AZURE_OPENAI_DEPLOYMENT`
     für Lektionen, die Azure OpenAI direkt aufrufen (Lektion 06, 02-azure-openai, 14 Handoff/Human-in-the-Loop).
3. **`az login`** abgeschlossen — Beispiele authentifizieren sich mit `AzureCliCredential` (Entra ID, ohne Schlüssel).
4. Überprüfen Sie, ob die Modellbereitstellung vorhanden ist:
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## Validierung ausführen
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
Die Ausführung wird fail-closed abgebrochen, wenn `-TrustSelectedNotebooks` und eine Auswahl
(`-Filter`, `-Only`, oder `-All`). `-All` können nicht mit Auswahlfiltern kombiniert werden.
Filter sind praktische Auswahlmöglichkeiten, keine Sicherheitsgrenzen; breite Platzhalter können
neu hinzugefügte Notebooks einschließen. Überprüfen Sie den ausgewählten Inhalt, nicht nur die Dateinamen.

Die Vertrauensbestätigung ist **keine Sandbox**, Signaturprüfung oder Garantie dafür, dass
Notebook-Code wird mit Ihren Benutzerberechtigungen ausgeführt und kann auf
lesbare Dateien (einschließlich `.env`), geerbte Umgebungsvariablen, Netzwerk
Ressourcen und verfügbare Azure-Anmeldeinformationen zugreifen. Ein versioniertes Notebook oder ein sauberer Git-Baum
begründet kein Vertrauen. Ein böswillig veränderter Runner kann seine eigene Sperre entfernen.
Verwenden Sie einen vertrauenswürdigen Runner und separat erzwungene Isolation ohne Anmeldeinformationen oder
sensible Einbindungen, wenn Sie tatsächlich nicht vertrauenswürdigen Code untersuchen oder ausführen müssen.

Das Skript schreibt ausgeführte Kopien, Pro-Notebook-Protokolle und `results.json` nach
`$env:TEMP\aiab-nbval` und wird mit der Anzahl der Fehler beendet.

Vorübergehende Fehler (HTTP-429-Ratenbegrenzungen bei gemeinsam genutzten Abonnements, gelegentliche
`AzureCliCredential` Token-Aussetzer oder ein Timeout) werden automatisch erneut versucht
(`-Retries`, standardmäßig 2-mal, mit `-RetryDelaySeconds` Backoff, standardmäßig 20). Wenn eine
Modellbereitstellung regelmäßig HTTP 429 zurückgibt, prüfen Sie das GlobalStandard-
TPM-Kontingent (`az cognitiveservices usage list -l <region>`) — die Kapazität einer einzelnen
Bereitstellung zu erhöhen hilft nicht, wenn das *Abonnement* Kontingent erschöpft ist.

## Ergebnisse interpretieren
- `PASS` — das Notebook wurde ohne Zellfehler vollständig ausgeführt.
- `FAIL` — die erste `*Error` / `*Exception` Zeile wird angezeigt; öffnen Sie die passende
  `log_*.txt` im Ausgabeverzeichnis, um den vollständigen Stacktrace anzuzeigen.
- Der Fehler eines einzelnen Notebooks ist auf `-Timeout` (pro Zelle)begrenzt, sodass eine festhängende
  Human-in-the-Loop-Zelle als `StdinNotImplementedError` angezeigt wird, statt dass der Prozess hängen bleibt.

## Lektionen, die zusätzliche Ressourcen benötigen (ohne diese erwartungsgemäß fehlschlagen)
| Lektion | Zusätzliche Anforderung |
|--------|-------------------|
| 05 Agentic RAG | Azure AI Search (`AZURE_SEARCH_SERVICE_ENDPOINT`, Schlüssel) — verfügt über einen In-Memory-Fallback-Pfad |
| 11 MCP / GitHub | GitHub-MCP-Server + PAT |
| 13 Memory (cognee) | `cognee` mit einem Modellanbieter konfiguriert |
| 15 Browser-Use | Playwright-Browser installiert (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| 17 lokaler Agent | Foundry Local-Laufzeit + heruntergeladenes Qwen-Modell (auf dem Gerät, keine Cloud) |
| `*-dotnet-*` Notebooks | .NET-Interactive-Kernel (standardmäßig ausgeschlossen; verwenden Sie `-IncludeDotnet`) |

## Rückmeldung
Fassen Sie die Ergebnisse als PASS-/FAIL-Tabelle nach Lektion gruppiert zusammen. Trennen Sie echte Regressionen
(Code-/Konfigurationsfehler, die behoben werden müssen) von Lücken in der Umgebung (fehlendes Search/Foundry Local/PAT),
und nennen Sie `log_*.txt` für jeden tatsächlichen Fehler.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->