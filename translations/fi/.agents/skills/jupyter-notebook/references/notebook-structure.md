# Muistikirjan rakenne

Jupyter-muistikirjat ovat JSON-asiakirjoja, joilla on tämä yleisrakenne:

- `nbformat` ja `nbformat_minor`
- `metadata`
- `cells` (luettelo Markdown- ja koodisoluista)

Kun muokkaat `.ipynb` tiedostoja ohjelmallisesti:

- Säilytä `nbformat` ja `nbformat_minor` mallista.
- Pidä `cells` järjestettynä luettelona; älä muuta järjestystä, ellei se ole tarkoituksellista.
- Aseta koodisolujen `execution_count` arvoksi `null` kun arvoa ei tunneta.
- Aseta koodisolujen `outputs` tyhjäksi luetteloksi, kun luot pohjarunkoa.
- Säilytä Markdown-solujen `cell_type="markdown"` ja `metadata={}`.

Suosi pohjarungon luomista mukana toimitetuista malleista tai `new_notebook.py` (esimerkiksi `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`) sen sijaan, että kirjoittaisit muistikirjan raakaa JSONia käsin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->