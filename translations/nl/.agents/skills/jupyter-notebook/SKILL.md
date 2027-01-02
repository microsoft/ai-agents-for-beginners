---
name: jupyter-notebook
---
# Jupyter-notebookvaardigheid

Maak nette, reproduceerbare Jupyter-notebooks voor twee hoofddoelen:

- Experimenten en verkennende analyses
- Zelfstudies en stapsgewijze uitleg gericht op onderwijs

Gebruik bij voorkeur de meegeleverde sjablonen en het hulpscript voor een consistente structuur en minder JSON-fouten.

## Wanneer gebruiken
- Maak een nieuw `.ipynb` notebook vanaf nul.
- Zet ruwe aantekeningen of scripts om in een gestructureerd notebook.
- Herstructureer een bestaand notebook zodat het beter reproduceerbaar en makkelijker scanbaar is.
- Bouw experimenten of zelfstudies die door anderen worden gelezen of opnieuw uitgevoerd.

## Beslisboom
- Als het verzoek verkennend, analytisch of hypothesegestuurd is, kies dan `experiment`.
- Als het verzoek instructief, stapsgewijs of doelgroepgericht is, kies dan `tutorial`.
- Behandel het bewerken van een bestaand notebook als een herstructurering: behoud de bedoeling en verbeter de structuur.

## Vaardigheidspad (eenmalig instellen)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Vaardigheden op gebruikersniveau worden geïnstalleerd in `$CODEX_HOME/skills` (standaard: `~/.codex/skills`).

## Werkwijze
1. Bepaal de bedoeling.
Bepaal het type notebook: `experiment` of `tutorial`.
Leg het doel, de doelgroep en de criteria voor een geslaagd resultaat vast.

2. Begin met het sjabloon.
Gebruik het hulpscript om te voorkomen dat je de ruwe notebook-JSON handmatig moet schrijven.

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

3. Vul het notebook met kleine, uitvoerbare stappen.
Richt elke codecel op één stap.
Voeg korte markdowncellen toe die het doel en het verwachte resultaat uitleggen.
Vermijd grote, onoverzichtelijke uitvoer als een korte samenvatting volstaat.

4. Pas het juiste patroon toe.
Volg voor experimenten `references/experiment-patterns.md`.
Volg voor zelfstudies `references/tutorial-patterns.md`.

5. Bewerk bestaande notebooks veilig.
Behoud de notebookstructuur; verplaats cellen alleen als dat het verhaal van begin tot eind verbetert.
Geef de voorkeur aan gerichte bewerkingen boven volledige herschrijvingen.
Als je de ruwe JSON moet bewerken, controleer dan eerst `references/notebook-structure.md` eerst.

6. Valideer het resultaat.
Voer het notebook van begin tot eind uit als de omgeving dat toelaat.
Als uitvoeren niet mogelijk is, vermeld dat dan uitdrukkelijk en geef aan hoe je het notebook lokaal kunt valideren.
Gebruik de checklist voor de laatste controle in `references/quality-checklist.md`.

## Sjablonen en hulpscript
- Sjablonen staan in `assets/experiment-template.ipynb` en `assets/tutorial-template.ipynb`.
- Het hulpscript laadt een sjabloon, werkt de titelcel bij en schrijft een notebook weg.

Pad naar het script:
- `$JUPYTER_NOTEBOOK_CLI` (standaard geïnstalleerd: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Conventies voor tijdelijke bestanden en uitvoer
- Gebruik `tmp/jupyter-notebook/` voor tussenbestanden; verwijder ze wanneer je klaar bent.
- Sla eindartefacten op in `output/jupyter-notebook/` wanneer je in deze repository werkt.
- Gebruik stabiele, beschrijvende bestandsnamen (bijvoorbeeld, `ablation-temperature.ipynb`).

## Afhankelijkheden (installeer alleen indien nodig)
Gebruik bij voorkeur `uv` voor afhankelijkheidsbeheer.

Optionele Python-pakketten voor het lokaal uitvoeren van notebooks:

```bash
uv pip install jupyterlab ipykernel
```

Het meegeleverde opstartscrip t gebruikt alleen de standaardbibliotheek van Python en vereist geen extra afhankelijkheden.

## Omgeving
Er zijn geen verplichte omgevingsvariabelen.

## Referentieoverzicht
- `references/experiment-patterns.md`: structuur en vuistregels voor experimenten.
- `references/tutorial-patterns.md`: structuur en didactische opbouw van zelfstudies.
- `references/notebook-structure.md`: notebook-JSON-indeling en regels voor veilig bewerken.
- `references/quality-checklist.md`: checklist voor de laatste validatie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->