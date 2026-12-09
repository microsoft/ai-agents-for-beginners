# Créer un agent dans Microsoft Foundry

Dans cet exercice, vous créez un agent de prompt dans un projet Microsoft Foundry et le testez avec des informations de vol fictives. Foundry stocke une version du modèle, les instructions et les outils, puis exécute la boucle de l’agent de prompt lorsque vous l’invoquez. Cet exercice ne se connecte pas à une vraie compagnie aérienne et ne réserve pas de vols.

## Prérequis

- Un abonnement Azure et un projet Microsoft Foundry avec un modèle de conversation déployé.
- Le rôle **Utilisateur Foundry** sur le projet. Suivez [Configuration du cours](../00-course-setup/README.md) pour vous connecter et vérifier l’accès.
- Un déploiement de modèle disponible dans la région de votre projet. Les appels au modèle peuvent entraîner des frais.

## Créer un agent de prompt

1. Ouvrez [Microsoft Foundry](https://ai.azure.com) et sélectionnez votre projet.
2. Sur la page d’accueil du projet, sous **Créer un agent**, sélectionnez **Créer un agent**.
3. Saisissez un nom d’agent unique, tel que `flight-assistant-demo`.
4. Choisissez un modèle déployé.
5. Ajoutez des instructions telles que :

   ```text
   You are a helpful flight-information assistant for a fictional travel exercise.
   Answer only from the fictional details below. Do not claim to search live schedules,
   check seat availability, or book tickets.

   Fictional flight: Northstar 204, London to Paris, 10:30 departure.
   ```

6. Sélectionnez **Créer** pour ouvrir le terrain de jeu de l’agent. Examinez et enregistrez la définition de l’agent si vous y êtes invité.

## Tester une conversation à plusieurs tours

1. Demander : `What time does Northstar 204 depart?`
2. Poser une question de suivi : `Which cities does it connect?`
3. Confirmer que l’agent répond à partir des instructions fictives et comprend la question de suivi dans la même conversation.

L’agent ne dispose pas de données de vol en temps réel. Ses réponses illustrent le comportement d’un agent conversationnel guidé par des instructions ; elles ne constituent pas des informations de voyage.

## Essayez l’aperçu du banc d’essai Microsoft Copilot

L’environnement d’exécution Microsoft Copilot est facultatif pour un **nouvel agent de prompt** ; il ne s’agit pas d’un type d’agent distinct. Pour l’essayer dans le portail, créez un autre agent de prompt et sélectionnez **Utiliser l’environnement d’exécution Microsoft Copilot** lors de sa création. Dans la version préliminaire actuelle, vous ne pouvez pas faire passer un agent existant à cet environnement d’exécution.

Le projet doit se trouver dans une région prise en charge et disposer d’un modèle qui prend en charge le raisonnement et l’appel d’outils. L’aperçu active par défaut les outils d’espace de travail isolé, sous réserve des politiques du service et de l’organisation. Effectuez des tests avec des données fictives, consultez les limites de l’aperçu dans le [guide du harnais Copilot](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness) et n’utilisez pas cet aperçu pour des charges de travail en production.

Pour le parcours SDK, consultez l’[exemple exécutable de banc d’essai prompt-agent](../../../02-explore-agentic-frameworks/code_samples/02-foundry-harness-agent.py). Il crée un agent portant un nom unique, l’invoque via un point de terminaison Responses associé à l’agent, puis supprime la conversation et l’agent.

## Choisissez un agent hébergé lorsque vous avez besoin de votre propre code

Un agent hébergé correspond à une autre méthode de déploiement : vous fournissez le code de l’application et le framework, et Foundry exécute le service obtenu. Le déploiement nécessite des autorisations de projet supplémentaires et la configuration du service ; une définition d’agent basé sur un prompt ou un simple `ResponsesHostServer` local ne déploie pas de code.

Suivez le [guide de démarrage rapide des agents hébergés](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent) et son [exemple Responses de Microsoft Agent Framework](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/python/hosted-agents/agent-framework/responses/01-basic). Il décrit les autorisations du projet, les prérequis concernant les modèles et le traçage, le déploiement, l’appel et le nettoyage. Pour comprendre la différence entre les agents locaux du framework et les agents déployés, consultez la [leçon 16](../16-deploying-scalable-agents/README.md).

## Nettoyage

Supprimez uniquement l’agent de démonstration que vous avez créé si vous n’en avez plus besoin. Conservez le projet partagé et le déploiement du modèle s’ils sont utilisés par d’autres leçons ou apprenants. L’exemple de banc d’essai du SDK supprime automatiquement la version et la conversation qu’il a créées.

## Lectures complémentaires

- [Créer un agent de prompt](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/prompt-agent)
- [Agents de prompt dans Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/prompt-agents)
- [Utiliser le harnais Microsoft Copilot avec des agents de prompt (préversion)](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/use-tools-skills-copilot-harness)
- [Déployer un agent hébergé](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-hosted-agent)
- [Contrôle d’accès en fonction du rôle dans Foundry](https://learn.microsoft.com/en-us/azure/foundry/concepts/rbac-foundry)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->