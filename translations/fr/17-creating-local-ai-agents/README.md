# Créer des agents IA locaux avec Microsoft Foundry Local et Qwen

![Créer des agents IA locaux](../../../translated_images/fr/lesson-17-thumbnail.f86434c595a408fc.webp)

La leçon précédente a fait évoluer les agents *vers le haut*, dans le cloud. Celle-ci les ramène *sur terre*, sur une seule machine. À la fin, vous disposerez d’un assistant d’ingénierie fonctionnel, capable de raisonner, d’appeler des outils, de lire vos fichiers et de rechercher dans votre documentation — **sans le moindre appel d’inférence dans le cloud.**

Pourquoi vouloir cela ? Voici trois raisons qui reviennent constamment dans le travail d’ingénierie réel :

- **Confidentialité.** Le code et les documents ne quittent jamais la machine. Aucun prompt, aucun extrait, aucune donnée client ne franchit la frontière du réseau.
- **Coût.** L’inférence locale n’entraîne aucune facturation par jeton. Vous pouvez itérer toute la journée au prix de l’électricité.
- **Hors ligne.** Dans un avion, dans un établissement sécurisé ou pendant une panne, l’agent continue de fonctionner.

Le compromis, c’est que vous échangez un modèle cloud de pointe contre un **petit modèle de langage (SLM)** exécuté sur votre processeur, votre GPU ou votre NPU. Cette leçon porte sur la création d’agents qui sont *efficaces* malgré cette contrainte, plutôt que de prétendre qu’elle n’existe pas.

## Introduction

Cette leçon aborde les sujets suivants :

- **Petits modèles de langage (SLM)** — ce qu’ils sont, leurs points forts et leurs limites.
- **Microsoft Foundry Local** — un environnement d’exécution qui télécharge et sert des modèles sur l’appareil par le biais d’une **API compatible avec OpenAI**.
- **Modèles Qwen avec appel de fonctions** — des SLM qui produisent des appels d’outils de manière fiable, ce qui rend possibles les *agents* locaux (et pas seulement les conversations locales).
- **Outils locaux, RAG local et MCP local** — doter l’agent de capacités sans recourir au cloud.
- **Modèles hybrides** — quand tout garder en local et quand recourir au cloud.

## Objectifs d’apprentissage

Après avoir terminé cette leçon, vous saurez comment :

- Expliquer les compromis liés aux SLM et choisir des cas d’utilisation adaptés aux agents locaux.
- Servir un modèle Qwen localement avec Foundry Local et vous y connecter via le point de terminaison compatible avec OpenAI.
- Créer un agent avec appel d’outils qui s’exécute entièrement sur votre poste de travail.
- Ajouter un RAG local sur vos propres documents à l’aide d’une base de données vectorielle locale (Chroma).
- Connecter l’agent à un serveur MCP local et raisonner sur les architectures hybrides locales/cloud.

## Prérequis

Cette leçon suppose que vous avez terminé les leçons précédentes et que vous êtes à l’aise avec :

- [Utilisation des outils](../04-tool-use/README.md) (leçon 4) et [RAG agentique](../05-agentic-rag/README.md) (leçon 5).
- [Protocoles agentiques / MCP](../11-agentic-protocols/README.md) (leçon 11).
- Le [Microsoft Agent Framework](../14-microsoft-agent-framework/README.md) (leçon 14).

Vous aurez également besoin de :

- Un poste de travail de développement. **8 Go de RAM constituent un minimum réaliste** ; 16 Go ou plus offrent un bon confort. Un GPU ou un NPU est utile, mais pas indispensable.
- **Microsoft Foundry Local** installé (voir la section de configuration ci-dessous).
- Python 3.12+ et les packages du dépôt [`requirements.txt`](../../../requirements.txt), ainsi que `foundry-local-sdk` (2.x), `openai` et `chromadb` pour cette leçon.

## Petits modèles de langage : l’outil adapté au travail local

Un modèle cloud de pointe compte des centaines de milliards de paramètres et s’appuie sur un centre de données. Un SLM ne compte que quelques milliards de paramètres et doit tenir dans la mémoire vive de votre ordinateur portable. Cette différence permet d’établir des attentes claires.

**Les SLM sont efficaces pour :**

- Les tâches structurées et délimitées — classification, extraction, résumé d’un document connu.
- **L’appel d’outils** — décider quelle fonction appeler et avec quels arguments.
- Des itérations rapides, économiques et privées sur vos propres données.

