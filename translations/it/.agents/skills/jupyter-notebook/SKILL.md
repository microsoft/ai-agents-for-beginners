---
name: jupyter-notebook
---
# Skill per Jupyter Notebook

Crea notebook Jupyter puliti e riproducibili per due modalità principali:

- Esperimenti e analisi esplorative
- Tutorial e guide didattiche

Preferisci i modelli inclusi e lo script di supporto per mantenere una struttura coerente e ridurre gli errori JSON.

## Quando usarla
- Crea un nuovo `.ipynb` notebook da zero.
- Converti appunti o script disordinati in un notebook strutturato.
- Riorganizza un notebook esistente per renderlo più riproducibile e facile da consultare.
- Crea esperimenti o tutorial che altre persone possano leggere o eseguire di nuovo.

## Albero decisionale
- Se la richiesta è esplorativa, analitica o basata su ipotesi, scegli `experiment`.
- Se la richiesta è didattica, passo passo o rivolta a un pubblico specifico, scegli `tutorial`.
- Se modifichi un notebook esistente, consideralo una riorganizzazione: preservane l'intento e migliora la struttura.

## Percorso della skill (impostato una volta)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Le skill con ambito utente vengono installate in `$CODEX_HOME/skills` (predefinito: `~/.codex/skills`).

## Flusso di lavoro
1. Definisci chiaramente l'obiettivo.
Individua il tipo di notebook: `experiment` oppure `tutorial`.
Definisci l'obiettivo, il pubblico e cosa significa aver completato il lavoro.

2. Imposta la struttura a partire dal modello.
Usa lo script di supporto per evitare di scrivere manualmente il JSON grezzo del notebook.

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

3. Riempi il notebook con passaggi brevi ed eseguibili.
Dedica ogni cella di codice a un solo passaggio.
Aggiungi brevi celle Markdown che spieghino lo scopo e il risultato atteso.
Evita output voluminosi e caotici quando basta un breve riepilogo.

4. Applica il modello appropriato.
Per gli esperimenti, segui `references/experiment-patterns.md`.
Per i tutorial, segui `references/tutorial-patterns.md`.

5. Modifica in sicurezza i notebook esistenti.
Preserva la struttura del notebook; evita di riordinare le celle, a meno che ciò non migliori il percorso dall'inizio alla fine.
Preferisci modifiche mirate a riscritture complete.
Se devi modificare il JSON grezzo, consulta `references/notebook-structure.md` prima.

6. Convalida il risultato.
Esegui il notebook dall'inizio alla fine, se l'ambiente lo consente.
Se non è possibile eseguirlo, dichiaralo esplicitamente e indica come convalidarlo localmente.
Usa la checklist di controllo finale in `references/quality-checklist.md`.

## Modelli e script di supporto
- I modelli si trovano in `assets/experiment-template.ipynb` e `assets/tutorial-template.ipynb`.
- Lo script di supporto carica un modello, aggiorna la cella del titolo e scrive un notebook.

Percorso dello script:
- `$JUPYTER_NOTEBOOK_CLI` (predefinito dell'installazione: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Convenzioni per file temporanei e output
- Usa `tmp/jupyter-notebook/` per i file intermedi; eliminali al termine.
- Salva gli artefatti finali in `output/jupyter-notebook/` quando lavori in questo repository.
- Usa nomi di file stabili e descrittivi (per esempio, `ablation-temperature.ipynb`).

## Dipendenze (installale solo quando necessario)
Preferisci `uv` per la gestione delle dipendenze.

Pacchetti Python facoltativi per l'esecuzione locale dei notebook:

```bash
uv pip install jupyterlab ipykernel
```

Lo script di scaffolding incluso usa solo la libreria standard di Python e non richiede dipendenze aggiuntive.

## Ambiente
Non sono necessarie variabili d'ambiente.

## Riferimenti
- `references/experiment-patterns.md`: struttura e criteri euristici degli esperimenti.
- `references/tutorial-patterns.md`: struttura dei tutorial e percorso didattico.
- `references/notebook-structure.md`: struttura del JSON dei notebook e regole per modificarlo in sicurezza.
- `references/quality-checklist.md`: checklist di convalida finale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->