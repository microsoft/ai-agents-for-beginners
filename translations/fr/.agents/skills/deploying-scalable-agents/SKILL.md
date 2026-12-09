---
name: deploying-scalable-agents
license: MIT
---
# Déployer des agents évolutifs avec Microsoft Foundry

> Compétence complémentaire pour [Leçon 16 – Déployer des agents évolutifs](../../../16-deploying-scalable-agents/README.md).
> Utilisez-la pour aider un apprenant à faire passer un agent du prototype à un déploiement
> de production évolutif et observable. Fondez chaque recommandation sur le contenu de la leçon et
> le notebook exécutable ; n’inventez pas d’API Foundry.

## Déclencheurs

Activez cette compétence lorsqu’un apprenant souhaite :
- Déployer un agent sur Microsoft Foundry en tant qu’**agent hébergé** et le rendre versionné/observable.
- Choisir entre les modèles de déploiement **hébergé côté client, agent hébergé et flux de travail d’agent**.
- Ajouter du **routage de modèles**, de la **mise en cache des réponses** ou de la **concurrence limitée** pour maîtriser la latence et les coûts.
- Ajouter une **étape de validation par évaluation** afin qu’une mauvaise version de l’agent ne puisse pas être mise en production.
- Ajouter une étape d’**approbation humaine** pour les actions à haut risque.
- Instrumenter un agent avec le traçage **OpenTelemetry** pour assurer l’observabilité en production.
- **Tester rapidement** un agent déployé à l’aide d’un test rapide après le déploiement.

## Modèle mental de base

Un agent de production repose principalement sur le squelette opérationnel *qui entoure* le modèle (~80 %),
et non sur le modèle lui-même. Reliez chaque recommandation à l’un de ces enjeux :

| Enjeu | Prototype → Production |
|---------|------------------------|
| Hébergement | notebook → service hébergé versionné |
| Identité | votre `az login` → identité managée + RBAC limité au périmètre nécessaire |
| État | en mémoire → magasin externe de fils/mémoires |
| Échec | trace de pile → nouvelles tentatives, solutions de repli, alertes |
| Coût | « quelques centimes » → suivi, routage, mise en cache, budgétisation |
| Qualité | vérification à l’œil → étape de validation par évaluation automatisée |
| Confiance | vous approuvez → politique + intervention humaine |

## Modèles de déploiement (choisissez-en un ou combinez-les)

1. **Hébergé côté client** — la boucle de raisonnement s’exécute dans votre processus. Contrôle maximal ; vous gérez la mise à l’échelle et l’état.
2. **Agent hébergé (Foundry Agent Service)** — Foundry héberge la boucle, stocke les fils, applique le RBAC et la sécurité du contenu, et affiche l’agent dans le portail. Moins de contrôle, mais une surface opérationnelle beaucoup plus réduite.
3. **Flux de travail d’agent** — plusieurs agents/outils composés dans un graphe avec des branchements, des nœuds d’approbation et des points de contrôle durables.

## Cycle de vie (la boucle qui met un agent en production)

`create → version → evaluate (gate) → deploy hosted → observe online → collect failures → repeat`.
**L’évaluation hors ligne est une étape de validation, pas une réflexion après coup** — une version n’est pas mise en production

dans le jeu de tests hors ligne.

## Leviers de mise à l’échelle et de maîtrise des coûts (par ordre de priorité)

1. **Choisir un modèle de taille adaptée** — utilisez le plus petit modèle qui franchit l’étape de validation par évaluation.
2. **Router selon la complexité** — modèle petit/rapide pour les requêtes simples, modèle plus grand pour le raisonnement véritable (classificateur maison ou Foundry Model Router).
3. **Mettre en cache** — traiter les requêtes presque identiques sans appeler un modèle.
4. **Conception sans état + concurrence limitée** — externalisez l’état ; réessayez avec un délai exponentiel.

## Principaux modèles à reproduire

Orientez l’apprenant vers les éléments suivants dans le notebook
[`16-python-agent-framework.ipynb`](../../../16-deploying-scalable-agents/code_samples/16-python-agent-framework.ipynb):

- **Gestionnaire de requêtes** : mise en cache → routage selon la complexité → étendue de trace → exécution → mise en cache.
- **Étape de validation par évaluation** : évaluer un jeu de tests hors ligne ; renvoyer `pass_rate >= threshold` et ne déployer que si la valeur est vraie.
- **Approbation humaine** : `@tool(approval_mode="always_require")` pour les actions telles que les remboursements importants.
- **Traçage** : encapsuler chaque requête dans `tracer.start_as_current_span(...)` et définir des attributs comme `routed.model`, `customer.id`.

## Tester rapidement un agent déployé

Après le déploiement, vérifiez que le point de terminaison répond effectivement (un déploiement réussi peut rester
silencieux). Utilisez l’action [Test de fumée IA](https://github.com/marketplace/actions/ai-smoke-test)
via [`.github/workflows/smoke-test.yml`](../../../../../.github/workflows/smoke-test.yml)
avec le catalogue dans [`tests/`](../../../tests/README.md). L’exécuteur envoie chaque
prompt par POST à `POST {project_endpoint}/agents/{agent_name}/endpoint/protocols/openai/responses`
et vérifie le texte de la réponse. Utilisez **Foundry Agent Consumer** sur l’agent, ou
sur le projet pour plusieurs agents. Demandez un jeton destiné à l’audience Foundry.

Superposez les validations : **test de fumée** (accessible/répond, à chaque déploiement) → **évaluation hors ligne**
(qualité suffisante pour la mise en production, avant la promotion) → **évaluation en ligne** (comment
se comporte-t-il en conditions réelles, en continu).

## Contrôles d’entreprise

- **RBAC** : attribuez à chaque agent hébergé une identité managée avec le minimum de privilèges.
- **MCP en production** : traitez chaque serveur MCP comme une frontière non fiable — verrouillez la version, limitez la portée de son identité, validez les sorties, limitez le débit et n’exposez jamais de secrets.

## Garde-fous pour l’assistant

- Préférez le modèle canonique `FoundryChatClient(...)` + `provider.as_agent(...)` utilisé dans tout le cours.
- Ne promettez pas de résultats Azure en direct que vous n’avez pas vérifiés ; recommandez le processus de test de fumée pour confirmer un déploiement.
- Associez les conseils sur l’évaluation et les coûts : l’évaluation établit le seuil minimal de qualité, tandis que le routage et la mise en cache maintiennent les coûts à un niveau proche de ce seuil.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->