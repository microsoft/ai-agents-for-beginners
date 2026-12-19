# Créer des agents IA locaux avec Microsoft Foundry Local et Qwen

![Créer des agents IA locaux](../../../translated_images/fr/lesson-17-thumbnail.f86434c595a408fc.webp)

La leçon précédente a fait évoluer les agents *vers le cloud* Cette leçon les ramène *sur terre* sur une seule machine. À la fin, vous disposerez d’un assistant d’ingénierie opérationnel qui raisonne, appelle des outils, lit vos fichiers et recherche dans votre documentation — **sans le moindre appel d’inférence dans le cloud.**

Pourquoi en vouloir un ? Trois raisons qui reviennent constamment dans le travail d’ingénierie réel :

- **Confidentialité.** Le code et les documents ne quittent jamais la machine. Aucun prompt, extrait de code ni donnée client ne franchit la frontière du réseau.
- **Coût.** L’inférence locale n’entraîne aucun coût par jeton. Vous pouvez itérer toute la journée pour le prix de l’électricité.
- **Hors ligne.** Dans un avion, un établissement sécurisé ou pendant une panne, l’agent continue de fonctionner.

Le compromis, c’est que vous échangez un modèle cloud de pointe contre un **petit modèle de langage (SLM)** qui s’exécute sur votre CPU, GPU ou NPU. Cette leçon explique comment créer des agents qui sont *performants* dans ces limites, au lieu de prétendre qu’elles n’existent pas.

## Introduction

Cette leçon abordera :

- **Les petits modèles de langage (SLM)** — ce qu’ils sont, leurs points forts et leurs limites.
- **Microsoft Foundry Local** — un environnement d’exécution qui télécharge et héberge des modèles sur l’appareil via une API **compatible avec OpenAI**.
- **Les modèles Qwen avec appels de fonctions** — des SLM qui génèrent des appels d’outils de manière fiable, ce qui rend les *agents* (plus que de simples conversations locales) possibles.
- **Les outils locaux, le RAG local et MCP local** — pour doter l’agent de capacités sans passer par le cloud.
- **Les modèles hybrides** — quand tout garder en local et quand faire appel au cloud.

## Objectifs d’apprentissage

À la fin de cette leçon, vous saurez :

- Expliquer les compromis liés aux SLM et choisir des cas d’utilisation adaptés aux agents locaux.
- Héberger un modèle Qwen localement avec Foundry Local et s’y connecter via le point de terminaison compatible avec OpenAI.
- Créer un agent qui appelle des outils et s’exécute entièrement sur votre poste de travail.
- Ajouter un RAG local sur vos propres documents à l’aide d’une base de données vectorielle locale (Chroma).
- Connecter l’agent à un serveur MCP local et raisonner sur des architectures hybrides mêlant local et/cloud.

## Prérequis

Cette leçon suppose que vous avez suivi les leçons précédentes et que vous maîtrisez :

