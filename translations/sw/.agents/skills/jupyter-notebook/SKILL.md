---
name: jupyter-notebook
---
# Ujuzi wa Jupyter Notebook

Unda madaftari safi ya Jupyter yanayoweza kurudiwa kwa madhumuni mawili makuu:

- Majaribio na uchanganuzi wa uchunguzi
- Mafunzo na maelekezo ya kufundishia

Pendelea kutumia violezo vilivyojumuishwa na hati saidizi ili kuweka muundo thabiti na kupunguza makosa ya JSON.

## Wakati wa kutumia
- Unda `.ipynb` daftari jipya kuanzia mwanzo.
- Geuza madokezo au hati ghafi kuwa daftari lenye muundo.
- Panga upya daftari lililopo ili liweze kurudiwa kwa urahisi na kusomeka kwa haraka.
- Unda majaribio au mafunzo ambayo watu wengine watasoma au kuyaendesha tena.

## Mti wa maamuzi
- Ikiwa ombi linahusu uchunguzi, uchanganuzi au dhana, chagua `experiment`.
- Ikiwa ombi ni la kufundisha, linafuata hatua kwa hatua au limekusudiwa hadhira maalum, chagua `tutorial`.
- Ukihariri daftari lililopo, lichukulie kama kazi ya kulipanga upya: hifadhi kusudi lake na uboreshe muundo.

## Njia ya ujuzi (weka mara moja)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Ujuzi unaosakinishwa kwa mtumiaji huwekwa chini ya `$CODEX_HOME/skills` (chaguo-msingi: `~/.codex/skills`).

## Mtiririko wa kazi
1. Bainisha kusudi.
Tambua aina ya daftari: `experiment` au `tutorial`.
Bainisha lengo, hadhira na maana ya kukamilika kwa kazi.

2. Anza kwa kutumia kiolezo.
Tumia hati saidizi ili kuepuka kuandika mwenyewe JSON ghafi ya daftari.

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

3. Jaza daftari kwa hatua ndogo zinazoweza kuendeshwa.
Elekeza kila seli ya msimbo kwenye hatua moja.
Ongeza seli fupi za Markdown zinazoeleza kusudi na matokeo yanayotarajiwa.
Epuka matokeo marefu na yenye kelele inapotosha muhtasari mfupi.

4. Tumia muundo unaofaa.
Kwa majaribio, fuata `references/experiment-patterns.md`.
Kwa mafunzo, fuata `references/tutorial-patterns.md`.

5. Hariri kwa usalama unapofanya kazi na madaftari yaliyopo.
Hifadhi muundo wa daftari; epuka kupanga upya seli isipokuwa kuboresha simulizi kuanzia mwanzo hadi mwisho.
Pendelea mabadiliko mahususi badala ya kuandika upya kila kitu.
Ikikulazimu kuhariri JSON ghafi, kagua `references/notebook-structure.md` kwanza.

6. Thibitisha matokeo.
Endesha daftari kuanzia mwanzo hadi mwisho ikiwa mazingira yanaruhusu.
Ikiwa haiwezekani kuliendesha, sema hivyo waziwazi na eleza jinsi ya kulithibitisha kwenye kifaa chako.
Tumia orodha ya ukaguzi ya hatua ya mwisho katika `references/quality-checklist.md`.

## Violezo na hati saidizi
- Violezo vinapatikana katika `assets/experiment-template.ipynb` na `assets/tutorial-template.ipynb`.
- Hati saidizi hupakia kiolezo, husasisha kisanduku cha kichwa na kuhifadhi daftari.

Njia ya hati:
- `$JUPYTER_NOTEBOOK_CLI` (chaguo-msingi iliyosakinishwa: `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Kanuni za faili za muda na matokeo
- Tumia `tmp/jupyter-notebook/` kwa faili za muda; zifute ukimaliza.
- Hifadhi faili za mwisho chini ya `output/jupyter-notebook/` unapofanya kazi katika hifadhi hii ya msimbo.
- Tumia majina ya faili thabiti yanayoeleza yaliyomo (kwa mfano, `ablation-temperature.ipynb`).

## Vitegemezi (sakinisha tu inapohitajika)
Pendelea `uv` kwa usimamizi wa vitegemezi.

Vifurushi vya Python vya hiari kwa ajili ya kuendesha daftari kwenye kifaa chako:

```bash
uv pip install jupyterlab ipykernel
```

Hati ya kuanzisha daftari iliyojumuishwa hutumia maktaba ya kawaida ya Python pekee na haihitaji vitegemezi vya ziada.

## Mazingira
Hakuna vigeu vya mazingira vinavyohitajika.

## Ramani ya marejeo
- `references/experiment-patterns.md`: muundo wa majaribio na mbinu za uchanganuzi.
- `references/tutorial-patterns.md`: muundo wa mafunzo na mtiririko wa ufundishaji.
- `references/notebook-structure.md`: muundo wa JSON ya daftari na kanuni za kuhariri kwa usalama.
- `references/quality-checklist.md`: orodha ya ukaguzi ya uthibitishaji wa mwisho.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->