---
name: azure-openai-to-responses
license: MIT
description: 'Migrez les applications Python d’Azure OpenAI Chat Completions vers
  l’API Responses. Couvre la migration du client AzureOpenAI/AsyncAzureOpenAI vers
  le point de terminaison v1, le streaming, les outils, la sortie structurée, les
  échanges à plusieurs tours, l’authentification EntraID et les vérifications de compatibilité
  des modèles. Axé sur Python et spécifique à Azure OpenAI. À UTILISER POUR : migrer
  vers l’API Responses, passer de Chat Completions à Responses, openai responses,
  mettre à niveau le SDK openai, migration vers l’API Responses, passer de Completions
  à Responses, migration gpt-5, migration Azure OpenAI Python, passer de Chat Completions
  à Responses, passer du client AzureOpenAI au client OpenAI, mise à niveau Azure
  OpenAI Python. NE PAS UTILISER POUR : créer de nouvelles applications à partir de
  zéro (utilisez Responses directement), migrations Node/TypeScript/C#/Java/Go (cette
  compétence est réservée à Python), configuration de l’infrastructure Azure (utilisez
  azure-prepare), déploiement de modèles (utilisez microsoft-foundry).'
---
# Migrer des applications Python d’Azure OpenAI Chat Completions vers l’API Responses

> **CONSIGNES FAISANT AUTORITÉ — À SUIVRE À LA LETTRE**
>
> Cette compétence migre les bases de code Python utilisant Azure OpenAI Chat Completions
> vers l’API Responses unifiée. Suivez précisément ces instructions.
> N’improvisez pas de correspondances de paramètres et n’inventez pas de structures d’API.

---

## Déclencheurs

Activez cette compétence lorsque l’utilisateur souhaite :
- Migrer une application Python d’Azure OpenAI Chat Completions vers l’API Responses
- Mettre à niveau l’utilisation du SDK OpenAI en Python vers la forme la plus récente de l’API avec Azure OpenAI
- Préparer du code Python pour GPT-5 ou des modèles plus récents nécessitant Responses sur Azure
- Passer de `AzureOpenAI`/`AsyncAzureOpenAI` à un client standard `OpenAI`/`AsyncOpenAI` avec le point de terminaison v1
- Corriger les avertissements de dépréciation concernant les constructeurs `AzureOpenAI` ou `api_version`

---

## ⚠️ Compatibilité des modèles — À VÉRIFIER EN PREMIER

> **Avant la migration, vérifiez que votre déploiement Azure OpenAI prend en charge l’API Responses.**

### 1. Effectuer un test rapide de votre déploiement (le plus rapide)

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["AZURE_OPENAI_API_KEY"],
    base_url=f"{os.environ['AZURE_OPENAI_ENDPOINT'].rstrip('/')}/openai/v1/",
)

try:
    resp = client.responses.create(
        model=os.environ["AZURE_OPENAI_DEPLOYMENT"],
        input="ping",
        max_output_tokens=50,
        store=False,
    )
    print(f"✅ Deployment supports Responses API: {resp.output_text}")
except Exception as e:
    print(f"❌ Deployment does NOT support Responses API: {e}")
