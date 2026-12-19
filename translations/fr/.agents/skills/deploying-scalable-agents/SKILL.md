---
name: deploying-scalable-agents
license: MIT
description: 'Faites passer un prototype d’agent fonctionnel à un déploiement en production
  évolutif et observable sur Microsoft Foundry. Couvre les modèles de déploiement
  (hébergé par le client, agents hébergés, workflows d’agents), le cycle de vie de
  l’agent, le routage des modèles, la mise en cache des réponses, les critères d’évaluation,
  l’approbation avec intervention humaine, l’observabilité avec OpenTelemetry, l’optimisation
  des coûts et les tests de fumée des agents déployés avec l’action AI Smoke Test.
  Basé sur la leçon 16 de AI Agents for Beginners. À UTILISER POUR : déployer un agent
  en production, faire évoluer un agent, agent hébergé sur Microsoft Foundry, Foundry
  Agent Service, routage des modèles, mise en cache des réponses, critère d’évaluation,
  critère de mise en production, workflow d’approbation humaine, observabilité des
  agents, traçage des agents, optimisation des coûts d’un agent, test de fumée d’un
  agent hébergé, agent de support client en production. À NE PAS UTILISER POUR : créer
  votre premier agent (commencez par la leçon 01), exécuter des agents localement
  sur l’appareil (utilisez local-ai-agents / leçon 17), provisionner une infrastructure
  Azure sans rapport avec les agents, cibles de déploiement autres que Foundry.'
---
# Déployer des agents évolutifs avec Microsoft Foundry

> Compétence complémentaire pour [Leçon 16 – Déployer des agents évolutifs](../../../16-deploying-scalable-agents/README.md).
> Aidez un apprenant à faire passer un agent du prototype à un déploiement
> de production évolutif et observable. Fondez chaque recommandation sur le contenu de la leçon et
> le notebook exécutable ; n’inventez pas d’API Foundry.

## Déclencheurs

Activez cette compétence lorsqu’un apprenant souhaite :
- Déployer un agent sur Microsoft Foundry en tant qu’ **agent hébergé** et le rendre versionné et/observable.
- Choisir entre les modèles de déploiement **hébergé par le client, agent hébergé et workflow d’agents** .
- Ajouter du **routage des modèles**, **de la mise en cache des réponses**, ou **du contrôle de concurrence** pour maîtriser la latence et les coûts.
- Ajouter une **étape de validation par évaluation** afin d’éviter la mise en production d’une mauvaise version de l’agent.
- Ajouter une étape d’ **approbation avec intervention humaine** pour les actions à haut risque.
- Instrumenter un agent avec le traçage **OpenTelemetry** pour l’observabilité en production.
- **Tester sommairement** un agent déployé comme vérification rapide après déploiement.

## Modèle mental fondamental

Un agent de production est principalement constitué de son squelette opérationnel *autour* du modèle (~80%),
et non du modèle lui-même. Associez chaque recommandation à l’une de ces préoccupations :

| Préoccupation | Prototype → Production |
|---------|------------------------|
| Hébergement | notebook → service hébergé versionné |
| Identité | votre `az login` → identité gérée + RBAC à portée limitée |
| État | mémoire de conversation en mémoire → magasin de mémoire de conversation/externe |
| Défaillance | trace de pile → nouvelles tentatives, solutions de repli, alertes |
| Coût | « quelques centimes » → suivi, routage, mise en cache, budgétisation |
| Qualité | évaluation à l’œil → validation automatisée par évaluation |
| Confiance | vous approuvez → stratégie + intervention humaine |

## Modèles de déploiement (en choisir un, ou les combiner)

1. **Hébergé par le client** — la boucle de raisonnement s’exécute dans votre processus. Contrôle maximal ; vous gérez la mise à l’échelle et l’/état.
2. **Agent hébergé (Foundry Agent Service)** — Foundry héberge la boucle, stocke les fils de conversation, applique le RBAC et la/sécurité du contenu, et affiche l’agent dans le portail. Moins de contrôle, mais une surface opérationnelle bien moindre.
3. **Workflow d’agents** — plusieurs agents et/outils composés en un graphe avec branchements, nœuds d’approbation et points de contrôle durables.

## Cycle de vie (la boucle de mise en production d’un agent)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**L’évaluation hors ligne est une étape de validation, pas une réflexion après coup** — une version n’est pas mise en production
tant qu’elle n’a pas dépassé le seuil. L’observabilité en ligne renvoie les défaillances réelles
dans le jeu de tests hors ligne.

## Leviers de mise à l’échelle et de maîtrise des coûts (par ordre de priorité)

1. **Choisir un modèle de taille adaptée** — utiliser le plus petit modèle qui réussit l’évaluation.
2. **Router selon la complexité** — un petit modèle/rapide pour les requêtes simples, un grand modèle pour le véritable raisonnement (classificateur personnalisé ou Foundry Model Router).
3. **Mettre en cache** — traiter les requêtes presque identiques sans appel au modèle.
4. **Conception sans état + contrôle de concurrence** — externaliser l’état ; réessayer avec un délai progressif.

## Principaux modèles à reproduire

Orientez l’apprenant vers ceux-ci dans le notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Gestionnaire de requêtes**: mise en cache → routage selon la complexité → portée de trace → exécution → mise en cache.
- **Validation par évaluation**: évaluer un jeu de tests hors ligne ; renvoyer `pass_rate >= threshold` et ne déployer que si la valeur est vraie.
- **Approbation humaine**: `@tool(approval_mode="always_require")` pour des actions telles que les remboursements importants.
- **Traçage**: encadrer chaque requête dans `tracer.start_as_current_span(...)` et définir des attributs tels que `routed.model`, `customer.id`.

## Tester sommairement un agent déployé

Après le déploiement, vérifiez que le point de terminaison répond effectivement (un déploiement signalé comme réussi peut tout de même rester
silencieux). Utilisez l’ [AI Smoke Test](https://github.com/marketplace/actions/ai-smoke-test)
action via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
avec le catalogue dans [`tests/`](../../../tests/README.md). Le lanceur envoie chaque
invite à `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
et vérifie le texte de la réponse. Utilisez **Foundry Agent Consumer** sur l’agent, ou
sur le projet pour plusieurs agents. Demandez un jeton pour l’audience Foundry.

Superposez les validations : **test sommaire** (accessible/qui répond, à chaque déploiement) → **évaluation
hors ligne** (suffisamment satisfaisante pour la mise en production, avant la promotion) → **évaluation en ligne** (comment
se comporte-t-il en conditions réelles, en continu).

## Contrôles d’entreprise

- **RBAC**: attribuez à chaque agent hébergé une identité gérée avec le minimum de privilèges.
- **MCP en production**: considérez chaque serveur MCP comme une frontière non fiable — épinglez la version, limitez la portée de son identité, validez les sorties, appliquez une limitation de débit et n’exposez jamais de secrets.

## Garde-fous pour l’assistant

- Privilégiez le modèle canonique `FoundryChatClient(...)` + `provider.as_agent(...)` utilisé dans l’ensemble du cours.
- Ne promettez pas de résultats Azure en direct que vous n’avez pas vérifiés ; recommandez le workflow de test sommaire pour confirmer un déploiement.
- Associez les conseils sur l’évaluation et les coûts : l’évaluation fixe le niveau de qualité minimal, le routage/et la mise en cache maintiennent les coûts près de ce niveau.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->