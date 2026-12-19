---
name: local-ai-agents
license: MIT
---
# Créer des agents d’IA locaux avec Foundry Local et Qwen

> Compétence complémentaire pour [Leçon 17 – Créer des agents d’IA locaux](../../../17-creating-local-ai-agents/README.md).
> Utilisez-la pour aider un apprenant à créer un agent qui raisonne, appelle des outils et recherche dans la
> documentation entièrement sur sa propre machine — sans inférence dans le cloud. Fondez chaque
> recommandation sur le contenu de la leçon et le notebook exécutable.

## Déclencheurs

Activez cette compétence lorsqu’un apprenant souhaite :
- Exécuter un agent **entièrement sur l’appareil** pour des raisons de confidentialité, de coût ou de fonctionnement hors ligne.
- Servir un modèle localement avec **Foundry Local** et le connecter via le point de terminaison compatible avec OpenAI.
- Utiliser un modèle **Qwen avec appel de fonctions** pour piloter des appels d’outils locaux fiables.
- Ajouter du **RAG local** (Chroma) ou un **serveur MCP local**.
- Concevoir une stratégie de routage **hybride** local//cloud.

## Modèle mental de base

Un SLM fait un compromis sur l’étendue des connaissances au profit de la confidentialité, du coût et du fonctionnement hors ligne. La stratégie gagnante :
stratégie : **laisser le SLM orchestrer et laisser les outils faire le gros du travail.** Le
modèle n’a pas besoin de *connaître* la base de code — il doit savoir quand appeler
`read_file` et `search_docs`. Cela correspond aux points forts d’un SLM (des décisions circonscrites
comme le choix d’un outil) et évite ses points faibles (les connaissances générales, le raisonnement multiétape approfondi
et les raisonnements complexes).

## Pourquoi ces éléments en particulier

- **Foundry Local** expose un point de terminaison HTTP **compatible avec OpenAI**, afin que le code d’agent cloud soit réutilisable en ne modifiant que `base_url` (et en utilisant une clé API locale fictive). Il sélectionne aussi automatiquement la meilleure version (CPU/GPU/NPU) pour la machine.
- **Qwen** Les modèles sont entraînés à l’appel de fonctions et produisent systématiquement des appels d’outils bien formés — c’est ce qui transforme un modèle local de *discussion* en un agent local *agent*.
- **Chroma** s’exécute dans le processus et stocke les vecteurs sur le disque ; ainsi, tout le pipeline RAG (intégrer → stocker → récupérer → raisonner) reste local.
- **MCP** est un protocole de transport, pas un service cloud : un serveur MCP peut s’exécuter localement via `stdio`.

## Éléments essentiels de la configuration

```bash
foundry model run qwen2.5-7b
foundry service status
```

```python
from foundry_local_sdk import Configuration, FoundryLocalManager  # foundry-local-sdk 2.x
from openai import OpenAI

FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("qwen2.5-7b")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
client = OpenAI(base_url=manager.urls[0].rstrip("/") + "/v1", api_key="not-required")  # local placeholder
```

~8 Go de RAM constituent un minimum réaliste ; un GPU ou un/NPU est utile, mais pas indispensable.

## Modèles clés à reproduire

Dirigez l’apprenant vers le notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb):

- **Outils en bac à sable**: chaque outil de gestion des fichiers résout les chemins et rejette tout ce qui se trouve hors d’un répertoire de projet unique — même localement, un outil s’exécute avec les autorisations de l’utilisateur.
- **Boucle d’appel d’outils**: enregistrez les outils avec le schéma d’outils OpenAI, exécutez localement les outils demandés, renvoyez les résultats, puis recommencez jusqu’à obtenir une réponse finale.
- **RAG local**: insérez les documents dans une collection Chroma ; `search_docs` renvoie les segments les plus pertinents selon k.
- **MCP local**: connectez-vous à un serveur local via `stdio`; limitez sa portée à un répertoire de projet et validez ses résultats.

## Routage hybride (le local étant l’un des modèles)

| Situation | Lieu d’exécution |
|-----------|---------------|
| Données sensibles / hors ligne | SLM local |
| Tâche simple et circonscrite | SLM local (économique et rapide) |
| Raisonnement multiétape complexe sur des données non sensibles | Modèle cloud |
| Panne du cloud | SLM local (dégradation progressive) |

Cela reprend l’idée de routage des modèles de la leçon 16, en incluant le poste de travail comme l’une
des options. Privilégiez les conceptions qui basculent vers le local afin que l’agent perde en
qualité plutôt que de tomber complètement en panne.

## Garde-fous pour l’assistant

- Limitez chaque opération de/l’outil de gestion des fichiers à un répertoire de projet isolé.
- N’envoyez pas de code ou de données dans le cloud lorsque l’objectif déclaré de l’apprenant est la confidentialité ou le fonctionnement/hors ligne — gardez l’ensemble du pipeline en local.
- Présentez des attentes réalistes quant à la qualité des SLM ; appuyez-vous sur les outils et le RAG plutôt que sur les connaissances mémorisées par le modèle.
- Notez que la leçon 17 ne dispose d’aucun point de terminaison **Foundry Responses** ; l’action de test rapide dans le cloud ne s’applique donc pas — validez en exécutant le notebook localement.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->