- [Utilisation d’outils](../04-tool-use/README.md) (Leçon 4) et [RAG agentique](../05-agentic-rag/README.md) (Leçon 5).
- [Protocoles agentiques / MCP](../11-agentic-protocols/README.md) (Leçon 11).
- le [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (Leçon 14).

Vous aurez également besoin de :

- Un poste de travail de développement. **8 Go de RAM constituent un minimum réaliste**; 16 Go ou plus offrent un confort appréciable. Un GPU ou un NPU est utile, mais pas indispensable.
- **Microsoft Foundry Local** installé (consultez la section de configuration ci-dessous).
- Python 3.12 ou version ultérieure et les packages du dépôt [`requirements.txt`](../../../requirements.txt), ainsi que `foundry-local-sdk` (2.x), `openai`, et `chromadb` pour cette leçon.

## Les petits modèles de langage : l’outil adapté au travail local

Un modèle cloud de pointe compte des centaines de milliards de paramètres et s’appuie sur un centre de données. Un SLM compte quelques milliards de paramètres et doit tenir dans la mémoire vive de votre ordinateur portable. Cette différence impose des attentes réalistes.

**Les SLM sont performants pour:**

- les tâches structurées et bien délimitées : classification, extraction, résumé d’un document connu.
- **Les appels d’outils** — déterminer quelle fonction appeler et avec quels arguments.
- L’itération rapide, peu coûteuse et confidentielle sur vos propres données.

**Les SLM sont moins performants pour:**

- le raisonnement ouvert en plusieurs étapes sur de longs contextes.
- Les connaissances générales (ils ont vu moins de choses et en oublient davantage).

La stratégie gagnante pour les agents locaux est donc la suivante : **laisser le SLM orchestrer et laisser les outils faire le gros du travail.** Le modèle n’a pas besoin de *connaître* votre base de code — il doit savoir quand appeler `read_file` et `search_docs`. Cela correspond directement aux points forts d’un SLM.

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

**Microsoft Foundry Local** est un environnement d’exécution léger qui télécharge, gère et héberge des modèles entièrement sur votre machine. Sa caractéristique la plus importante pour nous est qu’il expose un point de terminaison HTTP **compatible avec OpenAI** — ce qui signifie que le SDK OpenAI et le client OpenAI de Microsoft Agent Framework fonctionnent avec lui en ne changeant que le `base_url`. Tout ce que vous avez appris sur la création d’agents s’applique directement ; seul le point de terminaison passe du cloud à `localhost`.

Foundry Local choisit également automatiquement la version du modèle la mieux adaptée à votre matériel — une version CPU, CUDA/pour GPU ou NPU — afin que vous n’ayez pas à optimiser chaque machine manuellement.

### Configuration

Installez Foundry Local (consultez la [documentation](https://learn.microsoft.com/azure/foundry-local/get-started) correspondant à votre système d’exploitation), puis vérifiez qu’il fonctionne :

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Une fois le service démarré, vous disposez d’un point de terminaison local compatible avec OpenAI (généralement `http://localhost:PORT/v1`). Le notebook utilise le `foundry-local-sdk` pour télécharger et charger le modèle, et pour démarrer le point de terminaison lui-même, puis récupère l’URL depuis le SDK. Vous n’avez donc pas à coder le port en dur.

## Appels de fonctions avec Qwen : pourquoi c’est important

Un agent n’en est un que s’il peut appeler des outils. De nombreux SLM savent converser, mais génèrent des appels d’outils peu fiables ou mal formés. **Les modèles** Qwen sont entraînés aux appels de fonctions et émettent régulièrement des structures d’appels d’outils bien formées — c’est précisément ce qui transforme un modèle de conversation local en *agent*.

Le déroulement suit la boucle standard d’appel d’outils que vous connaissez déjà, mais s’exécute sur l’appareil :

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

La recherche dans la documentation est le domaine où les agents locaux font leurs preuves. Au lieu d’espérer que le SLM ait mémorisé la documentation de votre infrastructure, vous intégrez cette documentation dans une **base de données vectorielle locale** et laissez l’agent récupérer les passages pertinents à la demande.

Nous utilisons **Chroma**, un magasin vectoriel intégré qui s’exécute dans le processus, sans serveur à gérer. Le pipeline est entièrement local : modèle d’intégration local → vecteurs locaux → récupération locale → SLM local.

```mermaid
flowchart TB
    D[Your docs / code] --> E[Local embedding model]
    E --> V[(Chroma vector DB - on disk)]
    Q[Agent query] --> QE[Embed query locally]
    QE --> V
    V -->|top-k chunks| A[Qwen agent]
    A --> Ans[Grounded answer]
```

Il s’agit du même modèle de RAG agentique que dans la leçon 5 — la seule différence est que chaque composant s’exécute sur votre machine.

## Serveurs MCP locaux

[MCP](../11-agentic-protocols/README.md) est un protocole de transport, pas un service cloud. Un serveur MCP peut s’exécuter comme processus local sur `stdio`, et exposer des outils à votre agent via le protocole standard. Vous pouvez ainsi réutiliser l’écosystème croissant de serveurs MCP — accès au système de fichiers, opérations Git, requêtes de base de données — entièrement hors ligne.

La posture de sécurité diffère de celle du cloud, mais elle n’est pas inexistante : un serveur MCP local s’exécute toujours avec les autorisations de votre utilisateur. Limitez donc son accès à (un répertoire de projet, et non à l’ensemble de votre dossier personnel) et traitez ses sorties comme des données à valider.

## Modèles hybrides cloud et local

Privilégier le local ne signifie pas se limiter au local. Les systèmes matures acheminent les requêtes selon leur sensibilité et leur difficulté :

| Situation | Lieu d’exécution |
| --- | --- |
| Code sensible / données ou absence de connexion | **SLM local** |
| Tâche simple et bien délimitée | **SLM local** (économique et rapide) |
| Raisonnement complexe en plusieurs étapes sur des données non sensibles | **Modèle cloud** |
| Tout, pendant une panne | **SLM local** (dégradation progressive) |

Cela reprend l’idée du **routage des modèles** de la leçon 16 — sauf que l’un des « modèles » est désormais votre propre machine. Une architecture robuste bascule vers le local lorsque le cloud est indisponible, de sorte que la qualité de l’agent diminue au lieu de provoquer un échec complet.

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

## Atelier pratique : un assistant d’ingénierie local

Ouvrez [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) et suivez les étapes. Vous allez créer un **assistant d’ingénierie local** qui s’exécute entièrement sur votre poste de travail et qui peut :

1. **Appeler des outils** — grâce aux appels de fonctions de Qwen via Foundry Local.
2. **Effectuer des opérations locales sur les fichiers** — répertorier et lire les fichiers d’un répertoire de projet.
3. **Analyser du code** — produire des mesures de base pour un fichier source.
4. **Rechercher dans la documentation** — effectuer un RAG local sur un dossier de documentation avec Chroma.
5. **Utiliser MCP** — se connecter à un serveur MCP local (avec un contournement sans erreur si aucun n’est configuré).

Aucune inférence dans le cloud n’est utilisée à aucun moment.

### Guide pas à pas

L’assistant se connecte à Foundry Local via le point de terminaison compatible avec OpenAI. Le code de l’agent est donc presque identique à celui des leçons sur le cloud — seul le client change :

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

Les outils sont de simples fonctions Python dont l’accès est limité à un répertoire de projet :

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Remarquez la vérification du bac à sable : même en local, un outil qui lit des chemins arbitraires constitue un risque. Le notebook limite chaque outil à une seule racine de projet.

## Vérification des connaissances

Vérifiez votre compréhension avant de passer au devoir.

**1. Donnez deux raisons concrètes d’exécuter un agent en local plutôt que dans le cloud.**

<details>
<summary>Réponse</summary>

Deux raisons parmi les suivantes : **confidentialité** (le code et les données ne quittent jamais la machine), **coût** (aucun coût d’inférence par jeton)et **fonctionnement hors ligne** (fonctionne sans réseau — dans un avion, un établissement sécurisé ou pendant une panne). Les exigences réglementaires/qui interdisent l’envoi de données hors de l’appareil constituent une raison courante liée à la confidentialité.
</details>

**2. Quelle répartition des tâches recommande-t-on entre un SLM et ses outils dans un agent local, et pourquoi?**

<details>
<summary>Réponse</summary>

Laisser le SLM **orchestrer** (déterminer quel outil appeler et avec quels arguments) et laisser les **outils faire le gros du travail** (lire des fichiers, récupérer des documents, calculer des résultats). Les SLM sont performants pour les décisions bien délimitées, comme la sélection d’outils, mais moins pour les connaissances générales et les raisonnements longs en plusieurs étapes. S’appuyer sur les outils exploite donc leurs points forts.
</details>

**3. Qu’est-ce qui permet de réutiliser le code d’un agent cloud avec Foundry Local?**

<details>
<summary>Réponse</summary>

Foundry Local expose un point de terminaison HTTP **compatible avec OpenAI**. Le SDK OpenAI et le client OpenAI d’Agent Framework fonctionnent avec lui en ne modifiant que le `base_url` (et en utilisant une clé API locale fictive). Tout le reste du code de l’agent reste identique.
</details>

**4. Pourquoi utiliser spécifiquement un modèle Qwen avec appels de fonctions plutôt que n’importe quel SLM?**

<details>
<summary>Réponse</summary>

Parce qu’un agent doit générer des **appels d’outils**. fiables et bien formés. De nombreux SLM savent converser, mais émettent des structures d’appels d’outils mal formées ou incohérentes. Les modèles Qwen sont entraînés aux appels de fonctions et génèrent des appels d’outils cohérents, ce qui transforme un modèle de conversation local en agent local opérationnel.
</details>

**5. Dans le pipeline de RAG local, quels composants s’exécutent sur la machine?**

<details>
<summary>Réponse</summary>

Tous : le modèle d’intégration, la base de données vectorielle (Chroma, sur disque), l’étape de récupération et le SLM. Les documents sont intégrés, stockés et récupérés localement, puis traités par un modèle local — aucun composant ne touche au cloud.
</details>

**6. Un serveur MCP local s’exécute sur votre machine. Est-il automatiquement sûr pour autant ? Quelle précaution devez-vous prendre malgré tout?**

<details>
<summary>Réponse</summary>

Non. Un serveur MCP local s’exécute avec les autorisations de votre utilisateur et peut donc accéder à tout ce à quoi vous avez accès. Limitez son accès à ce dont il a besoin (par exemple, à un seul répertoire de projet plutôt qu’à l’ensemble de votre dossier personnel) et traitez ses sorties comme des données à valider avant toute action.
</details>

**7. Décrivez une règle de routage hybride pertinente qui inclut un modèle local.**

<details>
<summary>Réponse</summary>

Dirigez les requêtes sensibles ou hors ligne vers le SLM local ; confiez-lui les tâches simples et bien délimitées pour gagner en rapidité et réduire les coûts ; dirigez les raisonnements complexes en plusieurs étapes portant sur des données non sensibles vers un modèle cloud ; et, si le cloud est indisponible, basculez vers le SLM local afin que l’agent se dégrade progressivement au lieu d’échouer. Il s’agit du routage des modèles (de la leçon 16) avec la machine locale comme l’un des modèles.
</details>

**8. Quelle quantité minimale réaliste de RAM faut-il pour exécuter l’agent local de cette leçon, et qu’apporte une mémoire vive plus importante?**

<details>
<summary>Réponse</summary>

Environ **8 Go** constituent un minimum réaliste ; 16 Go ou plus offrent un confort appréciable. Une plus grande quantité de RAM permet d’exécuter des modèles plus volumineux et plus performants, et de conserver davantage de contexte en mémoire. Un GPU ou un NPU accélère l’inférence, mais n’est pas indispensable — Foundry Local sélectionne une version CPU si aucun accélérateur n’est disponible.
</details>

## Devoir

Faites évoluer l’assistant d’ingénierie local pour en faire un **outil local de révision de la documentation** pour un petit projet de votre choix (vous pouvez utiliser un dossier de leçon de ce dépôt, si vous le souhaitez).

Votre rendu devra :

1. **Indexer un véritable dossier de/code de documentation** dans Chroma (avec au moins cinq fichiers).
2. **Ajoutez un `find_todos` outil** qui analyse le projet à la recherche de `TODO`/`FIXME` commentaires et les renvoie avec le nom du fichier et le numéro de ligne — en conservant la même vérification du bac à sable que `read_file`.
3. **Posez trois questions à l’agent** qui l’obligent à combiner des outils : une question purement RAG, une qui nécessite de lire un fichier précis et une qui nécessite de trouver les éléments TODO.
4. **Mesurez**: le temps de réponse pour chacune des trois questions et consignez-le dans une cellule Markdown. Indiquez si la latence est acceptable pour le flux de travail que vous envisagez.

Rédigez ensuite un court paragraphe sur **ce que vous déplaceriez vers le cloud et ce que vous garderiez en local** pour cet agent de révision, et expliquez pourquoi. L’évaluation porte sur le bon assemblage des composants locaux et la pertinence de votre raisonnement hybride, et non sur la qualité du modèle.

## Résumé

Dans cette leçon, vous avez créé un agent qui fonctionne entièrement sur votre propre machine :

- **Les SLM** sacrifient l’étendue des connaissances au profit de la confidentialité, du coût et du fonctionnement hors ligne — et excellent lorsqu’ils **orchestrent des outils** plutôt que de porter eux-mêmes toutes les connaissances.
- **Foundry Local** exécute des modèles sur l’appareil via un point de terminaison **compatible avec OpenAI**, : votre code d’agent cloud peut ainsi être réutilisé moyennant une seule ligne de modification.
- **Les modèles Qwen avec appel de fonctions** permettent un appel fiable aux outils en local — et rendent donc possibles les *agents* locaux.
- **Le RAG local** (Chroma) et **le MCP local** donnent des capacités à l’agent sans que rien ne quitte la machine.
- **Les architectures hybrides** permettent de router selon la sensibilité et la difficulté, tout en faisant du local une solution de repli élégante.

Cela achève le parcours de déploiement : la leçon 16 a permis de faire évoluer les agents pour les déployer à grande échelle dans Microsoft Foundry, et cette leçon les a ramenés à une seule station de travail. La prochaine leçon porte sur la sécurisation des agents déployés.

## Ressources supplémentaires

- <a href="https://learn.microsoft.com/azure/foundry-local/get-started" target="_blank">Documentation de Microsoft Foundry Local</a>
- <a href="https://learn.microsoft.com/azure/foundry/what-is-foundry" target="_blank">Documentation de Microsoft Foundry</a>
- <a href="https://learn.microsoft.com/en-us/agent-framework/overview/?wt.mc_id=youtube_26688_organicsocial_reactor&pivots=programming-language-python" target="_blank">Microsoft Agent Framework</a>
- <a href="https://qwen.readthedocs.io/en/latest/framework/function_call.html" target="_blank">Documentation sur l’appel de fonctions de Qwen</a>
- <a href="https://modelcontextprotocol.io/" target="_blank">Model Context Protocol (MCP)</a>
- <a href="https://docs.trychroma.com/" target="_blank">Base de données vectorielle Chroma</a>

## Leçon précédente

[Déployer des agents évolutifs](../16-deploying-scalable-agents/README.md)

## Leçon suivante

[Sécuriser les agents d’IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->