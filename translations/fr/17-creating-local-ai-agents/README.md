# Création d'Agents IA Locaux avec Microsoft Foundry Local et Qwen

![Création d'Agents IA Locaux](../../../translated_images/fr/lesson-17-thumbnail.f86434c595a408fc.webp)

La leçon précédente a déployé les agents *dans* le cloud. Celle-ci les ramène *sur* une seule machine. À la fin, vous aurez un assistant d’ingénierie fonctionnel qui raisonne, appelle des outils, lit vos fichiers et recherche dans votre documentation — **sans une seule requête d’inférence dans le cloud.**

Pourquoi vouloir cela ? Trois raisons qui reviennent constamment dans le travail d’ingénierie réel :

- **Vie privée.** Le code et les documents ne quittent jamais la machine. Aucun prompt, aucun extrait, aucune donnée client ne traverse la frontière réseau.
- **Coût.** L’inférence locale n’a pas de facture par token. Vous pouvez itérer toute la journée pour le prix de l’électricité.
- **Hors ligne.** En avion, dans une installation sécurisée, ou pendant une panne, l’agent fonctionne toujours.

Le compromis est que vous échanger un modèle de pointe dans le cloud contre un **Petit Modèle de Langage (SLM)** fonctionnant sur votre CPU, GPU ou NPU. Cette leçon explique comment construire des agents qui sont *bons* dans cette contrainte plutôt que de faire comme si elle n’existait pas.

## Introduction

Cette leçon couvre :

- **Petits Modèles de Langage (SLMs)** — ce qu’ils sont, où ils excellent et où ils sont limités.
- **Microsoft Foundry Local** — un runtime qui télécharge et sert les modèles localement via une **API compatible OpenAI**.
- **Modèles à appels de fonctions Qwen** — des SLM qui produisent fiablement des appels d’outils, ce qui rend possibles les agents locaux (pas seulement le chat local).
- **Outils locaux, RAG local et MCP local** — pour donner des capacités à l’agent sans cloud.
- **Patrons hybrides** — quand garder local et quand utiliser le cloud.

## Objectifs d’apprentissage

Après cette leçon, vous saurez :

- Expliquer les compromis des SLMs et choisir des cas d’usage appropriés pour agents locaux.
- Servir un modèle Qwen localement avec Foundry Local et s’y connecter via l’endpoint compatible OpenAI.
- Construire un agent à appels d’outils fonctionnant entièrement sur votre poste de travail.
- Ajouter un RAG local sur vos propres documents en utilisant une base vectorielle locale (Chroma).
- Connecter l’agent à un serveur MCP local et raisonner sur des designs hybrides local/cloud.

## Prérequis

Cette leçon suppose que vous avez terminé les leçons précédentes et que vous êtes à l’aise avec :

- [Utilisation d’outils](../04-tool-use/README.md) (Leçon 4) et [Agentic RAG](../05-agentic-rag/README.md) (Leçon 5).
- [Protocoles agentiques / MCP](../11-agentic-protocols/README.md) (Leçon 11).
- Le [Framework Agent Microsoft](../14-microsoft-agent-framework/README.md) (Leçon 14).

Vous aurez aussi besoin de :

- Un poste de travail développeur. **8 Go de RAM est un minimum réaliste** ; 16 Go+ est confortable. Un GPU ou NPU aide mais n’est pas obligatoire.
- **Microsoft Foundry Local** installé (voir la section d’installation ci-dessous).
- Python 3.12+ et les paquets du dépôt [`requirements.txt`](../../../requirements.txt), plus `foundry-local-sdk` (2.x), `openai` et `chromadb` pour cette leçon.

## Petits Modèles de Langage : L’outil adapté au travail local

Un modèle de pointe dans le cloud a des centaines de milliards de paramètres et un centre de données derrière lui. Un SLM a quelques milliards de paramètres et doit tenir dans la RAM de votre ordinateur portable. Cette différence fixe des attentes claires.

**Les SLMs sont bons pour :**

- Des tâches structurées et bornées — classification, extraction, résumé d’un document connu.
- **Appels d’outils** — décider quelle fonction appeler et avec quels arguments.
- Itérations rapides, peu coûteuses et privées sur vos propres données.

**Les SLMs sont moins bons pour :**

- Le raisonnement ouvert et multi-étapes sur un large contexte.
- Connaissances générales étendues (ils ont vu moins et oublient plus).

La stratégie gagnante pour les agents locaux est donc : **laissez le SLM orchestrer, et laissez les outils faire le gros du travail.** Le modèle n’a pas besoin de *connaître* votre base de code — il doit savoir quand appeler `read_file` et `search_docs`. Cela joue directement sur les points forts d’un SLM.

```mermaid
flowchart LR
    U[Developer] --> A[Local SLM Agent]
    A -->|decides which tool| T1[read_file]
    A -->|decides which tool| T2[search_docs RAG]
    A -->|decides which tool| T3[analyze_code]
    T1 --> A
    T2 --> A
    T3 --> A
    A --> R[Answer, fully on-device]
```

## Microsoft Foundry Local

**Microsoft Foundry Local** est un runtime léger qui télécharge, gère et sert des modèles entièrement sur votre machine. Sa caractéristique la plus importante pour nous est qu’il expose un **endpoint HTTP compatible OpenAI** — ce qui signifie que le SDK OpenAI et le client OpenAI du Framework Agent Microsoft fonctionnent avec seulement un changement de `base_url`. Tout ce que vous avez appris sur la construction d’agents se transfère directement ; seul l’endpoint passe du cloud à `localhost`.

Foundry Local choisit aussi automatiquement la meilleure version d’un modèle pour votre matériel — une version CPU, une version CUDA/GPU, ou une version NPU — vous n’avez pas besoin d’optimiser manuellement par machine.

### Installation

Installez Foundry Local (voir la [documentation](https://learn.microsoft.com/azure/ai-foundry/foundry-local/) pour votre OS), puis vérifiez qu’il fonctionne :

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Une fois le service lancé, vous disposez d’un endpoint local compatible OpenAI (typiquement `http://localhost:PORT/v1`). Le notebook utilise `foundry-local-sdk` pour télécharger et charger le modèle et pour démarrer l’endpoint lui-même, puis lit l’URL depuis le SDK, donc vous n’avez pas besoin de coder en dur le port.

## Appels de fonction Qwen : Pourquoi c’est important

Un agent n’est agent que s’il peut appeler des outils. Beaucoup de SLMs peuvent chatter mais produisent des appels d’outils peu fiables et mal formés. Les modèles **Qwen** sont entraînés pour les appels de fonction et émettent systématiquement des structures d’appels d’outils bien formées — c’est ce qui transforme un modèle de chat local en un *agent* local.

Le flux est la boucle d’appel d’outils standard que vous connaissez déjà, simplement exécutée sur l’appareil :

```mermaid
sequenceDiagram
    participant U as User
    participant A as Qwen Agent (local)
    participant T as Local Tool
    U->>A: "What does auth.py do?"
    A->>A: Decide: call read_file
    A->>T: read_file("auth.py")
    T-->>A: file contents
    A->>A: Reason over contents
    A-->>U: Explanation
```

## RAG local

La recherche dans la documentation est là où les agents locaux trouvent leur utilité. Plutôt que d’espérer que le SLM ait mémorisé la doc de votre framework, vous intégrez cette doc dans une **base vectorielle locale** et laissez l’agent récupérer les morceaux pertinents à la demande.

Nous utilisons **Chroma**, un magasin vectoriel embarqué qui fonctionne en processus sans serveur à gérer. La chaîne est entièrement locale : modèle d’intégration local → vecteurs locaux → récupération locale → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

C’est le même patron Agentic RAG que dans la Leçon 5 — la seule différence est que tous les composants tournent sur votre machine.

## Serveurs MCP locaux

[MCP](../11-agentic-protocols/README.md) est un transport, pas un service cloud. Un serveur MCP peut s’exécuter comme un processus local sur `stdio`, exposant des outils à votre agent via le protocole standard. Cela vous permet de réutiliser l’écosystème croissant des serveurs MCP — accès au système de fichiers, opérations git, requêtes sur bases de données — entièrement hors ligne.

La posture de sécurité est différente du cloud, mais pas absente : un serveur MCP local tourne toujours avec les permissions de votre utilisateur, donc limitez ce qu’il peut toucher (un répertoire de projet, pas tout votre dossier personnel) et traitez ses sorties comme des entrées à valider.

## Patrons hybrides cloud-et-local

Local-first ne signifie pas local-seulement. Les systèmes matures redirigent selon la sensibilité et la difficulté :

| Situation | Où ça tourne |
| --- | --- |
| Code / données sensibles, ou hors ligne | **SLM local** |
| Tâche simple, bornée | **SLM local** (à moindre coût, rapide) |
| Raisonnement multi-étapes complexe sur données non sensibles | **Modèle cloud** |
| Tout, en cas de panne | **SLM local** (dégradation élégante) |

Cela reflète l’idée de **routage de modèle** de la Leçon 16 — sauf que l’un des "modèles" est maintenant votre propre machine. Un design robuste bascule sur local quand le cloud est indisponible, ainsi l’agent décline en qualité plutôt que de planter complètement.

```mermaid
flowchart LR
    Q[Request] --> S{Sensitive or offline?}
    S -->|yes| L[Local SLM]
    S -->|no| C{Needs deep reasoning?}
    C -->|no| L
    C -->|yes| Cloud[Cloud model]
    L --> Out[Response]
    Cloud --> Out
```

## Laboratoire pratique : Un assistant d’ingénierie local

Ouvrez [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) et suivez-le. Vous construirez un **assistant d’ingénierie local** qui tourne entièrement sur votre poste de travail et peut :

1. **Appeler des outils** — via les appels de fonction Qwen à travers Foundry Local.
2. **Effectuer des opérations locales sur fichiers** — lister et lire des fichiers dans un répertoire de projet.
3. **Analyser le code** — fournir des métriques basiques sur un fichier source.
4. **Chercher dans la documentation** — RAG local sur un dossier de doc avec Chroma.
5. **Utiliser MCP** — se connecter à un serveur MCP local (avec un contournement élégant s’il n’est pas configuré).

Aucun appel d’inférence cloud n’est utilisé à aucun moment.

### Parcours guidé

L’assistant se connecte à Foundry Local via l’endpoint compatible OpenAI, ainsi le code de l’agent ressemble presque à celui des leçons cloud — seul le client change :

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from openai import OpenAI

# Initialise the SDK, then download (first run only) and load the model from the catalog.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()

# Start the built-in OpenAI-compatible web service and point the OpenAI SDK at it.
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # api_key is a local placeholder
```

Les outils sont de simples fonctions Python limitées à un répertoire projet :

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Notez la vérification sandbox — même localement, un outil pouvant lire des chemins arbitraires est une faille. Le notebook garde chaque outil limité à une racine unique de projet.

## Vérification des connaissances

Testez votre compréhension avant de passer à l’exercice.

**1. Donnez deux raisons concrètes pour exécuter un agent localement plutôt que dans le cloud.**

<details>
<summary>Réponse</summary>

N’importe lesquelles de ces raisons : **vie privée** (le code et les données ne quittent pas la machine), **coût** (pas de facture par token pour l’inférence), et **fonctionne hors ligne** (fonctionne sans réseau — en avion, en installation sécurisée, ou lors d’une panne). Des contraintes réglementaires/compliance interdisant d’envoyer les données hors de l’appareil motivent souvent la raison de vie privée.
</details>

**2. Quelle est la division recommandée du travail entre un SLM et ses outils dans un agent local, et pourquoi ?**

<details>
<summary>Réponse</summary>

Laissez le SLM **orchestrer** (décider quel outil appeler et avec quels arguments) et laissez les **outils faire le gros du travail** (lire des fichiers, récupérer la doc, calculer des résultats). Les SLMs excellent dans les décisions bornées comme le choix d’outil mais sont plus faibles en connaissance large et raisonnements multi-étapes, donc s’appuyer sur les outils tire parti de leurs forces.
</details>

**3. Qu’est-ce qui permet de réutiliser le code agent cloud avec Foundry Local ?**

<details>
<summary>Réponse</summary>

Foundry Local expose un **endpoint HTTP compatible OpenAI**. Le SDK OpenAI et le client OpenAI du Framework Agent fonctionnent avec lui en changeant seulement le `base_url` (en utilisant une clé API fictive locale). Tout le reste du code agent reste identique.
</details>

**4. Pourquoi utilisons-nous spécifiquement un modèle d’appels de fonction Qwen plutôt qu’un SLM quelconque ?**

<details>
<summary>Réponse</summary>

Parce qu’un agent doit produire des **appels d’outils fiables et bien formés**. Beaucoup de SLMs peuvent chatter mais émettent des structures d’appels d’outils mal formées ou inconsistantes. Les modèles Qwen sont entraînés pour les appels de fonction et produisent des appels cohérents, ce qui transforme un modèle de chat local en agent local fonctionnel.
</details>

**5. Dans la chaîne de RAG locale, quels composants tournent sur la machine ?**

<details>
<summary>Réponse</summary>

Tous : le modèle d’intégration, la base vectorielle (Chroma, sur disque), l’étape de récupération, et le SLM. Les documents sont intégrés localement, stockés localement, récupérés localement, et traités par un modèle local — aucun composant ne touche au cloud.
</details>

**6. Un serveur MCP local tourne sur votre machine. Cela le rend-il automatiquement sûr ? Quelle précaution devez-vous encore prendre ?**

<details>
<summary>Réponse</summary>

Non. Un serveur MCP local tourne avec les permissions de votre utilisateur, il peut donc toucher tout ce à quoi vous avez accès. Limitez-le à ce dont il a besoin (par exemple, un seul répertoire projet plutôt que tout votre dossier personnel) et considérez ses sorties comme des entrées à valider avant traitement.
</details>

**7. Décrivez une règle de routage hybride sensée incluant un modèle local.**

<details>
<summary>Réponse</summary>

Orientez les requêtes sensibles ou hors ligne vers le SLM local ; orientez les tâches simples bornées vers le SLM local pour la rapidité et le coût ; orientez les raisonnements multi-étapes complexes sur données non sensibles vers un modèle cloud ; et basculez vers le SLM local si le cloud est indisponible afin que l’agent décline doucement au lieu de planter. C’est le routage de modèle (Leçon 16) avec la machine locale comme l’un des modèles.
</details>

**8. Quelle est une valeur réaliste de RAM minimale pour faire tourner l’agent local de cette leçon, et que vous apporte plus de RAM ?**

<details>
<summary>Réponse</summary>

Environ **8 Go** est un minimum réaliste ; 16 Go+ est confortable. Plus de RAM vous permet d’exécuter des modèles plus grands et plus capables et de conserver plus de contexte en mémoire. Un GPU ou NPU accélère l’inférence mais n’est pas indispensable — Foundry Local sélectionne une version CPU quand aucun accélérateur n’est disponible.
</details>

## Exercice

Étendez l’assistant d’ingénierie local en un **relecteur de documentation local** pour un petit projet de votre choix (utilisez un des dossiers de leçon de ce dépôt si vous le souhaitez).

Votre soumission doit :

1. **Indexer un dossier réel de docs/code** dans Chroma (au moins cinq fichiers).
2. **Ajoutez un outil `find_todos`** qui analyse le projet à la recherche de commentaires `TODO`/`FIXME` et les retourne avec le fichier et le numéro de ligne — en conservant la même vérification de sandbox que `read_file`.
3. **Posez trois questions à l'agent** qui l'obligent à combiner des outils : une question pure RAG, une qui nécessite de lire un fichier spécifique, et une qui nécessite de trouver les TODO.
4. **Mesurez-le** : chronométrez chacune des trois réponses et notez-les dans une cellule markdown. Commentez si la latence est acceptable pour votre flux de travail prévu.

Ensuite, rédigez un court paragraphe sur **ce que vous déplaceriez vers le cloud et ce que vous garderiez localement** pour ce réviseur, et pourquoi. Vous êtes évalué sur le fait que les composants locaux soient correctement connectés ensemble et si votre raisonnement hybride est solide — pas sur la qualité du modèle.

## Résumé

Dans cette leçon, vous avez construit un agent qui fonctionne entièrement sur votre propre machine :

- Les **SLMs** échangent la portée contre la confidentialité, le coût et le fonctionnement hors ligne — et excellent lorsqu'ils **orchestrent des outils** plutôt que de porter toutes les connaissances eux-mêmes.
- **Foundry Local** sert des modèles sur l'appareil derrière un **point de terminaison compatible OpenAI**, donc votre code d'agent cloud se transfert avec un changement d'une ligne.
- Les **modèles d'appel de fonction Qwen** permettent un appel fiable d'outils locaux — et donc des *agents* locaux.
- **Local RAG** (Chroma) et **MCP local** donnent à l'agent des capacités sans quitter la machine.
- Les **modes hybrides** vous permettent de router par sensibilité et difficulté, avec le local comme repli élégant.

Cela complète l'arc de déploiement : la Leçon 16 a fait monter en puissance les agents dans Microsoft Foundry, et cette leçon les a réduits à un seul poste de travail. La leçon suivante porte sur la sécurisation des agents déployés.

## Ressources supplémentaires

- <a href="https://learn.microsoft.com/azure/ai-foundry/foundry-local/" target="_blank">Documentation Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/ai-foundry/what-is-azure-ai-foundry" target="_blank">Documentation Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentation de l’appel de fonction Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Modèle de protocole de contexte (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Base de données vectorielle Chroma</a>

## Leçon précédente

[Déployer des agents évolutifs](../16-deploying-scalable-agents/README.md)

## Prochaine leçon

[Sécuriser les agents IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->