# Fichiers d’exemple de reçus

Quatre fichiers de reçus pré-générés à examiner sans exécuter le notebook.

| Fichier | Description |
|---|---|
| `01_valid_receipt.json` | Un reçu signé valide pour un `lookup_flights` appel d’outil. La vérification renvoie True. |
| `02_tampered_receipt.json` | Le même reçu, avec un champ modifié après la signature. La vérification renvoie False. |
| `03_chain_three_receipts.json` | Une chaîne de trois reçus valides (search, hold, book) avec `previous_receipt_hash` chacun étant lié au précédent. |
| `04_resigned_receipt.json` | Le même reçu falsifié, puis resigné par un attaquant avec sa propre clé publique intégrée. La vérification réussit avec la clé qu’il contient. Elle échoue avec la clé de l’émetteur. |

Les fixtures signent directement les octets canoniques JCS du payload avec Ed25519.
SHA-256 reste utilisé pour les condensats de contenu et les liens de la chaîne de reçus, mais pas comme un
pré-hachage supplémentaire avant la signature.

## Vérification des exemples

Dans `18-signed-receipts.ipynb`, exécutez d’abord Setup et les sections 1 à 3.
La section 3 définit `verify_chain`; les sections 1 et 2 seules ne suffisent pas.
Exécutez ensuite le bloc suivant dans une nouvelle cellule, en définissant le répertoire de travail du notebook
sur `18-securing-ai-agents/code_samples`. Les chemins des fixtures ci-dessous sont relatifs
à ce répertoire.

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

### Vérifier l’exemple sans Jupyter

Depuis la racine du dépôt, installez les dépendances de la leçon et exécutez :

```bash
python -m pip install -r 18-securing-ai-agents/code_samples/requirements.txt
python -m unittest discover -s 18-securing-ai-agents/code_samples -p test_signed_receipts.py -v
```

Ces tests exécutent les exemples Python du notebook et le bloc exact du README
ci-dessus. Ils vérifient également que les vérificateurs rejettent les falsifications et les clés non épinglées. Les tests ignorent la cellule
du notebook, car les dépendances `%pip` sont installées séparément. Ils ne modifient ni le notebook ni les fixtures.
sont installées séparément. Ils ne modifient ni le notebook ni les fixtures.

## Comment ces fichiers ont été générés

Les fixtures utilisent le même chemin d’exécution que le notebook, avec une clé de signature fixe
et des horodatages fixes pour garantir la reproductibilité octet par octet. Pour les régénérer :

```bash
python3 generate_fixtures.py
```

(Le script se trouve à `generate_fixtures.py` dans ce répertoire.)

`../test_signed_receipts.py` vérifie automatiquement tout cela : il exécute le
code du notebook, vérifie ces quatre fixtures avec le notebook
`verify_receipt` et `verify_chain`, et confirme que la régénération des
fixtures produit des octets identiques. Depuis `code_samples`:

```bash
python -m unittest test_signed_receipts
```

## Ce que les étudiants apprennent en examinant le JSON brut

La lecture du format brut des reçus permet de développer une intuition que les cellules du notebook
ne donnent pas toujours. Les étudiants qui parcourent rapidement le JSON remarquent souvent :

1. La signature est une chaîne opaque en base64url, mais tous les autres champs sont du JSON
   lisible. La signature ne chiffre pas le contenu ; elle en atteste.
2. La clé `public_key` est intégrée au reçu, ce qui rend le fichier
   autonome, mais ce n’est pas ce que l’auditeur utilise pour vérifier. Comparez
   `02_tampered_receipt.json` avec `04_resigned_receipt.json`: les deux ont été
   modifiés après la signature, mais le second a été resigné avec la clé de l’attaquant
   lui-même ; il est donc vérifié avec la clé qu’il contient. La clé intégrée
   indique que le fichier est cohérent en interne. Seule une clé obtenue
   ailleurs vous indique qui l’a émis.
3. Modifier un seul caractère de n’importe quel champ en dehors de `signature`, puis
   comparer à nouveau ce fichier avec `02_tampered_receipt.json`rend le
   mécanisme au niveau des octets concret.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->