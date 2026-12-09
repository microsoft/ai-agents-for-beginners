[Regarder la vidéo de la leçon : Sécuriser les agents IA avec des reçus cryptographiques](https://youtu.be/PLACEHOLDER_VIDEO_ID)

> _(La vidéo de la leçon et sa vignette seront ajoutées par l’équipe de contenu Microsoft après la fusion, selon le modèle des leçons 14 / 15.)_

# Sécuriser les agents IA avec des reçus cryptographiques

## Introduction

Cette leçon abordera :

- Pourquoi les pistes d’audit des agents IA sont importantes pour la conformité, le débogage et la confiance.
- Ce qu’est un reçu cryptographique et en quoi il diffère d’une ligne de journal non signée.
- Comment produire en Python pur un reçu signé pour l’appel d’un outil par un agent.
- Comment vérifier un reçu hors ligne et détecter toute falsification.
- Comment chaîner des reçus afin que la suppression ou le réordonnancement de l’un d’eux rompe la chaîne.
- Ce que les reçus prouvent et ce qu’ils ne prouvent explicitement pas.

## Objectifs d’apprentissage

À l’issue de cette leçon, vous saurez comment :

- Repérer les modes de défaillance qui motivent la provenance cryptographique des actions d’un agent.
- Produire un reçu signé avec Ed25519 sur une charge utile JSON canonique.
- Vérifier un reçu de manière indépendante en utilisant uniquement la clé publique du signataire.
- Détecter une falsification en relançant la vérification sur un reçu modifié.
- Créer une séquence de reçus chaînés par hachage et expliquer l’importance de la chaîne.
- Reconnaître la limite entre ce que les reçus prouvent (attribution, intégrité, ordre) et ce qu’ils ne prouvent pas (exactitude de l’action, validité de la politique).

## Le problème : la piste d’audit de votre agent

Imaginez que vous avez déployé un agent IA pour Contoso Travel. L’agent lit les demandes des clients, appelle une API de vols pour rechercher des options et réserve des sièges pour le compte du client. Au dernier trimestre, l’agent a traité 50 000 réservations.

Aujourd’hui, un auditeur se présente. Il pose une question simple : « Montrez-moi ce que votre agent a fait. »

Vous lui remettez vos fichiers journaux. L’auditeur les examine et pose la question plus difficile : « Comment savoir que ces journaux n’ont pas été modifiés ? »

C’est le problème de la piste d’audit. Aujourd’hui, la plupart des déploiements d’agents reposent sur :

- **Journaux de l’application** : écrits par l’agent lui-même, modifiables par toute personne ayant accès au système de fichiers.
- **Services de journalisation cloud** : infalsifiables au niveau de la plateforme, mais uniquement si l’auditeur fait confiance à l’opérateur de la plateforme.
- **Journaux de transactions de base de données** : adaptés aux modifications de base de données, mais pas aux appels d’outils arbitraires.

Aucun de ces éléments ne peut répondre à la question de l’auditeur sans exiger qu’il fasse confiance à quelqu’un (vous, votre fournisseur cloud, votre fournisseur de base de données). Pour un usage interne, cette confiance est souvent acceptable. Pour les charges de travail réglementées (finance, santé, tout ce qui est soumis à la loi européenne sur l’IA), elle ne l’est pas.

Les reçus cryptographiques atténuent ce problème en rendant une déclaration signée vérifiable
de manière indépendante. L’auditeur a toujours besoin d’une raison indépendante pour faire confiance à la clé de signature et
au composant qui a produit la déclaration. Une clé intégrée prouve la cohérence interne,
et non l’identité de l’émetteur ni l’emplacement du contrôle.

## Qu’est-ce qu’un reçu cryptographique ?

Un reçu est un objet JSON qui consigne ce qu’un agent a fait et qui est signé à l’aide d’une signature numérique.

```mermaid
flowchart LR
    A[Agent invokes a tool] --> B[Build receipt payload]
    B --> C[Canonicalize JSON RFC 8785]
    C --> E[Ed25519 sign canonical bytes]
    E --> F[Receipt with signature]
    F --> G[Auditor verifies offline]
    G --> H{Signature valid?}
    H -- yes --> I[Signed statement is intact]
    H -- no --> J[Receipt rejected]
```

Un reçu minimal ressemble à ceci :

```json
{
  "type": "agent.tool_call.v1",
  "agent_id": "contoso-travel-bot",
  "tool_name": "lookup_flights",
  "tool_args_hash": "sha256:a3f9c1...",
  "result_hash": "sha256:7b2e1d...",
  "policy_id": "contoso-travel-policy-v3",
  "timestamp": "2026-04-25T14:30:00Z",
  "sequence": 47,
  "previous_receipt_hash": "sha256:9d4e6a...",
  "signature": {
    "alg": "EdDSA",
    "sig": "c5af83...",
    "public_key": "8f3b2c..."
  }
}
```

Trois propriétés font l’essentiel du travail :

1. **La signature**. Le reçu est signé par la passerelle de l’agent à l’aide d’une clé privée Ed25519. Toute personne possédant la clé publique correspondante peut vérifier la signature hors ligne. Une partie qui s’y fie doit épingler cette clé ou la récupérer depuis un registre fiable, en dehors du reçu. La falsification de tout champ signé invalide la signature.

2. **Encodage canonique**. Avant la signature, le reçu est sérialisé à l’aide du JSON Canonicalization Scheme (JCS, RFC 8785). Cela garantit que deux implémentations produisant le même reçu logique génèrent une sortie identique octet par octet. Sans canonicalisation, différents sérialiseurs JSON produiraient des signatures différentes pour le même contenu.

3. **Chaînage par hachage**. Le champ `previous_receipt_hash` relie chaque reçu à celui qui le précède. La suppression ou le réordonnancement d’un reçu rompt la séquence présentée. La détection d’une troncature ou d’une réécriture contrôlée par le signataire nécessite également une tête de chaîne actuelle épinglée, un point de contrôle attesté de manière indépendante ou un engagement authentifié sur une population fermée.

Ensemble, ces propriétés apportent trois garanties :

- **Attribution à une clé** : cette clé a signé ce contenu. L’identité organisationnelle ou humaine nécessite une association de clé fiable.
- **Intégrité** : le contenu n’a pas changé depuis sa signature.
- **Ordre au sein de la séquence vérifiée** : ce reçu est lié à ce prédécesseur.

## Produire un reçu en Python

Vous n’avez pas besoin d’une bibliothèque spéciale pour produire un reçu. Les primitives cryptographiques sont largement disponibles et la logique tient en quelques dizaines de lignes de Python.

Les exercices pratiques de `code_samples/18-signed-receipts.ipynb` présentent le processus complet. Le fichier `code_samples/18-signed-receipts.execution-receipt.json` sous contrôle de version consigne le hachage exact du notebook, l’environnement Python, le nombre de cellules et les vérifications de la dernière exécution propre, sans modifier les sorties enregistrées de la leçon. En voici le résumé :

```python
import json
import hashlib
import base64
from nacl import signing
from jcs import canonicalize  # RFC 8785 canonical JSON

def b64url_nopad(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode("ascii").rstrip("=")

def sha256_canonical(obj) -> str:
    """SHA-256 of a Python object's JCS-canonical JSON form."""
    return f"sha256:{hashlib.sha256(canonicalize(obj)).hexdigest()}"

# Generate or load a signing key (in production, store in a key vault)
signing_key = signing.SigningKey.generate()
verify_key = signing_key.verify_key
TRUSTED_PUBLIC_KEYS = {b64url_nopad(bytes(verify_key))}  # pinned out of band by the verifier

# Build the receipt payload (no signature yet)
tool_args = {"origin": "SYD", "destination": "LAX"}
tool_result = [{"flight": "QF11", "price": 1850, "stops": 0}]

payload = {
    "type": "agent.tool_call.v1",
    "agent_id": "contoso-travel-bot",
    "tool_name": "lookup_flights",
    "tool_args_hash": sha256_canonical(tool_args),
    "result_hash": sha256_canonical(tool_result),
    "policy_id": "contoso-travel-policy-v3",
    "timestamp": "2026-04-25T14:30:00Z",
    "sequence": 0,
    "previous_receipt_hash": None,
}

# Canonicalize and sign the JCS bytes directly. PureEdDSA hashes internally.
canonical_bytes = canonicalize(payload)
signature_bytes = signing_key.sign(canonical_bytes).signature

# Attach a structured signature object.
receipt = {
    **payload,
    "signature": {
        "alg": "EdDSA",
        "sig": b64url_nopad(signature_bytes),
        "public_key": b64url_nopad(bytes(verify_key)),
    },
}
```

Voilà tout le processus de signature. Les exercices du notebook détaillent chaque étape.

## Vérifier un reçu et détecter les falsifications

La vérification est l’opération inverse :

```python
import base64
import hashlib
from nacl import signing
from nacl.exceptions import CryptoError
from jcs import canonicalize

def b64url_decode(s: str) -> bytes:
    # Strict: Python's decoder skips characters outside the alphabet and also
    # accepts padding, the standard +/ alphabet and non-zero spare bits.
    # Re-encoding and comparing accepts only the one unpadded base64url form.
    padding = "=" * ((4 - len(s) % 4) % 4)
    data = base64.urlsafe_b64decode(s + padding)
    if base64.urlsafe_b64encode(data).decode("ascii").rstrip("=") != s:
        raise ValueError("not canonical unpadded base64url")
    return data

def verify_receipt(receipt: dict, trusted_public_key: str) -> bool:
    # trusted_public_key is the issuer's key, obtained from somewhere other
    # than this receipt. Never use receipt["signature"]["public_key"] here:
    # see "What Receipts Prove (and What They Do Not)" below.
    # Fails closed: anything malformed returns False instead of raising.
    if not isinstance(receipt, dict) or not isinstance(trusted_public_key, str):
        return False
    sig_obj = receipt.get("signature")
    if not isinstance(sig_obj, dict) or sig_obj.get("alg") != "EdDSA":
        return False
    sig_b64 = sig_obj.get("sig")
    if not isinstance(sig_b64, str):
        return False

    try:
        # Reconstruct the payload that was actually signed (everything except signature).
        payload = {k: v for k, v in receipt.items() if k != "signature"}
        canonical_bytes = canonicalize(payload)
        verify_key = signing.VerifyKey(b64url_decode(trusted_public_key))
        verify_key.verify(canonical_bytes, b64url_decode(sig_b64))
        return True
    except (CryptoError, TypeError, ValueError, KeyError, OverflowError):
        return False
    except Exception:
        # An undecodable key or signature, or a payload that cannot be
        # canonicalized: fail closed rather than raise.
        return False
```

Cette fonction prend un reçu et la clé publique de l’émetteur, puis renvoie `True` si la signature est valide et `False` dans le cas contraire, y compris si l’entrée est mal formée. Aucun appel réseau ni service de vérification : dès que vous détenez la clé de l’émetteur, la vérification se fait entièrement en local et hors ligne. Elle nécessite toutefois cette clé, obtenue d’une source autre que le reçu lui-même.

Pour voir la détection des falsifications en action, le notebook présente les étapes suivantes :

1. Produire un reçu valide et confirmer qu’il est vérifié.
2. Modifier un octet du champ `tool_args_hash`.
3. Relancer la vérification et constater son échec.
4. Falsifier à nouveau le reçu, mais cette fois le signer de nouveau avec une clé générée par l’attaquant et intégrer cette clé au reçu.

L’étape 4 mérite qu’on s’y attarde. Ce reçu est cohérent en interne : sa signature est authentique pour son contenu et pour la clé qu’il contient, et il est donc vérifié avec la clé qu’il contient. Il échoue uniquement lorsqu’il est vérifié avec la véritable clé de l’émetteur. Les étapes 2 et 3 détectent un attaquant qui n’a pas pris la peine de signer à nouveau ; l’étape 4 détecte celui qui l’a fait.

Voilà la démonstration pratique que les reçus permettent de détecter les falsifications : toute modification d’un champ signé rompt la signature, à condition de vérifier avec une clé que l’attaquant n’a pas fournie. L’objet `signature` lui-même ne fait pas partie des octets signés, raison pour laquelle la clé utilisée pour la vérification doit provenir d’une source autre que le reçu.

## Chaîner des reçus pour les agents à plusieurs étapes

Un reçu signé protège une action. Une chaîne de reçus protège une séquence.

```mermaid
flowchart LR
    R0[Receipt 0<br/>genesis] --> R1[Receipt 1]
    R1 --> R2[Receipt 2]
    R2 --> R3[Receipt 3]
    R1 -. previous_receipt_hash .-> R0
    R2 -. previous_receipt_hash .-> R1
    R3 -. previous_receipt_hash .-> R2
```

Chaque reçu consigne le hachage du reçu précédent. Pour supprimer discrètement le reçu 2, un attaquant devrait soit :

- Modifier le champ `previous_receipt_hash` du reçu 3 (ce qui rompt la signature du reçu 3), OU
- Forger une nouvelle signature sur un reçu 3 modifié (ce qui nécessite la clé privée de l’agent).

Si la clé privée se trouve dans un coffre-fort matériel de clés et que les vérificateurs contrôlent chaque reçu avec la clé publique de l’émetteur, obtenue indépendamment (un jeu JWK publié ou une valeur de configuration épinglée), aucune de ces attaques n’est réalisable sans être détectée. Publier la clé dans chaque reçu ne suffit pas : un attaquant peut signer à nouveau avec sa propre clé et intégrer celle-ci à la place, comme le montre le fixture `04_resigned_receipt.json`.

Le notebook présente les étapes suivantes :

1. Créer une chaîne de trois reçus.
2. Vérifier que le champ `previous_receipt_hash` de chaque reçu correspond au hachage réel du reçu précédent.
3. Falsifier un reçu au milieu de la chaîne et constater que celle-ci se rompt précisément à cet endroit.

C’est ainsi que vous produisez une piste d’audit qu’un auditeur externe peut vérifier avec ses
propres clés d’émetteur épinglées et points de contrôle de chaîne, sans faire confiance à votre magasin de journaux modifiable.

## Ce que les reçus prouvent (et ne prouvent pas)

C’est la section la plus importante de cette leçon. Les reçus sont puissants, mais leur portée est limitée.

**Les reçus prouvent trois choses :**

1. **Attribution** : une clé précise a signé une charge utile précise.
2. **Intégrité** : la charge utile n’a pas changé depuis sa signature.
3. **Ordre au sein d’une séquence présentée et vérifiée** : ce reçu est lié à ce prédécesseur.

**Les reçus NE prouvent PAS :**

1. **Exactitude** : que l’action de l’agent était la bonne. Un reçu peut être signé aussi facilement pour une mauvaise réponse que pour une bonne.
2. **Conformité à la politique** : que la politique référencée dans `policy_id` a effectivement été évaluée, ou qu’elle aurait autorisé cette action si elle avait été vérifiée. Le reçu consigne ce qui a été déclaré, et non ce qui a été appliqué.
3. **Identité au-delà de la clé** : le reçu indique « cette clé a signé ce contenu ». Il n’indique pas « cette personne a autorisé cette action ». Associer une clé à une personne ou à une organisation nécessite une infrastructure d’identité distincte (un annuaire, un registre de clés publiques, etc.).
4. **Véracité des entrées** : si l’agent reçoit une invite manipulée et agit en conséquence, le reçu consigne fidèlement l’action. Les reçus interviennent en aval de la validation des entrées ; ils ne la remplacent pas.
5. **Exécution ou effet dans le monde réel** : un reçu après l’appel consigne ce qui, selon l’émetteur, s’est passé. Prouver l’acceptation ou rapprocher un effet externe nécessite des preuves provenant de l’exécuteur réel ou de la frontière du fournisseur.
6. **Exhaustivité** : l’absence d’un reçu peut signifier que l’action a été bloquée, omise, perdue ou non instrumentée. L’absence ne constitue une preuve qu’au sein d’une population fermée authentifiée.
7. **Temps fiable** : un horodatage signé prouve que le signataire a fourni cette valeur, et non que celle-ci était correcte. Un temps fiable nécessite une autorité temporelle distincte ou un point de contrôle attesté.

**La clé figurant dans le reçu n’est pas celle avec laquelle vous le vérifiez.** Cela découle du point 3 ; c’est le cas où cette distinction doit modifier votre code, et pas seulement votre compréhension. Le champ `public_key` de l’exemple ci-dessus permet à l’exemple de se suffire à lui-même. Un vérificateur ne doit jamais lui faire confiance. N’importe qui peut prendre un reçu, le modifier, le signer avec une clé qu’il a générée et intégrer cette clé ; le résultat se vérifie parfaitement par rapport à lui-même. C’est le fixture `04_resigned_receipt.json` dans `sample_receipts/`, et c’est pourquoi `verify_receipt` ci-dessus prend la clé comme argument au lieu de la lire dans le reçu. Obtenez la clé de l’émetteur indépendamment, depuis le jeu JWK de la liste de contrôle de production ci-dessous ou un autre point d’ancrage que vous avez épinglé à l’avance, et effectuez la vérification avec celle-ci. Une signature vérifiée avec une clé reçue dans la même enveloppe prouve uniquement que l’enveloppe est cohérente avec elle-même.

Cette limite est importante pour deux raisons :

- Elle indique à quoi servent les reçus : rendre le comportement des agents auditable et détectable en cas de falsification, même au-delà des frontières organisationnelles.
- Elle indique quelles couches supplémentaires restent nécessaires : la validation des entrées (leçon 6), l’application des politiques (brièvement abordée ci-dessous) et l’infrastructure d’identité (hors du périmètre de cette leçon).

Une erreur courante consiste à croire que « nous avons des reçus » signifie « notre système est gouverné ». Ce n’est pas le cas. Les reçus sont une fondation. La gouvernance est le système que vous construisez par-dessus.

## Lier la signature d’un approbateur à l’action exacte

Le point 3 ci-dessus mérite une section à part : un reçu d’action indique « cette clé a signé ce contenu », jamais « une personne a autorisé cette action ». Pour les actions à haut risque (remboursements, suppressions, virements bancaires), une signature distincte de l’approbateur peut lier l’action exacte. Associer cette clé à une personne et vérifier la présence de cette personne restent des responsabilités distinctes.

Le notebook complémentaire `code_samples/human-authorization-receipts.ipynb` ajoute un second type de reçu, `human.approval.v1`, suivant la même structure d’enveloppe que les reçus de la leçon (une charge utile typée signée par Ed25519 sur ses octets JCS canoniques, l’objet `signature` étant en dehors des octets signés). Une clé d’approbateur signe **l’action canonique complète et son condensat** ; une clé d’agent signe une déclaration contenant **le même condensat d’action** et un `parent_approval_ref`, le `receipt_hash` de l’approbation, selon la même convention que `previous_receipt_hash` dans la chaîne créée ci-dessus. Un seul `verify_chain` parcourt les deux artefacts en utilisant **des registres de clés épinglés distincts** (clés d’approbateur contre clés d’agent) : le chemin de code est partagé, mais jamais les autorités.

Avec précision, voici la propriété obtenue : *la clé d’approbateur épinglée a signé cette action
exacte, puis la clé de l’agent a signé une déclaration contenant le même condensat d’action.*
Cela constitue un élément de preuve utile, mais ne prouve pas à lui seul que l’action a été exécutée. Pour
contrôler l’exécution, l’approbation exacte doit également être réservée et consommée une seule fois à la
frontière de l’exécuteur réel ; les résultats inconnus du fournisseur doivent rester inconnus au lieu d’être
relancés aveuglément. Les fixtures de refus du notebook testent la couche de la chaîne de reçus :

- falsification, confusion de l’adjoint, clés forgées de chaque côté et entrée mal formée ;
- **autorité obsolète** : une signature qui reste valide, mais qui est tout de même refusée parce que la version de la politique a changé, que la clé de l’approbateur a été retirée du registre épinglé ou que l’approbation a expiré avant l’heure de vérification fournie ;
- **substitution de condensat** : un reçu d’action valablement signé qui pointe vers une approbation *réelle* liant une action canonique *différente*.

Chaque échec entraîne un refus avec un motif distinct, afin qu’un auditeur qui lit un refus puisse déterminer si l’autorité est devenue obsolète ou si l’action déclarée a changé. La vérification est en lecture seule et répétable : elle ne consomme pas l’approbation et n’appelle pas de fournisseur. Un exécuteur distinct doit assurer une protection durable et atomique contre les rejeux, ainsi que gérer explicitement les résultats de réussite, d’échec et d’indétermination. Le reçu d’approbation humaine est une composition pédagogique définie par cette leçon, et non un type de reçu défini par `draft-farley-acta-signed-receipts`.

## Références pour la mise en production

Le code Python de cette leçon est volontairement minimal afin que vous puissiez lire chaque ligne et comprendre exactement ce qui se passe. En production, vous avez deux options :

1. **Construire directement à partir des primitives cryptographiques.** Les 50 lignes ci-dessus suffisent pour de nombreux cas d’utilisation. PyNaCl (Ed25519) et le package `jcs` (JSON canonique) sont des bibliothèques bien maintenues et auditées.

2. **Utiliser une bibliothèque de reçus conçue pour la production.** Plusieurs projets open source implémentent le même modèle avec des fonctionnalités supplémentaires (rotation des clés, vérification par lots, distribution de jeux JWK, intégration avec des moteurs de politiques) :
   - Le pipeline de signature utilise les conventions JCS et de portée de signature d’un Internet-Draft indépendant de l’IETF ([`draft-farley-acta-signed-receipts`](https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/), révision 02). Le reçu éducatif à plat de cette leçon diffère de l’enveloppe `{payload, signature}` du brouillon et n’est pas présenté comme une implémentation conforme. Le brouillon publie une suite de tests de conformité partagée ([agent-governance-testvectors](https://github.com/ScopeBlind/agent-governance-testvectors)) pour les implémentations ciblant son format sur le fil.
   - Le Microsoft Agent Governance Toolkit associe les reçus à des décisions de politique fondées sur Cedar ; consultez le tutoriel 33 de ce dépôt pour un exemple de bout en bout.
   - Les packages `protect-mcp` (npm) et `@veritasacta/verify` (npm) fournissent une implémentation basée sur Node de la signature des reçus et de leur vérification hors ligne. Ils sont conçus pour envelopper n’importe quel serveur MCP d’une piste d’audit à preuve d’altération, y compris un flux en attente de cosignature dans lequel une action mise en pause émet un reçu d’approbation lié au condensat de l’action (avec WebAuthn dans le flux de bureau), selon le même modèle de reçu d’approbation que celui du notebook sur l’autorisation humaine ci-dessus.
   - Le SDK Python **[nobulex](https://github.com/arian-gogani/nobulex)** (`pip install nobulex`) fournit le même modèle de signature Ed25519 + JCS en Python avec des intégrations LangChain et CrewAI, notamment des vecteurs de test de validation croisée publiés et une correspondance de conformité apportée par [OWASP PR #2210](https://github.com/OWASP/CheatSheetSeries/pull/2210).
   - **[EMILIA Protocol](https://github.com/emiliaprotocol/emilia-protocol)** fournit une couche complémentaire d’application des actions exactes : reçus d’approbation vérifiables hors ligne, autorité WebAuthn ou à quorum épinglée, utilisation unique à la limite de l’exécuteur et chemin explicite pour les résultats indéterminés. Ses adaptateurs de frameworks traitent un reçu comme une preuve nécessaire, et non comme la preuve qu’un effet externe s’est produit.

Le choix entre créer votre propre solution et utiliser une bibliothèque reflète celui entre écrire votre propre bibliothèque JWT et en utiliser une testée : les deux options sont raisonnables ; la bibliothèque fait gagner du temps et réduit la surface d’audit ; l’approche à partir de zéro vous oblige à comprendre chaque primitive. Cette leçon enseigne l’approche à partir de zéro afin que vous disposiez des bases nécessaires pour choisir l’une ou l’autre option.

## Vérification des connaissances

Testez votre compréhension avant de passer à l’exercice pratique.

**1. Un reçu est signé avec la clé privée Ed25519 de l’agent. L’auditeur ne dispose que de la clé publique. Peut-il vérifier le reçu hors ligne ?**

<details>
<summary>Réponse</summary>

Oui, la vérification cryptographique nécessite uniquement la clé publique et les octets signés. L’
auditeur doit tout de même obtenir et épingler la clé publique acceptée indépendamment du reçu.
Aucun appel réseau n’est nécessaire une fois cette configuration de confiance établie.
</details>

**2. Un attaquant modifie le champ `policy_id` d’un reçu pour prétendre qu’il était régi par une politique plus permissive. La signature portait sur la charge utile originale. Que se passe-t-il pendant la vérification ?**

<details>
<summary>Réponse</summary>

La vérification échoue. La signature a été calculée sur les octets canoniques de la charge utile originale ; la modification d’un champ quelconque de la charge utile change ces octets, ce qui invalide la signature. L’attaquant aurait besoin de la clé privée pour produire une nouvelle signature valide, mais il ne la possède pas.
</details>

**3. Pourquoi le reçu inclut-il un `tool_args_hash` et un `result_hash` plutôt que les arguments et le résultat bruts ?**

<details>
<summary>Réponse</summary>

Pour deux raisons. Premièrement, il peut être nécessaire d’archiver ou de transmettre le reçu dans des environnements où la divulgation du contenu brut (données personnelles, données commerciales) pose problème. Le hachage permet de garder le reçu compact et le contenu privé ; l’auditeur vérifie que le hachage correspond à une copie du contenu réel stockée séparément. Deuxièmement, les hachages ont une taille fixe ; la taille d’un reçu contenant des hachages est limitée, quelle que soit la taille des entrées et des sorties.
</details>

**4. Le champ `previous_receipt_hash` relie chaque reçu à son prédécesseur. Si un attaquant supprime discrètement un reçu au milieu d’une chaîne, qu’est-ce qui devient invalide ?**

<details>
<summary>Réponse</summary>

Tous les reçus qui suivent celui qui a été supprimé. Leurs champs `previous_receipt_hash` ne correspondent plus à la chaîne réelle (car le reçu auquel ils faisaient référence n’existe plus, ou la chaîne pointe maintenant vers un autre prédécesseur). Pour dissimuler la suppression, l’attaquant devrait signer de nouveau tous les reçus ultérieurs, ce qui nécessite la clé privée de l’émetteur. Toute nouvelle signature avec une autre clé échoue lors de la vérification avec la clé de l’émetteur.
</details>

**5. Un reçu est vérifié sans erreur. Cela prouve-t-il que l’action de l’agent était correcte, fondée ou conforme à la politique ?**

<details>
<summary>Réponse</summary>

Non. Avec une clé épinglée et le contexte de la chaîne, un reçu valide prouve l’attribution de la signature,
l’intégrité du contenu et un lien vers le prédécesseur présenté. Il ne prouve PAS que l’
action était correcte ou qu’elle a été exécutée, que la politique a été évaluée, que l’horodatage est
fiable ou que l’ensemble des enregistrements est complet. C’est la limite la plus importante de cette leçon.
</details>

## Exercice pratique

Ouvrez `code_samples/18-signed-receipts.ipynb` et terminez les quatre sections :

1. **Section 1** : Signez votre premier reçu et vérifiez-le.
2. **Section 2** : Modifiez le reçu et observez l’échec de la vérification.
3. **Section 3** : Créez une chaîne de trois reçus et vérifiez son intégrité.
4. **Section 4** : Appliquez le modèle à un agent créé avec Microsoft Agent Framework : enveloppez un appel d’outil dans une signature de reçu, puis vérifiez le reçu indépendamment.

**Défi supplémentaire 1 :** étendez le schéma du reçu en y ajoutant un champ de votre choix (par exemple, un ID de requête pour le suivi), mettez à jour la logique de signature canonique pour l’inclure, et confirmez que le reçu est toujours vérifié correctement après sérialisation et désérialisation. Modifiez ensuite le champ après la signature et confirmez que la vérification échoue. Cela vous oblige à comprendre comment chaque octet de l’encodage canonique contribue à la signature.

**Défi supplémentaire 2 :** calculez le hachage SHA-256 de deux de vos reçus ensemble (en concaténant leurs octets canoniques dans un ordre déterministe) et intégrez le condensat obtenu dans un nouveau champ d’un troisième reçu avant de le signer. Vérifiez que les trois reçus sont toujours vérifiés correctement après sérialisation et désérialisation. Vous venez de construire une preuve d’inclusion en une étape : toute personne disposant du troisième reçu peut prouver que les deux premiers existaient au moment de sa signature, sans avoir à en révéler le contenu. C’est le modèle utilisé à grande échelle par les reçus à divulgation sélective (engagements de Merkle, RFC 6962).

## Conclusion

Les reçus cryptographiques fournissent aux agents d’IA une piste d’audit qui est :

- **Vérifiable indépendamment avec une confiance épinglée** : une partie disposant de clés publiques acceptées et des octets signés peut vérifier sans dépendre d’un service.
- **À preuve d’altération** : toute modification invalide la signature.
- **Portable** : un reçu est un petit fichier JSON ; il peut être archivé, transmis et vérifié partout.
- **Conforme aux normes** : fondé sur Ed25519 (RFC 8032), JCS (RFC 8785) et SHA-256, des primitives largement déployées.

Ils ne remplacent pas la validation des entrées, l’application des politiques, l’admission par l’exécuteur,
les preuves de résultat, les contrôles d’exhaustivité ni l’infrastructure d’identité. Ils constituent une base
pour ces couches. Dans les flux de travail réglementés ou interorganisationnels, les reçus permettent de vérifier indépendamment des déclarations précises
de l’émetteur, selon la configuration de confiance propre à l’auditeur.

Le point le plus important à retenir : les reçus prouvent qu’une clé particulière a signé un contenu
particulier. Un horodatage inclus est une déclaration du signataire, sauf s’il est attesté séparément par une autorité temporelle. Un
reçu ne prouve pas que son contenu était vrai, qu’une action a été exécutée ni que l’
ensemble des enregistrements est complet. Gardez fermement ces distinctions à l’esprit.

## Liste de contrôle pour la production

Lorsque vous serez prêt à passer de cette leçon au déploiement d’agents signant leurs reçus dans un environnement réel :

- [ ] **Retirez la clé de signature de l’ordinateur portable du développeur.** Utilisez Azure Key Vault, AWS KMS ou un module de sécurité matériel. La clé privée qui signe vos reçus ne doit jamais se trouver dans le contrôle de code source ni en texte brut sur les machines applicatives.
- [ ] **Établissez la confiance envers les clés de vérification.** Publiez les clés dans un jeu JWK ou un registre, puis demandez aux parties qui s’y fient d’épingler l’identité de l’émetteur accepté, le jeu de clés et la politique de rotation en dehors des reçus individuels. Une clé intégrée à elle seule n’est pas une ancre de confiance.
- [ ] **Ancrez la chaîne à l’extérieur.** Écrivez périodiquement le hachage de la tête de chaîne la plus récente dans un journal de transparence (Sigstore Rekor, autorité d’horodatage RFC 3161 ou un second système interne) afin qu’une partie externe puisse confirmer que « cette chaîne existait à ce moment-là ».
- [ ] **Stockez les reçus de manière immuable.** Le stockage d’objets en ajout seulement (Azure Storage avec des politiques d’immuabilité, AWS S3 Object Lock) empêche un initié de réécrire l’historique au niveau du stockage.
- [ ] **Déterminez la durée de conservation.** De nombreux régimes de conformité exigent une conservation de plusieurs années. Prévoyez la croissance du volume de reçus (chaque reçu fait environ 500 octets ; un agent effectuant 10 000 appels par jour produit environ 1,8 Go par an).
- [ ] **Documentez ce que les reçus ne couvrent pas.** Les reçus prouvent l’attribution, l’intégrité et l’ordre. Votre guide opérationnel doit énumérer explicitement les contrôles supplémentaires (validation des entrées, application des politiques, limitation du débit, infrastructure d’identité) qui complètent les reçus dans votre dispositif de gouvernance.

### D’autres questions sur la sécurisation des agents d’IA ?

Rejoignez le [Microsoft Foundry Discord](https://aka.ms/ai-agents/discord) pour rencontrer d’autres apprenants, participer aux heures de permanence et obtenir des réponses à vos questions sur les agents d’IA.

## Au-delà de cette leçon

Cette leçon couvre la signature de reçus individuels et les séquences chaînées par hachage. Les mêmes primitives peuvent être combinées pour créer plusieurs modèles plus avancés auxquels vous pourriez être confronté à mesure que votre dispositif de gouvernance évolue :

- **Divulgation sélective.** Lorsque les champs d’un reçu font l’objet d’engagements indépendants (arbre de Merkle de type RFC 6962), vous pouvez révéler des champs précis à des auditeurs précis et prouver que les autres n’ont pas été modifiés sans les divulguer. C’est utile lorsque le même reçu doit satisfaire à la fois à un audit exhaustif (qui exige l’exhaustivité) et à des réglementations de minimisation des données comme le RGPD (qui veulent que l’auditeur voie aussi peu que nécessaire).
- **Révocation de reçus.** Si une clé de signature est compromise, vous avez besoin d’un moyen de marquer comme non fiables tous les reçus signés par cette clé à partir d’un moment donné. Modèles standard : clés de signature à courte durée de vie accompagnées d’une liste de révocation publiée, ou journal de transparence contenant des entrées de révocation.
- **Reçus bilatéraux / à signatures divisées.** Certaines implémentations répartissent la charge utile signée en deux parties, avant exécution (`authorization_*`) et après exécution (`result_*`), avec des signatures indépendantes. C’est utile lorsque la décision d’autorisation et le résultat observé sont produits par des acteurs différents ou à des moments différents. Ce modèle s’ajoute à celui du format de reçu enseigné dans cette leçon.
- **Composition de la charge utile.** Un reçu scelle tous les octets que vous placez dans `result_hash`. Dans le monde réel, les charges utiles sont souvent plus riches que le résultat d’un seul appel d’outil : le raisonnement préalable à la décision (prédiction du modèle, options envisagées, éléments probants et leur exhaustivité, niveau de risque, chaîne de responsabilité, résultat du contrôle) peut entièrement figurer dans la charge utile, scellé par un seul reçu. Cela permet de garder le format du reçu minimal tout en faisant évoluer les schémas de charge utile domaine par domaine.
- **Conformité entre implémentations.** Plusieurs implémentations indépendantes du même format de reçu (Python, TypeScript, Rust, Go) effectuent des vérifications croisées à l’aide de vecteurs de test partagés. Si vous créez votre propre implémentation, sa validation par rapport aux vecteurs publiés confirme sa compatibilité sur le fil.
- **Migration post-quantique.** Ed25519 est largement déployé aujourd’hui, mais n’est pas résistant aux attaques quantiques. Une étiquette `alg` ne constitue pas une migration à elle seule : un profil doit définir l’encodage des clés ML-DSA, les octets signés canoniques, la vérification, la politique des parties qui s’y fient, la résistance à la rétrogradation et la sémantique de transition. Planifiez et testez une transition à double signature par rapport à des vecteurs partagés avant de revendiquer la compatibilité.

## Ressources supplémentaires

- <a href="https://datatracker.ietf.org/doc/draft-farley-acta-signed-receipts/" target="_blank">Internet-Draft de l’IETF : reçus de décision signés pour le contrôle d’accès machine à machine</a>
- <a href="https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview" target="_blank">IA responsable pour Microsoft Foundry</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8032" target="_blank">RFC 8032 : algorithme de signature numérique à courbe d’Edwards (EdDSA)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc8785" target="_blank">RFC 8785 : schéma de canonicalisation JSON (JCS)</a>
- <a href="https://datatracker.ietf.org/doc/html/rfc6962" target="_blank">RFC 6962 : transparence des certificats</a> (construction d’arbre de Merkle utilisée par les reçus à divulgation sélective)
- <a href="https://github.com/microsoft/agent-governance-toolkit/blob/main/docs/tutorials/33-offline-verifiable-receipts.md" target="_blank">Microsoft Agent Governance Toolkit, tutoriel 33 : reçus de décision vérifiables hors ligne</a>
- <a href="https://github.com/ScopeBlind/agent-governance-testvectors" target="_blank">Vecteurs de test de conformité entre implémentations</a> pour le format de reçu utilisé dans cette leçon (Apache-2.0)
- <a href="https://pynacl.readthedocs.io/" target="_blank">Documentation PyNaCl</a> (Ed25519 en Python)

## Leçon précédente

[Créer des agents d’IA locaux](../17-creating-local-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->