**Les SLM sont moins performants pour :**

- Le raisonnement ouvert à plusieurs étapes sur de grands contextes.
- Les connaissances générales étendues (ils en ont moins appris et en oublient davantage).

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

**Microsoft Foundry Local** est un environnement d’exécution léger qui télécharge, gère et sert des modèles entièrement sur votre machine. Pour nous, sa caractéristique la plus importante est qu’il expose un **point de terminaison HTTP compatible avec OpenAI** — ce qui signifie que le SDK OpenAI et le client OpenAI de Microsoft Agent Framework fonctionnent avec lui en ne changeant que `base_url`. Tout ce que vous avez appris sur la création d’agents s’applique directement ; seul le point de terminaison passe du cloud à `localhost`.

Foundry Local sélectionne également automatiquement la version du modèle la mieux adaptée à votre matériel — une version CPU, CUDA/GPU ou NPU — sans que vous ayez à l’optimiser manuellement pour chaque machine.

### Configuration

Installez Foundry Local (consultez la [documentation](https://learn.microsoft.com/azure/foundry-local/get-started) correspondant à votre système d’exploitation), puis vérifiez son bon fonctionnement :

```bash
# Install (example; follow the docs for your platform)
winget install Microsoft.FoundryLocal      # Windows
# brew install microsoft/foundrylocal/foundrylocal   # macOS

# Download and run a Qwen model, then start the local service
foundry model run qwen2.5-7b
foundry service status
```

Une fois le service démarré, vous disposez d’un point de terminaison local compatible avec OpenAI (généralement `http://localhost:PORT/v1`). Le notebook utilise `foundry-local-sdk` pour télécharger et charger le modèle, ainsi que pour démarrer lui-même le point de terminaison, puis récupère l’URL depuis le SDK, de sorte que vous n’avez pas à coder le port en dur.

## Appel de fonctions avec Qwen : pourquoi c’est important

Un agent n’est un agent que s’il peut appeler des outils. De nombreux SLM peuvent converser, mais produisent des appels d’outils peu fiables ou mal formés. Les modèles **Qwen** sont entraînés à l’appel de fonctions et génèrent systématiquement des structures d’appel d’outils bien formées — c’est précisément ce qui transforme un modèle conversationnel local en *agent* local.

Le processus suit la boucle standard d’appel d’outils que vous connaissez déjà, mais s’exécute sur l’appareil :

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

La recherche dans la documentation est le domaine où les agents locaux font leurs preuves. Plutôt que d’espérer que le SLM ait mémorisé la documentation de votre framework, vous intégrez cette documentation dans une **base de données vectorielle locale** et laissez l’agent récupérer les extraits pertinents à la demande.

Nous utilisons **Chroma**, une base vectorielle intégrée qui s’exécute dans le processus et ne nécessite aucun serveur à gérer. Le pipeline est entièrement local : modèle d’intégration local → vecteurs locaux → récupération locale → SLM local.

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

[MCP](../11-agentic-protocols/README.md) est un protocole de transport, pas un service cloud. Un serveur MCP peut s’exécuter comme processus local sur `stdio`, exposant des outils à votre agent au moyen du protocole standard. Vous pouvez ainsi réutiliser l’écosystème croissant de serveurs MCP — accès au système de fichiers, opérations Git, requêtes de base de données — entièrement hors ligne.

La posture de sécurité diffère de celle du cloud, mais elle n’est pas inexistante : un serveur MCP local s’exécute toujours avec les autorisations de votre utilisateur. Limitez donc les éléments auxquels il peut accéder (un répertoire de projet, et non l’intégralité de votre dossier personnel) et traitez ses sorties comme des entrées à valider.

## Modèles hybrides cloud et local

Privilégier le local ne signifie pas tout faire exclusivement en local. Les systèmes matures orientent les tâches en fonction de leur sensibilité et de leur difficulté :

| Situation | Lieu d’exécution |
| --- | --- |
| Code ou données sensibles, ou fonctionnement hors ligne | **SLM local** |
| Tâche simple et délimitée | **SLM local** (économique et rapide) |
| Raisonnement complexe à plusieurs étapes sur des données non sensibles | **Modèle cloud** |
| Toutes les tâches, pendant une panne | **SLM local** (dégradation progressive) |

Cela reprend l’idée du **routage des modèles** de la leçon 16 — sauf que l’un des « modèles » est désormais votre propre machine. Une conception robuste bascule sur le modèle local lorsque le cloud est indisponible, afin que la qualité de l’agent diminue plutôt que l’agent ne tombe complètement en panne.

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

Ouvrez [`code_samples/17-local-agent-foundry-local.ipynb`](./code_samples/17-local-agent-foundry-local.ipynb) et suivez les étapes. Vous allez créer un **assistant d’ingénierie local** qui s’exécute entièrement sur votre poste de travail et peut :

1. **Appeler des outils** — grâce à l’appel de fonctions de Qwen via Foundry Local.
2. **Effectuer des opérations locales sur les fichiers** — répertorier et lire les fichiers d’un répertoire de projet.
3. **Analyser du code** — fournir des mesures de base sur un fichier source.
4. **Rechercher dans la documentation** — RAG local sur un dossier de documentation avec Chroma.
5. **Utiliser MCP** — se connecter à un serveur MCP local (avec une omission élégante si aucun n’est configuré).

Aucune inférence dans le cloud n’est utilisée à aucun moment.

### Parcours guidé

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

Les outils sont de simples fonctions Python limitées à un répertoire de projet :

```python
def read_file(path: str) -> str:
    """Read a file, but only inside the sandboxed project directory."""
    full = (PROJECT_ROOT / path).resolve()
    if PROJECT_ROOT not in full.parents and full != PROJECT_ROOT:
        return "Access denied: path is outside the project directory."
    return full.read_text(encoding="utf-8")
```

Notez la vérification du bac à sable — même en local, un outil qui lit des chemins arbitraires représente un risque. Le notebook limite chaque outil à une racine de projet unique.

## Vérification des connaissances

Vérifiez que vous avez bien compris avant de passer au devoir.

**1. Donnez deux raisons concrètes d’exécuter un agent en local plutôt que dans le cloud.**

<details>
<summary>Réponse</summary>

Deux raisons parmi les suivantes : **la confidentialité** (le code et les données ne quittent jamais la machine), **le coût** (aucune facturation de l’inférence par jeton) et **la capacité à fonctionner hors ligne** (fonctionnement sans réseau — dans un avion, dans un établissement sécurisé ou pendant une panne). Les exigences réglementaires ou de conformité qui interdisent l’envoi de données hors de l’appareil sont une raison courante liée à la confidentialité.
</details>

**2. Quelle répartition des rôles est recommandée entre un SLM et ses outils dans un agent local, et pourquoi ?**

<details>
<summary>Réponse</summary>

Laissez le SLM **orchestrer** (décider quel outil appeler et avec quels arguments) et laissez les **outils faire le gros du travail** (lire des fichiers, récupérer des documents, calculer des résultats). Les SLM sont performants pour les décisions délimitées, comme le choix des outils, mais moins efficaces en matière de connaissances générales et de raisonnement long à plusieurs étapes. S’appuyer sur les outils exploite donc leurs points forts.
</details>

**3. Qu’est-ce qui permet de réutiliser le code d’un agent cloud avec Foundry Local ?**

<details>
<summary>Réponse</summary>

Foundry Local expose un **point de terminaison HTTP compatible avec OpenAI**. Le SDK OpenAI et le client OpenAI d’Agent Framework fonctionnent avec lui en ne modifiant que `base_url` (et en utilisant une clé API locale fictive). Tout le reste du code de l’agent reste identique.
</details>

**4. Pourquoi utiliser spécifiquement un modèle Qwen avec appel de fonctions plutôt que n’importe quel SLM ?**

<details>
<summary>Réponse</summary>

Parce qu’un agent doit produire des **appels d’outils** fiables et bien formés. De nombreux SLM peuvent converser, mais génèrent des structures d’appel d’outils mal formées ou incohérentes. Les modèles Qwen sont entraînés à l’appel de fonctions et produisent des appels d’outils cohérents, ce qui transforme un modèle conversationnel local en un agent local fonctionnel.
</details>

**5. Dans le pipeline RAG local, quels composants s’exécutent sur la machine ?**

<details>
<summary>Réponse</summary>

Tous : le modèle d’intégration, la base de données vectorielle (Chroma, sur disque), l’étape de récupération et le SLM. Les documents sont intégrés localement, stockés localement, récupérés localement et traités par un modèle local — aucun composant n’interagit avec le cloud.
</details>

**6. Un serveur MCP local s’exécute sur votre machine. Est-il automatiquement sécurisé pour autant ? Quelle précaution devez-vous tout de même prendre ?**

<details>
<summary>Réponse</summary>

Non. Un serveur MCP local s’exécute avec les autorisations de votre utilisateur et peut donc accéder à tout ce qui vous est accessible. Limitez-le à ce dont il a besoin (par exemple, à un seul répertoire de projet plutôt qu’à l’ensemble de votre dossier personnel) et traitez ses sorties comme des entrées à valider avant d’agir.
</details>

**7. Décrivez une règle de routage hybride raisonnable qui inclut un modèle local.**

<details>
<summary>Réponse</summary>

Orientez les requêtes sensibles ou hors ligne vers le SLM local ; les tâches simples et délimitées vers le SLM local pour la rapidité et le coût ; les raisonnements complexes à plusieurs étapes sur des données non sensibles vers un modèle cloud ; et revenez au SLM local si le cloud est indisponible, afin que les performances de l’agent diminuent progressivement au lieu d’échouer. Il s’agit du routage des modèles (leçon 16), avec la machine locale comme l’un des modèles.
</details>

**8. Quelle est la quantité minimale réaliste de RAM pour exécuter l’agent local de cette leçon, et qu’apporte une quantité supérieure ?**

<details>
<summary>Réponse</summary>

Environ **8 Go** constituent un minimum réaliste ; 16 Go ou plus offrent un bon confort. Une quantité supérieure de RAM permet d’exécuter des modèles plus grands et plus performants, et de conserver davantage de contexte en mémoire. Un GPU ou un NPU accélère l’inférence, mais n’est pas indispensable — Foundry Local sélectionne une version CPU lorsqu’aucun accélérateur n’est disponible.
</details>

## Devoir

Faites évoluer l’assistant d’ingénierie local pour en faire un **réviseur local de documentation** pour un petit projet de votre choix (vous pouvez choisir un dossier de leçon de ce dépôt).

Votre rendu doit :

1. **Indexer un véritable dossier de documentation ou de code** dans Chroma (au moins cinq fichiers).
2. **Ajoutez un outil `find_todos`** qui parcourt le projet à la recherche des commentaires `TODO`/`FIXME` et les renvoie avec le fichier et le numéro de ligne — en conservant la même vérification du bac à sable que `read_file`.
3. **Posez trois questions à l’agent** qui l’obligent à combiner des outils : une question utilisant uniquement le RAG, une qui nécessite de lire un fichier spécifique et une qui nécessite de rechercher des TODO.
4. **Mesurez les performances** : chronométrez chacune des trois réponses et notez les temps dans une cellule Markdown. Indiquez si la latence est acceptable pour le flux de travail que vous envisagez.

Rédigez ensuite un court paragraphe sur **ce que vous transféreriez dans le cloud et ce que vous conserveriez en local** pour cet outil de révision, et expliquez pourquoi. Votre évaluation porte sur la bonne intégration des composants locaux et la pertinence de votre raisonnement hybride — pas sur la qualité du modèle.

## Résumé

Dans cette leçon, vous avez créé un agent qui s’exécute entièrement sur votre propre machine :

- Les **SLM** privilégient la confidentialité, le coût et le fonctionnement hors ligne au détriment de l’étendue — et excellent lorsqu’ils **orchestrent des outils** plutôt que de posséder toutes les connaissances eux-mêmes.
- **Foundry Local** sert des modèles sur l’appareil via un **point de terminaison compatible avec OpenAI**, de sorte que votre code d’agent cloud est transférable avec une modification d’une seule ligne.
- Les **modèles Qwen avec appel de fonctions** permettent un appel fiable des outils en local — et donc la création d’*agents* locaux.
- Le **RAG local** (Chroma) et le **MCP local** confèrent des capacités à l’agent sans quitter la machine.
- Les **modèles hybrides** permettent un routage selon la sensibilité et la difficulté, avec le local comme solution de repli transparente.

Cette leçon achève le parcours de déploiement : la leçon 16 a fait évoluer les agents pour les déployer dans Microsoft Foundry, tandis que cette leçon les a réduits à une seule station de travail. La leçon suivante porte sur la sécurisation des agents déployés.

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

[Sécuriser les agents IA](../18-securing-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->