---
name: jupyter-notebook
---
# Jupyter Notebook-färdighet

Skapa rena och reproducerbara Jupyter-anteckningsböcker för två huvudsakliga användningsområden:

- Experiment och utforskande analys
- Handledning och stegvisa genomgångar med fokus på undervisning

Använd i första hand de medföljande mallarna och hjälpskriptet för att få en enhetlig struktur och undvika JSON-misstag.

## När du ska använda den
- Skapa en ny `.ipynb` anteckningsbok från grunden.
- Omvandla ostrukturerade anteckningar eller skript till en strukturerad anteckningsbok.
- Omstrukturera en befintlig anteckningsbok så att den blir mer reproducerbar och lättare att överblicka.
- Skapa experiment eller handledningar som andra ska läsa eller köra igen.

## Beslutsträd
- Om förfrågan är utforskande, analytisk eller hypotesdriven väljer du `experiment`.
- Om förfrågan är instruktiv, stegvis eller anpassad för en viss målgrupp väljer du `tutorial`.
- Om du redigerar en befintlig anteckningsbok ska du behandla det som en omstrukturering: bevara avsikten och förbättra strukturen.

## Sökväg till färdigheten (ställs in en gång)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Färdigheter som är begränsade till användaren installeras i `$CODEX_HOME/skills` (standard: `~/.codex/skills`).

## Arbetsflöde
1. Fastställ syftet.
Identifiera typen av anteckningsbok: `experiment` eller `tutorial`.
Beskriv målet, målgruppen och hur ett färdigt resultat ser ut.

2. Utgå från mallen.
Använd hjälpskriptet för att slippa skriva rå JSON för anteckningsböcker för hand.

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

3. Fyll anteckningsboken med små steg som går att köra.
Låt varje kodcell fokusera på ett steg.
Lägg till korta Markdown-celler som förklarar syftet och det förväntade resultatet.
Undvik stora, svåröverskådliga utdata när en kort sammanfattning räcker.

4. Använd rätt mönster.
För experiment följer du `references/experiment-patterns.md`.
För handledningar följer du `references/tutorial-patterns.md`.

5. Redigera säkert när du arbetar med befintliga anteckningsböcker.
Bevara anteckningsbokens struktur; undvik att ändra cellernas ordning om det inte förbättrar berättelsen från början till slut.
Föredra riktade ändringar framför fullständiga omskrivningar.
Om du måste redigera rå JSON ska du granska `references/notebook-structure.md` först.

6. Validera resultatet.
Kör anteckningsboken uppifrån och ned när miljön tillåter det.
Om det inte går att köra den ska du uttryckligen säga det och beskriva hur den kan valideras lokalt.
Använd checklistan för den avslutande genomgången i `references/quality-checklist.md`.

## Mallar och hjälpskript
- Mallar finns i `assets/experiment-template.ipynb` och `assets/tutorial-template.ipynb`.
- Hjälpskriptet läser in en mall, uppdaterar titelcellen och skriver en anteckningsbok.

Sökväg till skriptet:
- `$JUPYTER_NOTEBOOK_CLI` (installerad som standard: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Konventioner för temporära filer och utdata
- Använd `tmp/jupyter-notebook/` för mellanliggande filer; ta bort dem när du är klar.
- Spara slutliga artefakter i `output/jupyter-notebook/` när du arbetar i det här kodarkivet.
- Använd stabila, beskrivande filnamn (till exempel, `ablation-temperature.ipynb`).

## Beroenden (installera endast vid behov)
Föredra `uv` för hantering av beroenden.

Valfria Python-paket för att köra anteckningsböcker lokalt:

```bash
uv pip install jupyterlab ipykernel
```

Det medföljande skriptet för att skapa grundstrukturen använder endast Pythons standardbibliotek och kräver inga ytterligare beroenden.

## Miljö
Inga obligatoriska miljövariabler.

## Referensöversikt
- `references/experiment-patterns.md`: experimentstruktur och tumregler.
- `references/tutorial-patterns.md`: handledningsstruktur och undervisningsflöde.
- `references/notebook-structure.md`: JSON-format för anteckningsböcker och regler för säker redigering.
- `references/quality-checklist.md`: checklista för slutlig validering.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->