```

> **Remarque**: `max_output_tokens` a un **minimum de 16 jetons** sur Azure OpenAI. Les valeurs inférieures à 16 renvoient une erreur 400. Utilisez 50 ou plus pour les tests rapides.

Si cela renvoie une erreur 404, le modèle du déploiement ne prend pas encore en charge Responses — consultez la référence ci-dessous ou redéployez avec un modèle pris en charge.

### 2. Vérifier les modèles disponibles dans votre région (recommandé)

Exécutez l’outil intégré de compatibilité des modèles pour voir lesquels prennent en charge l’API Responses dans votre région :

```bash
python migrate.py models --subscription YOUR_SUB_ID --location YOUR_REGION
```

Cette requête interroge Azure ARM en direct et affiche une matrice de compatibilité — modèles prenant en charge Responses, les sorties structurées, les outils, etc. Utilisez `--filter gpt-5.1,gpt-5.2` pour affiner les résultats ou `--json` pour créer des scripts.

### 3. Référence complète de la prise en charge des modèles

- **Requête en direct**: `python migrate.py models` (voir ci-dessus — spécifique à la région et toujours à jour)
- **Parcourir la disponibilité**: [Tableau récapitulatif des modèles et disponibilité par région](https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure?tabs=global-standard-aoai%2Cglobal-standard&pivots=azure-openai#model-summary-table-and-region-availability)
- **Démarrage rapide et conseils**: **https://aka.ms/openai/start**

### ⚠️ Limitations des anciens modèles

> **AVERTISSEMENT**: Les anciens modèles (ceux antérieurs à `gpt-4.1`) peuvent ne pas prendre entièrement en charge toutes les fonctionnalités de l’API Responses.
>
> Limitations connues des anciens modèles :
> - **`reasoning` paramètre**: N’est pas pris en charge par de nombreux modèles sans raisonnement. Ne migrez `reasoning` que s’il était déjà présent dans le code d’origine.
> - **`seed` paramètre**: N’est pas du tout pris en charge par l’API Responses — supprimez-le de toutes les requêtes.
> - **Sortie structurée via `text.format`**: Les anciens modèles peuvent ne pas respecter `strict: true` les schémas JSON de manière fiable.
> - **Orchestration des outils**: GPT-5+ orchestre les appels d’outils dans le cadre du raisonnement interne. Les anciens modèles fonctionnent aussi avec Responses, mais ne bénéficient pas de cette intégration approfondie.
> - **Contraintes de température**: Lors de la migration vers `gpt-5`, le paramètre temperature doit être omis ou défini sur `1`. Les anciens modèles n’ont pas cette contrainte.

### Modèles de raisonnement de la série O (o1, o3-mini, o3, o4-mini)

Les modèles de la série O ont des contraintes de paramètres particulières. Lors de la migration d’applications ciblant ces modèles :

- **`temperature`**: Doit être `1` (ou omis). Les modèles de la série O n’acceptent pas d’autres valeurs.
- **`max_completion_tokens` → `max_output_tokens`**: Les applications qui utilisent le paramètre spécifique à Azure `max_completion_tokens` doivent passer à `max_output_tokens`. Définissez des valeurs élevées (4096+) car les jetons de raisonnement sont comptabilisés dans la limite.
- **`reasoning_effort`**: Si l’application utilise `reasoning_effort` (faible/moyen/élevé), conservez-le — l’API Responses prend en charge ce paramètre pour les modèles de la série O.
- **Comportement du streaming**: Les modèles de la série O peuvent mettre la sortie en mémoire tampon jusqu’à la fin du raisonnement avant d’émettre les événements de delta de texte. Le streaming fonctionne toujours, mais le premier `response.output_text.delta` peut arriver avec un délai plus long qu’avec les modèles GPT.
- **`top_p`**: N’est pas pris en charge par les modèles de la série O — supprimez-le s’il est présent.
- **Utilisation des outils**: Les modèles de la série O prennent en charge les outils via l’API Responses comme les modèles GPT, mais la qualité de l’orchestration des appels d’outils varie selon le modèle.

**Action — conseil proactif sur les modèles**: Pendant la phase d’analyse, vérifiez quel modèle l’application cible (noms des déploiements, variables d’environnement, configuration). Si le modèle est antérieur à `gpt-4.1` (pas gpt-4.1 ou ultérieur), informez l’utilisateur de manière proactive :
- La migration fonctionnera pour le texte simple, les conversations, le streaming et les outils avec le modèle actuel.
- Les modèles plus récents (`gpt-5.1`, `gpt-5.2`) offrent une meilleure orchestration des outils, un respect renforcé des sorties structurées, des capacités de raisonnement et une disponibilité interrégionale.
- L’utilisateur devrait envisager de mettre à niveau son déploiement lorsqu’il le souhaite — cela ne bloque pas la migration.

Ne bloquez pas et ne refusez pas la migration en fonction de la version du modèle. Le conseil est fourni à titre informatif.

### GitHub Models NE prend PAS en charge l’API Responses

> **GitHub Models (`models.github.ai`, `models.inference.ai.azure.com`) ne prend pas en charge l’API Responses.**

Si la base de code comporte un chemin de code GitHub Models (recherchez `base_url` pointant vers `models.github.ai` ou `models.inference.ai.azure.com`), **supprimez-le entièrement** pendant la migration. L’API Responses nécessite Azure OpenAI, OpenAI ou un point de terminaison local compatible (par exemple, Ollama avec prise en charge de Responses).

Action pendant l’analyse :
- Signalez tout chemin de code GitHub Models à supprimer.

---

## Migration des frameworks

De nombreuses applications utilisent des frameworks de niveau supérieur reposant sur OpenAI. Lors de leur migration, l’API propre au framework change — pas seulement les appels OpenAI sous-jacents.

### Microsoft Agent Framework (MAF)

**Vérifiez d’abord votre version de MAF** — la migration dépend du fait que vous utilisiez MAF 1.0.0+ ou une version bêta antérieure à 1.0.0/rc.

#### MAF 1.0.0+ (agent-framework-openai >= 1.0.0)

`OpenAIChatClient` **utilise déjà l’API Responses** — aucune migration n’est nécessaire. Si la base de code utilise l’ancien `OpenAIChatCompletionClient` (qui utilise `chat.completions.create`), remplacez-le par `OpenAIChatClient`.

| Avant | Après |
|--------|-------|
| `from agent_framework.openai import OpenAIChatCompletionClient` | `from agent_framework.openai import OpenAIChatClient` |
| `OpenAIChatCompletionClient(...)` | `OpenAIChatClient(...)` |

Pour vérifier votre version : `python -c "import agent_framework_openai; print(agent_framework_openai.__version__)"`

#### MAF antérieur à 1.0.0 (versions bêta/versions candidates)

Dans les versions de MAF antérieures à 1.0.0, `OpenAIChatClient` utilisait Chat Completions. Mettez à niveau vers `agent-framework-openai>=1.0.0` où `OpenAIChatClient` utilise l’API Responses par défaut.

Aucune autre modification n’est nécessaire — les API `Agent` et des outils restent les mêmes.

### LangChain (`langchain-openai`)

Ajoutez `use_responses_api=True` à `ChatOpenAI()`. Mettez également à jour l’accès à la réponse, de `.content` à `.text`.

| Avant | Après |
|--------|-------|
| `ChatOpenAI(model=..., base_url=..., api_key=...)` | `ChatOpenAI(model=..., base_url=..., api_key=..., use_responses_api=True)` |
| `result['messages'][-1].content` | `result['messages'][-1].text` |

Pour consulter des exemples de code complets avant/et après, voir [cheat-sheet.md](./references/cheat-sheet.md).

---

## Conseils de migration du frontend

> **L’API Responses concerne le serveur.** Migrez votre backend Python ; le contrat HTTP du frontend doit rester inchangé, sauf si votre backend ne fait que transmettre les requêtes — dans ce cas, envisagez d’adopter la forme de requête Responses pour éliminer une couche de traduction. Si le frontend appelle directement OpenAI avec une clé côté client, déplacez d’abord ces appels vers un backend.

### `@microsoft/ai-chat-protocol` dépréciation

Le package `@microsoft/ai-chat-protocol` npm est obsolète et doit être remplacé par [`ndjson-readablestream`](https://www.npmjs.com/package/ndjson-readablestream). Si vous le trouvez dans un frontend :

1. Remplacez la balise de script CDN :
   ```html
   <!-- Before -->
   <script src="https://cdn.jsdelivr.net/npm/@microsoft/ai-chat-protocol@.../dist/iife/index.js"></script>
   <!-- After -->
   <script src="https://cdn.jsdelivr.net/npm/ndjson-readablestream@1.0.7/dist/ndjson-readablestream.umd.js"></script>
   ```
2. Supprimez l’instanciation de `AIChatProtocolClient` instanciation (`new ChatProtocol.AIChatProtocolClient("/chat")`).
3. Remplacez `client.getStreamedCompletion(messages)` par un appel direct `fetch()` au point de terminaison de streaming du backend.
4. Remplacez `for await (const response of result)` par `for await (const chunk of readNDJSONStream(response.body))`.
5. Mettez à jour l’accès aux propriétés, de `response.delta.content` / `response.error` à `chunk.delta.content` / `chunk.error`.

---

## Objectifs

- Répertorier tous les points d’appel Python qui utilisent Chat Completions ou Completions héritées avec Azure OpenAI.
- Proposer un plan de migration et un ordre d’exécution pour la base de code Python.
- Appliquer des modifications sûres et minimales pour passer à l’API Responses.
- Mettre à jour les appelants afin qu’ils consomment le schéma de sortie Responses ; aucun adaptateur de compatibilité ascendante.
- Exécuter les tests/et les linters ; corriger les régressions triviales introduites par la migration.
- Préparer de petits ensembles de modifications faciles à examiner et fournir un résumé final avec les différences (ne pas valider les modifications).

---

## Garde-fous

- Ne modifier que les fichiers situés dans l’espace de travail Git. Ne jamais écrire en dehors de celui-ci.
- Ne pas conserver de mécanismes de compatibilité ascendante ; migrer le code vers la nouvelle forme d’API.
- Ne pas laisser de commentaires de transition/obsolètes ni de fichiers de sauvegarde.
- Préserver la sémantique du streaming s’il était utilisé auparavant ; sinon, utiliser le mode sans streaming.
- Demander l’approbation avant d’exécuter des commandes ou des appels réseau si le mode d’approbation est activé.
- Ne pas exécuter `git add`/`git commit`/`git push`; produire uniquement des modifications dans l’arborescence de travail.

---

## Étape 0 : migration du client Azure OpenAI (Prérequis)

Si la base de code utilise `AzureOpenAI` ou `AsyncAzureOpenAI` des constructeurs, migrez d’abord vers les constructeurs `OpenAI` / `AsyncOpenAI` standard. Les constructeurs spécifiques à Azure sont obsolètes dans `openai>=1.108.1`.

### Pourquoi utiliser le chemin d’API v1 ?

Le nouveau point de terminaison `/openai/v1` utilise le client standard `OpenAI()` à la place de `AzureOpenAI()`, ne nécessite aucun paramètre `api_version` et fonctionne de la même manière avec OpenAI et Azure OpenAI. Le même code client est pérenne — aucune gestion de version n’est nécessaire.

### Modifications clés

| Avant | Après |
|--------|-------|
| `AzureOpenAI` | `OpenAI` |
| `AsyncAzureOpenAI` | `AsyncOpenAI` |
| `azure_endpoint` | `base_url` |
| `azure_ad_token_provider` | `api_key` |
| `api_version=...` | Supprimer entièrement |

### Liste de vérification du nettoyage

- Supprimez l’argument `api_version` de la construction du client.
- Supprimez les variables d’environnement `AZURE_OPENAI_VERSION` / `AZURE_OPENAI_API_VERSION` de `.env`, des paramètres de l’application et des fichiers d’infrastructure Bicep./Renommez
- dans `AZURE_OPENAI_CLIENT_ID` → `AZURE_CLIENT_ID` , les paramètres de l’application, l’infrastructure Bicep `.env`et les fichiers de test/selon la convention standard du SDK Azure Identity (convention standard du SDK Azure Identity).
- Assurez-vous que `openai>=1.108.1` dans `requirements.txt` ou `pyproject.toml`.

### Migration des variables d’environnement

| Ancienne variable d’environnement | Action | Remarques |
|-------------|--------|-------|
| `AZURE_OPENAI_VERSION` | **Supprimer** | Aucun `api_version` n’est nécessaire avec le point de terminaison v1 |
| `AZURE_OPENAI_API_VERSION` | **Supprimer** | Identique à ci-dessus |
| `AZURE_OPENAI_CLIENT_ID` | **Renommer** → `AZURE_CLIENT_ID` | Convention standard du SDK Azure Identity pour `ManagedIdentityCredential(client_id=...)` |
| `AZURE_OPENAI_ENDPOINT` | **Conserver** | Toujours nécessaire pour la construction de `base_url` construction |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | **Conserver** | Utilisé comme paramètre `model` dans `responses.create` |
| `AZURE_OPENAI_API_KEY` | **Conserver** | Utilisé comme `api_key` pour l’authentification par clé |

Pour des exemples de configuration du client (synchrone, asynchrone, EntraID, clé API, multi-tenant), consultez [cheat-sheet.md](./references/cheat-sheet.md).

---

## Étape 1 : détecter les points d’appel hérités

Exécutez le script [detect_legacy.py](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py) pour trouver tous les points d’appel nécessitant une migration :

```bash
python skills/azure-openai-to-responses/scripts/detect_legacy.py .
```

Vous pouvez aussi exécuter ces recherches manuellement — chaque résultat doit être migré :

```bash
# Legacy API calls (must rewrite)
rg "chat\.completions\.create"
rg "ChatCompletion\.create"
rg "Completion\.create"

