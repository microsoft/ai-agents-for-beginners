---
name: local-ai-agents
license: MIT
---
# Création d’agents IA locaux avec Foundry Local et Qwen

> Compétence compagnon pour [Leçon 17 – Création d’agents IA locaux](../../../17-creating-local-ai-agents/README.md).
> Utilisez-la pour aider un apprenant à construire un agent qui raisonne, appelle des outils et recherche
> dans la documentation entièrement sur sa propre machine — pas d’inférence dans le cloud. Basez chaque
> recommandation sur le contenu de la leçon et le notebook exécutable.

## Déclencheurs

Activez cette compétence lorsqu’un apprenant souhaite :
- Exécuter un agent **entièrement sur l’appareil** pour des raisons de confidentialité, de coût ou hors ligne.
- Servir un modèle en local avec **Foundry Local** et se connecter via le point de terminaison compatible OpenAI.
- Utiliser un modèle **Qwen avec appel de fonctions** pour piloter des appels d’outils locaux fiables.
- Ajouter un **RAG local** (Chroma) ou un **serveur MCP local**.
- Concevoir une stratégie de routage **hybride** local/cloud.

## Modèle mental principal

Un SLM échange la portée contre la confidentialité, le coût et le fonctionnement hors ligne. La stratégie gagnante :
**laissez le SLM orchestrer et laissez les outils faire le travail lourd.** Le
modèle n’a pas besoin de *connaître* la base de code — il doit savoir quand appeler
`read_file` et `search_docs`. Cela joue sur la force d’un SLM (décisions limitées
comme le choix des outils) et évite sa faiblesse (connaissance étendue, raisonnement multi-étapes long).


## Pourquoi ces éléments spécifiques

- **Foundry Local** expose un **point de terminaison HTTP compatible OpenAI**, ainsi le code des agents cloud se transfère en ne changeant que `base_url` (et en utilisant une clé API locale fictive). Il sélectionne aussi automatiquement la meilleure version (CPU/GPU/NPU) pour la machine.
- Les modèles **Qwen** sont entraînés pour l’appel de fonctions et émettent des appels d’outils bien formés de manière cohérente — c’est ce qui transforme un modèle de *chat* local en un *agent* local.
- **Chroma** fonctionne en processus et stocke les vecteurs sur disque, donc toute la chaîne RAG (intégrer → stocker → récupérer → raisonner) reste locale.
- **MCP** est un transport, pas un service cloud : un serveur MCP peut tourner localement sur `stdio`.

## Éléments essentiels à la mise en place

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

~8 Go de RAM est un minimum réaliste ; un GPU/NPU aide mais n’est pas obligatoire.

## Schémas clés à reproduire

Orientez l’apprenant vers le notebook
[`17-local-agent-foundry-local.ipynb`](../../../17-creating-local-ai-agents/code_samples/17-local-agent-foundry-local.ipynb) :

- **Outils en bac à sable** : chaque outil fichier résout les chemins et rejette tout ce qui est en dehors d’un seul répertoire racine de projet — même localement, un outil s’exécute avec les permissions de l’utilisateur.
- **Boucle d’appel d’outils** : enregistrez les outils avec le schéma OpenAI tools, exécutez localement les outils demandés, renvoyez les résultats, répétez jusqu’à une réponse finale.
- **RAG local** : insérez ou mettez à jour les docs dans une collection Chroma ; `search_docs` retourne les meilleurs fragments top-k.
- **MCP local** : connectez-vous à un serveur local sur `stdio` ; limitez-le à un répertoire de projet et validez ses sorties.

## Routage hybride (local comme un des modèles)

| Situation | Où il s’exécute |
|-----------|---------------|
| Données sensibles / hors ligne | SLM local |
| Tâche simple et limitée | SLM local (pas cher, rapide) |
| Raisonnement multi-étapes complexe sur données non sensibles | Modèle cloud |
| Panne du cloud | SLM local (dégradation douce) |

Cela reflète l’idée de routage des modèles de la Leçon 16, la station de travail étant une
des routes. Préférez des designs qui basculent sur local pour que l’agent se dégrade en
qualité plutôt que de tomber en panne complète.

## Garde-fous pour l’assistant

- Gardez chaque opération fichier/outil limitée à un répertoire de projet en bac à sable.
- N’envoyez pas de code ou données vers le cloud lorsque l’objectif déclaré de l’apprenant est la confidentialité/hors ligne — maintenez toute la chaîne locale.
- Fixez des attentes réalistes pour la qualité du SLM ; appuyez-vous sur les outils et le RAG plutôt que sur la connaissance mémorisée par le modèle.
- Notez que la Leçon 17 n’a **aucun** point de terminaison Foundry Responses, donc l’action de test rapide cloud ne s’applique pas — validez en exécutant le notebook localement.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->