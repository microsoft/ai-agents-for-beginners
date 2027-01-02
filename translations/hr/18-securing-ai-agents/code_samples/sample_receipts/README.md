# Primjeri računa

Četiri unaprijed generirane datoteke računa za pregled bez pokretanja bilježnice.

| Datoteka | Opis |
|---|---|
| `01_valid_receipt.json` | Valjan potpisani račun za `lookup_flights` poziv alata. Provjera vraća True. |
| `02_tampered_receipt.json` | Isti račun s jednim poljem izmijenjenim nakon potpisivanja. Provjera vraća False. |
| `03_chain_three_receipts.json` | Lanac od tri valjana računa (pretraživanje, zadržavanje, rezervacija) s `previous_receipt_hash` poveznicom svakog računa na prethodni. |
| `04_resigned_receipt.json` | Isti račun, izmijenjen i zatim ponovno potpisan od napadača, s ugrađenim javnim ključem napadača. Provjera uspijeva s pomoću ključa ugrađenog u njega. Ne uspijeva s pomoću ključa izdavatelja. |

Primjeri izravno potpisuju kanonske JCS bajtove sadržaja s pomoću Ed25519.
SHA-256 i dalje se upotrebljava za sažetke sadržaja i poveznice u lancu računa, a ne kao
dodatno prethodno sažimanje prije potpisivanja.

## Provjera primjera

U `18-signed-receipts.ipynb`, najprije pokrenite Setup i odjeljke od 1 do 3.
Odjeljak 3 definira `verify_chain`; samo odjeljci 1 i 2 nisu dovoljni.
Zatim pokrenite sljedeći blok u novoj ćeliji, uz radni direktorij bilježnice
postavljen na `18-securing-ai-agents/code_samples`. Putanje do primjera u nastavku relativne su
u odnosu na taj direktorij.

```python
import json
from pathlib import Path

fixture_dir = Path("sample_receipts")

# The issuer's key, pinned here rather than read from any receipt. In a real
# deployment it comes from the issuer's JWK Set or a pinned config value.
# This is the public half of the fixed signing key in generate_fixtures.py.
ISSUER_KEY = "11qYAYKxCrfVS_7TyWQHOg7hcvPapiMlrwIaaPcHURo"

valid = json.loads((fixture_dir / "01_valid_receipt.json").read_text(encoding="utf-8"))
print(f"Valid receipt: {verify_receipt(valid, ISSUER_KEY)}")        # True

tampered = json.loads((fixture_dir / "02_tampered_receipt.json").read_text(encoding="utf-8"))
print(f"Tampered receipt: {verify_receipt(tampered, ISSUER_KEY)}")  # False

chain = json.loads((fixture_dir / "03_chain_three_receipts.json").read_text(encoding="utf-8"))
for r in verify_chain(chain, ISSUER_KEY):
    print(f"  Receipt {r['index']} ({r['tool']}): {'VALID' if r['overall_valid'] else 'INVALID'}")

# The forgery. Verified against the key it carries, it passes. Against the
# issuer's key, it fails. Only the second question is worth asking.
forged = json.loads((fixture_dir / "04_resigned_receipt.json").read_text(encoding="utf-8"))
print(f"Forged, checked against its own key: "
      f"{verify_receipt(forged, forged['signature']['public_key'])}")  # True
print(f"Forged, checked against issuer key:  "
      f"{verify_receipt(forged, ISSUER_KEY)}")                        # False
```

### Provjera primjera bez Jupytera

U korijenu repozitorija instalirajte ovisnosti lekcije i pokrenite:

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ovi testovi izvršavaju Python primjere iz bilježnice i točan gornji blok README-a.
Provjeravaju i odbacuju li verifikatori izmjene i nepovezane ključeve.
Testovi preskaču ćeliju za `%pip` postavljanje jer se ovisnosti instaliraju zasebno.
Ne mijenjaju bilježnicu ni primjere.

## Kako su generirani

Primjeri koriste isti put izvođenja koda kao bilježnica, s jednim fiksnim ključem
za potpisivanje i fiksnim vremenskim oznakama radi reprodukcije identičnih bajtova. Za ponovnu generaciju:

```bash
python3 generate_fixtures.py
```

(Skripta se nalazi na putanji `generate_fixtures.py` u ovom direktoriju.)

`../test_signed_receipts.py` automatski provjerava sve ovo: izvršava kôd iz
bilježnice, provjerava ova četiri primjera s pomoću
`verify_receipt` i `verify_chain`te potvrđuje da ponovna generacija
primjera daje identične bajtove. Iz `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Što učenici mogu naučiti pregledavanjem sirovog JSON-a

Čitanje sirovog formata računa stvara intuiciju koju ćelije u bilježnici
ne pružaju uvijek. Učenici koji prelete JSON često primijete sljedeće:

1. Potpis je neproziran niz u formatu base64url, ali sva su ostala polja običan
   čitljiv JSON. Potpis ne šifrira sadržaj, već potvrđuje njegovu vjerodostojnost.
2. Polje `public_key` ugrađeno je u račun, zbog čega je datoteka
   samostalna, ali nije ono s čime revizor provjerava račun. Usporedite
   `02_tampered_receipt.json` s `04_resigned_receipt.json`: oba su izmijenjena
   nakon potpisivanja, ali drugi je ponovno potpisan vlastitim ključem napadača,
   pa provjera uspijeva s pomoću ključa koji sadrži. Ugrađeni ključ
   kazuje vam da je datoteka interno dosljedna. Samo ključ pribavljen
   iz drugog izvora govori vam tko ju je izdao.
3. Promjena jednog znaka u bilo kojem polju izvan `signature`, a zatim
   ponovna usporedba ove datoteke s `02_tampered_receipt.json`čini
   mehanizam na razini bajtova konkretnim.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->