# Deprecated Azure client constructors (must replace)
rg "AzureOpenAI\("
rg "AsyncAzureOpenAI\("

# Response shape access patterns (must update)
rg "choices\[0\]\.message\.content"
rg "choices\[0\]\.delta\.content"
rg "choices\[0\]\.message\.function_call"
rg "choices\[0\]\.message\.tool_calls"

# Tool definitions in old nested format (must flatten)
rg '"function":\s*{\s*"name"'
rg "pydantic_function_tool"

# Tool results in old format (must convert to function_call_output)
rg '"role":\s*"tool"'
rg '"tool_call_id"'

# Deprecated parameters (must remove or rename)
rg "response_format"
rg "max_tokens\b"        # rename to max_output_tokens
rg "['\"]seed['\"]"      # remove entirely

# Deprecated env vars (clean up)
rg "AZURE_OPENAI_API_VERSION|AZURE_OPENAI_VERSION"
rg "AZURE_OPENAI_CLIENT_ID"  # should be AZURE_CLIENT_ID

# GitHub Models endpoints (must remove — Responses API not supported)
rg "models\.github\.ai|models\.inference\.ai\.azure"

# Framework-level legacy patterns (must update)
rg "OpenAIChatCompletionClient"  # MAF 1.0.0+: replace with OpenAIChatClient
rg "ChatOpenAI\(" | grep -v "use_responses_api"  # LangChain: needs use_responses_api=True

