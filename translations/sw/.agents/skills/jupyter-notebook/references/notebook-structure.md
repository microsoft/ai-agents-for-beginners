# Muundo wa Notebook

Notebook za Jupyter ni hati za JSON zenye muundo huu wa jumla:

- `nbformat` na `nbformat_minor`
- `metadata`
- `cells` (orodha ya seli za Markdown na za msimbo)

Unapohariri `.ipynb` faili kwa kutumia programu:

- Hifadhi `nbformat` na `nbformat_minor` kutoka kwenye kiolezo.
- Weka `cells` kama orodha yenye mpangilio; usibadilishe mpangilio isipokuwa kwa makusudi.
- Kwa seli za msimbo, weka `execution_count` kuwa `null` ikiwa haijulikani.
- Kwa seli za msimbo, weka `outputs` kuwa orodha tupu unapounda muundo wa awali.
- Kwa seli za Markdown, hifadhi `cell_type="markdown"` na `metadata={}`.

Ni vyema kuunda muundo wa awali kutoka kwenye violezo vilivyounganishwa au `new_notebook.py` (kwa mfano, `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) badala ya kuandika JSON ghafi ya notebook wewe mwenyewe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->