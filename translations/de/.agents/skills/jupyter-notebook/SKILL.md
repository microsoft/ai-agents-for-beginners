---
name: jupyter-notebook
---
# Jupyter-Notebook-Skill

Erstelle saubere, reproduzierbare Jupyter-Notebooks für zwei Hauptanwendungsfälle:

- Experimente und explorative Analysen
- Tutorials und an der Wissensvermittlung orientierte Anleitungen

Verwende vorzugsweise die mitgelieferten Vorlagen und das Hilfsskript, um eine einheitliche Struktur zu erhalten und weniger JSON-Fehler zu machen.

## Wann verwenden
- Erstelle ein neues `.ipynb` Notizbuch von Grund auf.
- Wandle grobe Notizen oder Skripte in ein strukturiertes Notizbuch um.
- Überarbeite ein vorhandenes Notizbuch, damit es reproduzierbarer und leichter zu überfliegen ist.
- Erstelle Experimente oder Tutorials, die andere lesen oder erneut ausführen werden.

## Entscheidungsbaum
- Wenn die Anfrage explorativ, analytisch oder hypothesengeleitet ist, wähle `experiment`.
- Wenn die Anfrage der Wissensvermittlung dient, schrittweise aufgebaut oder auf ein bestimmtes Publikum zugeschnitten ist, wähle `tutorial`.
- Behandle die Bearbeitung eines vorhandenen Notizbuchs als Überarbeitung: Bewahre die Absicht und verbessere die Struktur.

## Skill-Pfad (einmalig festlegen)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Benutzerbezogene Skills werden installiert unter `$CODEX_HOME/skills` (Standard: `~/.codex/skills`).

## Arbeitsablauf
1. Lege die Absicht fest.
Bestimme die Art des Notizbuchs: `experiment` oder `tutorial`.
Halte das Ziel, das Publikum und fest, woran sich erkennen lässt, dass die Arbeit abgeschlossen ist.

2. Erstelle ein Grundgerüst anhand der Vorlage.
Verwende das Hilfsskript, damit du das rohe Notizbuch-JSON nicht von Hand erstellen musst.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. Fülle das Notizbuch mit kleinen, ausführbaren Schritten.
Beschränke jede Codezelle auf einen einzelnen Schritt.
Füge kurze Markdown-Zellen hinzu, die Zweck und erwartetes Ergebnis erläutern.
Vermeide große, unübersichtliche Ausgaben, wenn eine kurze Zusammenfassung ausreicht.

4. Wende das passende Muster an.
Orientiere dich bei Experimenten an `references/experiment-patterns.md`.
Orientiere dich bei Tutorials an `references/tutorial-patterns.md`.

5. Bearbeite vorhandene Notizbücher auf sichere Weise.
Bewahre die Struktur des Notizbuchs; ordne Zellen nur dann neu an, wenn dadurch der Ablauf von oben nach unten verbessert wird.
Bevorzuge gezielte Änderungen gegenüber vollständigen Neufassungen.
Wenn du rohes JSON bearbeiten musst, prüfe zuerst `references/notebook-structure.md` zuerst.

6. Validiere das Ergebnis.
Führe das Notizbuch von oben nach unten aus, sofern die Umgebung dies zulässt.
Wenn eine Ausführung nicht möglich ist, sage dies ausdrücklich und erläutere, wie die lokale Validierung erfolgen kann.
Verwende die Checkliste für die abschließende Prüfung in `references/quality-checklist.md`.

## Vorlagen und Hilfsskript
- Vorlagen befinden sich unter `assets/experiment-template.ipynb` und `assets/tutorial-template.ipynb`.
- Das Hilfsskript lädt eine Vorlage, aktualisiert die Titelzelle und schreibt ein Notizbuch.

Skriptpfad:
- `$JUPYTER_NOTEBOOK_CLI` (installierter Standard: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Konventionen für temporäre Dateien und Ausgaben
- Verwende `tmp/jupyter-notebook/` für Zwischendateien; lösche sie nach Abschluss.
- Speichere endgültige Artefakte unter `output/jupyter-notebook/` wenn du in diesem Repository arbeitest.
- Verwende stabile, aussagekräftige Dateinamen (zum Beispiel, `ablation-temperature.ipynb`).

## Abhängigkeiten (nur bei Bedarf installieren)
Verwende vorzugsweise `uv` für die Verwaltung von Abhängigkeiten.

Optionale Python-Pakete für die lokale Ausführung von Notizbüchern:

```bash
uv pip install jupyterlab ipykernel
```

Das mitgelieferte Skript zum Erstellen des Grundgerüsts verwendet ausschließlich die Python-Standardbibliothek und erfordert keine zusätzlichen Abhängigkeiten.

## Umgebung
Keine erforderlichen Umgebungsvariablen.

## Referenzübersicht
- `references/experiment-patterns.md`: Struktur und Heuristiken für Experimente.
- `references/tutorial-patterns.md`: Struktur von Tutorials und didaktischer Ablauf.
- `references/notebook-structure.md`: JSON-Form eines Notizbuchs und Regeln für sicheres Bearbeiten.
- `references/quality-checklist.md`: Checkliste für die abschließende Validierung.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->