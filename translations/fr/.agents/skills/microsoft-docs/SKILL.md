---
name: microsoft-docs
description: Interrogez la documentation officielle Microsoft pour trouver des concepts,
  des tutoriels et des exemples de code sur Azure, .NET, Agent Framework, Aspire,
  VS Code, GitHub et bien plus encore. Utilise Microsoft Learn MCP par défaut, ainsi
  que Context7 et Aspire MCP pour le contenu hébergé en dehors de learn.microsoft.com.
---
# Documentation Microsoft

Compétence de recherche pour l’écosystème technologique Microsoft. Couvre learn.microsoft.com et la documentation qui se trouve en dehors de ce site (dépôts VS Code, GitHub, Aspire et Agent Framework).

---

## Par défaut : Microsoft Learn MCP

Utilisez ces outils pour **tout ce qui se trouve sur learn.microsoft.com** — Azure, .NET, M365, Power Platform, Agent Framework, Semantic Kernel, Windows et bien plus encore. C’est l’outil principal pour la grande majorité des questions portant sur la documentation Microsoft.

| Outil | Utilité |
|------|---------|
| `microsoft_docs_search` | Rechercher sur learn.microsoft.com : concepts, guides, tutoriels, configuration |
| `microsoft_code_sample_search` | Trouver des extraits de code fonctionnels dans la documentation Learn. Transmettez `language` (`python`, `csharp`, etc.) pour obtenir de meilleurs résultats |
| `microsoft_docs_fetch` | Obtenir le contenu complet d’une page à partir d’une URL précise (lorsque les extraits de recherche ne suffisent pas) |

Utilisez `microsoft_docs_fetch` après une recherche lorsque vous avez besoin de tutoriels complets, de toutes les options de configuration ou lorsque les extraits de recherche sont tronqués.

---

## Exceptions : quand utiliser d’autres outils

Les catégories suivantes se trouvent **en dehors de** learn.microsoft.com. Utilisez plutôt l’outil indiqué.

### Aspire — utiliser le serveur MCP Aspire (recommandé) ou Context7

La documentation d’Aspire se trouve sur **aspire.dev**, et non sur Learn. Le meilleur outil dépend de votre version d’Aspire CLI :

**CLI 13.2+** (recommandé) — Le serveur MCP Aspire comprend des outils intégrés de recherche dans la documentation :

| Outil MCP | Description |
|----------|-------------|
| `list_docs` | Répertorie toute la documentation disponible sur aspire.dev |
| `search_docs` | Recherche lexicale pondérée dans le contenu d’aspire.dev |
| `get_doc` | Récupère un document précis à partir de son slug |

Ces outils sont intégrés à Aspire CLI 13.2 ([PR #14028](https://github.com/microsoft/aspire/pull/14028)). Pour mettre à jour : `aspire update --self --channel daily`.

**CLI 13.1** — Le serveur MCP fournit une recherche d’intégrations (`list_integrations`, `get_integration_docs`) mais **pas de** recherche dans la documentation. Utilisez Context7 à la place :

| ID de bibliothèque | Utilité |
|---|---|
| `/microsoft/aspire.dev` | Principal — guides, intégrations, référence CLI, déploiement |
| `/microsoft/aspire` | Code source du runtime — éléments internes de l’API, détails d’implémentation |
| `/communitytoolkit/aspire` | Intégrations communautaires — Go, Java, Node.js, Ollama |

### VS Code — utiliser Context7

La documentation de VS Code se trouve sur **code.visualstudio.com**, et non sur Learn.

| ID de bibliothèque | Utilité |
|---|---|
| `/websites/code_visualstudio` | Documentation utilisateur — paramètres, fonctionnalités, débogage, développement à distance |
| `/websites/code_visualstudio_api` | API d’extension — webviews, TreeViews, commandes, points de contribution |

### GitHub — utiliser Context7

La documentation de GitHub se trouve sur **docs.github.com** et **cli.github.com**.

| ID de bibliothèque | Utilité |
|---|---|
| `/websites/github_en` | Actions, API, dépôts, sécurité, administration, Copilot |
| `/websites/cli_github` | GitHub CLI (`gh`) commandes et options |

### Agent Framework — utiliser Learn MCP + Context7

Les tutoriels d’Agent Framework se trouvent sur learn.microsoft.com (utilisez `microsoft_docs_search`), mais le **dépôt GitHub** contient des détails au niveau de l’API qui devancent souvent la documentation publiée — en particulier la référence de l’API REST DevUI, les options CLI et l’intégration .NET.

| ID de bibliothèque | Utilité |
|---|---|
| `/websites/learn_microsoft_en-us_agent-framework` | Tutoriels — guides DevUI, traçage, orchestration de flux de travail |
| `/microsoft/agent-framework` | Détails de l’API — points de terminaison REST DevUI, options CLI, authentification, .NET `AddDevUI`/`MapDevUI` |

**Conseil DevUI:** Interrogez la source du site Learn pour les guides pratiques, puis la source du dépôt pour les détails précis de l’API (schémas de points de terminaison, configuration du proxy, jetons d’authentification).

---

## Configuration de Context7

Pour toute requête Context7, commencez par résoudre l’ID de bibliothèque (une seule fois par session):

1. Appelez `mcp_context7_resolve-library-id` avec le nom de la technologie
2. Appelez `mcp_context7_query-docs` avec l’ID de bibliothèque renvoyé et une requête précise

---

## Rédiger des requêtes efficaces

Soyez précis : indiquez la version, l’objectif et le langage :

```
# ❌ Too broad
"Azure Functions"
"agent framework"

# ✅ Specific
"Azure Functions Python v2 programming model"
"Cosmos DB partition key design best practices"
"GitHub Actions workflow_dispatch inputs matrix strategy"
"Aspire AddUvicornApp Python FastAPI integration"
"DevUI serve agents tracing OpenTelemetry directory discovery"
"Agent Framework workflow conditional edges branching handoff"
```

Incluez le contexte :
- **Version** si pertinent (`.NET 8`, `Aspire 13`, `VS Code 1.96`)
- **Objectif de la tâche** (`quickstart`, `tutorial`, `overview`, `limits`, `API reference`)
- **Langage** pour la documentation multilingue (`Python`, `TypeScript`, `C#`)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->