# Test infrastructure (must update)
rg "ChatCompletionChunk|AsyncCompletions\.create" tests/
rg "_azure_ad_token_provider" tests/
rg "prompt_filter_results|content_filter_results" tests/
rg "choices\[0\]" tests/

# Content filter error body access (must update — structure changed)
rg 'innererror.*content_filter_result|error\.body\["innererror"\]'
rg "content_filter_result\[" # old singular form — now content_filter_results (plural) inside content_filters array

# Raw HTTP calls to Chat Completions endpoint (must update URL)
rg "/openai/deployments/.*/chat/completions"
rg "api-version="
```

### Heuristiques (détecter et réécrire)

- **Client Chat Completions**: `client.chat.completions.create` → `client.responses.create(...)`.
- **Constructeurs de client Azure**: `AzureOpenAI(...)` → `OpenAI(base_url=..., api_key=...)`.
- **Outils**: convertissez les définitions d’outils d’appel de fonction du format imbriqué (`{"type": "function", "function": {"name": ...}}`) au format Responses à plat (`{"type": "function", "name": ...}`); utilisez `tool_choice`; renvoyez les résultats des outils sous forme d’éléments `{"type": "function_call_output", "call_id": ..., "output": ...}` items (et non `{"role": "tool", ...}`).
- **Allers-retours des outils**: lorsque le modèle renvoie des appels de fonction, ajoutez `response.output` éléments à la conversation (et non un `{"role": "assistant", "tool_calls": [...]}` dict), puis ajoutez `function_call_output` éléments pour chaque résultat.
- **Exemples d’outils en few-shot**: si la conversation contient des exemples codés en dur d’appels d’outils, convertissez-les en `{"type": "function_call", "id": "fc_...", "call_id": "fc_...", ...}` + `{"type": "function_call_output", ...}` éléments. Les identifiants doivent commencer par `fc_`.
- **`pydantic_function_tool()`**: cet assistant génère toujours l’ancien format imbriqué et n’est **pas compatible** avec `responses.create()`. Remplacez-le par des définitions d’outils manuelles ou un wrapper d’aplatissement.
- **Plusieurs tours**: conservez l’historique de la conversation dans l’application ; transmettez les tours précédents via `input` éléments.
- **Formatage**: remplacez le `response_format` par `text.format` dans Responses. Forme canonique : `text={"format": {"type": "json_schema", "name": "Output", "strict": True, "schema": {...}}}`.
- **Éléments de contenu**: remplacez Chat `content[].type: "text"` par Responses `content[].type: "input_text"` pour les tours utilisateur/et système.
- **Éléments de contenu image**: remplacez Chat `content[].type: "image_url"` par Responses `content[].type: "input_image"`. Le `image_url` champ passe d’un objet imbriqué `{"url": "..."}` à une chaîne plate. Consultez l’aide-mémoire pour voir des exemples avant/et après.
- **Effort de raisonnement**: **ne migrez `reasoning` que s’il existe déjà dans le code d’origine**.
- **Gestion des erreurs de filtrage du contenu**: la structure du corps de l’erreur a changé. Chat Completions utilisait `error.body["innererror"]["content_filter_result"]` (le singulier); l’API Responses utilise `error.body["content_filters"][0]["content_filter_results"]` (le pluriel, dans un tableau). Le code qui accède à `innererror` provoquera une `KeyError`. Réécrivez-le pour utiliser le nouveau chemin.
- **Appels HTTP bruts**: si l’application appelle directement l’API REST Azure OpenAI (via `requests`, `httpx`, etc.) en utilisant `/openai/deployments/{name}/chat/completions?api-version=...`, réécrivez pour utiliser `/openai/v1/responses`. Le corps de la requête change : `messages` → `input`, ajoutez `max_output_tokens` et `store: false`, supprimez le paramètre de requête `api-version` . Le corps de la réponse change : `choices[0].message.content` → `output[0].content[0].text` (remarque : `output_text` est une propriété pratique du SDK, absente du JSON REST brut).

---

## Étape 2 : appliquer la migration

### Notes de migration (Chat Completions → Responses)

- **Pourquoi migrer**: Responses est l’API unifiée pour le texte, les outils et le streaming ; Chat Completions est une API héritée. Avec GPT-5, Responses est nécessaire pour obtenir les meilleures performances.
- **HTTP**: Le point de terminaison Azure passe de `/openai/deployments/{name}/chat/completions` à `/openai/v1/responses`.
- **Champs**: `messages` → `input`, `max_tokens` → `max_output_tokens`. `temperature` reste inchangé.
- **Formatage**: `response_format` → `text.format` avec un objet approprié.
- **Éléments de contenu**: Remplacez Chat `content[].type: "text"` par Responses `content[].type: "input_text"` pour les tours système/et utilisateur.
- **Éléments de contenu image**: Remplacez Chat `content[].type: "image_url"` par Responses `content[].type: "input_image"`. Aplatissez le `image_url` champ, qui passe de `{"image_url": {"url": "..."}}` à `{"image_url": "..."}` (une simple chaîne — soit une URL HTTPS, soit un URI de `data:image/...;base64,...` données).

### Référence de correspondance des paramètres

| Chat Completions | API Responses |
|-----------------|---------------|
| `prompt` | `input` |
| `messages` | `input` (tableau d’éléments) |
| `max_tokens` | `max_output_tokens` |
| `response_format` | `text.format` (objet) |
| `temperature` | `temperature` (inchangé) |
| `stop` | `stop` (inchangé) |
| `frequency_penalty` | `frequency_penalty` (inchangé) |
| `presence_penalty` | `presence_penalty` (inchangé) |
| `tools` / appel de fonction | `tools` (inchangé) |
| `seed` | **Supprimer** (non pris en charge) |
| `store` | `store` (défini sur `false`) |
| `content[].type: "text"` | `content[].type: "input_text"` |
| `content[].type: "image_url"` | `content[].type: "input_image"` |
| `"image_url": {"url": "..."}` | `"image_url": "..."` (chaîne plate) |

Pour des exemples de code complets avant/et après, consultez [cheat-sheet.md](./references/cheat-sheet.md).

Pour la migration de l’infrastructure de test ((simulations, instantanés, assertions)), consultez [test-migration.md](./references/test-migration.md).

Pour résoudre les erreurs et connaître les pièges à éviter, consultez [troubleshooting.md](./references/troubleshooting.md).

---

## Conservation des données et état

- Définissez `store: false` sur toutes les requêtes Responses.
- Ne vous fiez pas aux identifiants des messages précédents ni au contexte stocké sur le serveur ; gérez l’état côté client et réduisez au minimum les métadonnées.

---

## Critères d’acceptation

### Conditions de validation au niveau du code (toutes doivent être satisfaites)

- [ ] Aucune occurrence de `rg "chat\.completions\.create|ChatCompletion\.create|Completion\.create"` dans les fichiers migrés.
- [ ] Aucune occurrence de `rg "AzureOpenAI\(|AsyncAzureOpenAI\("` — tous les constructeurs utilisent `OpenAI`/`AsyncOpenAI` avec le point de terminaison v1.
- [ ] Aucune occurrence de `rg "models\.github\.ai|models\.inference\.ai\.azure"` — les chemins de code GitHub Models ont été supprimés.
- [ ] Aucune occurrence de `rg "OpenAIChatCompletionClient"` — le code MAF 1.0.0+ utilise `OpenAIChatClient` (qui utilise l’API Responses). Pour les versions antérieures à 1.0.0, effectuez la mise à niveau vers `agent-framework-openai>=1.0.0`.
- [ ] Tous les appels `ChatOpenAI(...)` incluent `use_responses_api=True`.
- [ ] Aucune occurrence de `rg "choices\[0\]"` — tous les accès aux réponses utilisent `resp.output_text` ou le schéma de sortie Responses.
- [ ] Aucun `response_format` au niveau supérieur ; toutes les sorties structurées utilisent `text={"format": {...}}`.
- [ ] `openai>=1.108.1` et `azure-identity` dans `requirements.txt` ou `pyproject.toml`; les dépendances ont été réinstallées.
- [ ] `store=False` défini sur chaque appel `responses.create` de
- [ ] Aucun `api_version` dans la construction du client ; `AZURE_OPENAI_API_VERSION` supprimé des fichiers d’environnement et de l’infrastructure.

### Conditions de validation de l’infrastructure de test (toutes doivent être satisfaites)

- [ ] Aucune occurrence de `rg "ChatCompletionChunk|AsyncCompletions\.create|chat\.completions" tests/`.
- [ ] Aucune occurrence de `rg "_azure_ad_token_provider" tests/` — assertions mises à jour pour vérifier `isinstance(client, AsyncOpenAI)` ou `base_url`.
- [ ] Aucune occurrence de `rg "prompt_filter_results|content_filter_results" tests/` — simulations de filtres spécifiques à Azure supprimées.
- [ ] Les données de simulation utilisent `kwargs.get("input")` et non `kwargs.get("messages")`.
- [ ] Les instantanés et les / fichiers de référence sont mis à jour pour refléter la forme du streaming Responses (aucun `choices[0]`, `function_call`, `logprobs`, etc.).
- [ ] `pytest` réussit sans aucun échec après toutes les mises à jour des tests.

### Conditions de validation comportementale (à vérifier manuellement ou au moyen d’un banc de test)

- [ ] **Complétion de base**: non diffusée en continu `responses.create` renvoie un `output_text`.
- [ ] **Parité du streaming**: si le code d’origine utilisait le streaming, le code migré diffuse les résultats et produit des `response.output_text.delta` événements avec des deltas non vides.
- [ ] **Sortie structurée**: en cas d’utilisation de `text.format` avec `json_schema`, `json.loads(resp.output_text)` fonctionne et respecte le schéma.
- [ ] **Boucle d’appel d’outils**: si des outils sont utilisés, le modèle émet des appels d’outils, l’application les exécute et la requête de suivi renvoie une réponse finale `output_text` (aucune boucle infinie).
- [ ] **Parité asynchrone**: si `AsyncAzureOpenAI` était utilisé, `AsyncOpenAI` une fonctionnalité équivalente fonctionne avec `await`.
- [ ] **Taux d’erreur**: aucune nouvelle erreur 400 ou/401/404 par rapport à la référence avant migration.

### Livrables

- Le résumé inclut les fichiers modifiés, les nombres de points d’appel hérités avant/et après, ainsi que les prochaines étapes.
- Les modifications se limitent aux changements dans l’arborescence de travail (aucun commit).

---

## Versions requises du SDK

| Package | Version minimale |
|---------|----------------|
| `openai` | `>=1.108.1` |
| `azure-identity` | Dernière version (pour l’authentification EntraID) |

---

## Références

- [Aide-mémoire — tous les extraits de code](./references/cheat-sheet.md)
- [Migration des tests — simulations, instantanés, assertions](./references/test-migration.md)
- [Dépannage — erreurs, tableau des risques, pièges à éviter](./references/troubleshooting.md)
- [detect_legacy.py — analyseur automatisé](../../../../../.agents/skills/azure-openai-to-responses/scripts/detect_legacy.py)
- [Kit de démarrage Azure OpenAI](https://aka.ms/openai/start)
- [Documentation de l’API Responses Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/responses)
- [Cycle de vie des versions de l’API Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/api-version-lifecycle?view=foundry-classic&tabs=python#api-evolution)
- [Référence de l’API Responses OpenAI](https://platform.openai.com/docs/api-reference/responses)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->