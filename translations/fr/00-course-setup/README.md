# Configuration du cours

## Introduction

Cette leçon explique comment exécuter les exemples de code de ce cours.

## Rejoindre les autres apprenants et obtenir de l’aide

Avant de cloner votre dépôt, rejoignez le [canal Discord AI Agents For Beginners](https://aka.ms/ai-agents/discord) pour obtenir de l’aide sur la configuration, poser des questions sur le cours ou échanger avec d’autres apprenants.

## Cloner ou forker ce dépôt

Pour commencer, clonez ou forkez le dépôt GitHub. Vous disposerez ainsi de votre propre version du contenu du cours pour exécuter, tester et modifier le code!

Pour cela, cliquez sur le lien permettant de <a href="https://github.com/microsoft/ai-agents-for-beginners/fork" target="_blank">forker le dépôt</a>

Vous devriez maintenant disposer de votre propre fork de ce cours à l’adresse suivante :

![Dépôt forké](../../../translated_images/fr/forked-repo.33f27ca1901baa6a.webp)

### Clone superficiel (recommandé pour l’atelier / Codespaces)

  >Le dépôt complet peut être volumineux (~3 Go) si vous téléchargez tout l’historique et tous les fichiers. Si vous participez uniquement à l’atelier ou n’avez besoin que de quelques dossiers de leçons, un clone superficiel (ou un clone sélectif) nécessite un téléchargement bien moins important.

#### Clone superficiel rapide — historique minimal, tous les fichiers

Remplacez `<your-username>` dans les commandes ci-dessous par l’URL de votre fork (ou par l’URL du dépôt source si vous préférez).

Pour cloner uniquement le dernier commit (téléchargement réduit):

```bash
git clone --depth 1 https://github.com/<your-username>/ai-agents-for-beginners.git
```

Pour cloner une branche spécifique :

```bash
git clone --depth 1 --branch <branch-name> https://github.com/<your-username>/ai-agents-for-beginners.git
```

#### Clone partiel (sélectif) — blobs minimaux et dossiers sélectionnés uniquement

Cette méthode utilise un clone partiel et sparse-checkout (nécessite Git 2.25 ou version ultérieure ; une version récente de Git prenant en charge le clonage partiel est recommandée):

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/<your-username>/ai-agents-for-beginners.git
```

Accédez au dossier du dépôt :

```bash
cd ai-agents-for-beginners
```

Indiquez ensuite les dossiers que vous souhaitez obtenir (l’exemple ci-dessous présente deux dossiers):

```bash
git sparse-checkout set 00-course-setup 01-intro-to-ai-agents
```

Après avoir cloné et vérifié les fichiers, si vous n’avez besoin que des fichiers et souhaitez libérer de l’espace (sans conserver l’historique Git), supprimez les métadonnées du dépôt (💀irréversible — vous perdrez toutes les fonctionnalités Git):

```bash
# zsh/bash
rm -rf .git
```

```powershell
# PowerShell
Remove-Item -Recurse -Force .git
```

#### Utiliser GitHub Codespaces (recommandé pour éviter les téléchargements volumineux en local)

- Créez un Codespace pour ce dépôt via l’ [interface GitHub](https://github.com/codespaces).  

- Dans le terminal du Codespace nouvellement créé, exécutez l’une des commandes de clonage superficiel/sélectif ci-dessus pour ne récupérer que les dossiers de leçons nécessaires dans l’espace de travail du Codespace.
- Facultatif : après le clonage dans Codespaces, supprimez .git pour récupérer davantage d’espace (voir les commandes de suppression ci-dessus).
- Remarque : si vous préférez ouvrir directement le dépôt dans Codespaces (sans clonage supplémentaire), sachez que Codespaces construira l’environnement devcontainer et pourra tout de même provisionner plus de ressources que nécessaire.

#### Conseils

- Remplacez toujours l’URL de clonage par celle de votre fork si vous souhaitez modifier/committer.
- Si vous avez besoin ultérieurement de plus d’historique ou de fichiers, vous pouvez les récupérer ou ajuster sparse-checkout pour inclure des dossiers supplémentaires.

## Exécuter le code

Ce cours propose une série de notebooks Jupyter que vous pouvez exécuter pour acquérir une expérience pratique de la création d’agents IA.

Les notebooks Foundry utilisent **Microsoft Agent Framework (MAF)**. `FoundryChatClient` envoie des requêtes à l’ **API Responses de votre projet Foundry**. L’agent et ses outils Python s’exécutent dans le noyau ; l’appel de `as_agent()` ne publie pas d’agent hébergé.

Les instructions ci-dessous s’appliquent aux notebooks `*-python-agent-framework.ipynb` . Les autres exemples Python, notamment les notebooks distincts Azure OpenAI et ceux utilisant des modèles locaux, ont leurs propres prérequis.

## Prérequis

- Python 3.12 ou version ultérieure
  - **REMARQUE**: Si Python 3.12 n’est pas installé, veillez à l’installer. Créez ensuite votre environnement virtuel avec python3.12 pour que les bonnes versions indiquées dans le fichier requirements.txt soient installées.
  
    >Exemple

    Créez le répertoire de l’environnement virtuel Python :

    ```bash
    python -m venv venv
    ```

    Activez ensuite l’environnement virtuel selon votre système :

    ```bash
    # zsh/bash
    source venv/bin/activate
    ```
  
    ```dos
    # Command Prompt for Windows
    venv\Scripts\activate
    ```

- .NET 10 ou version ultérieure : pour les exemples de code utilisant .NET, veillez à installer [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) ou une version ultérieure. Vérifiez ensuite la version installée du SDK .NET :

    ```bash
    dotnet --list-sdks
    ```

- **Azure CLI** — Nécessaire pour l’authentification. Installez-le depuis [aka.ms/installazurecli](https://aka.ms/installazurecli).
- **Abonnement Azure** — Pour accéder à Microsoft Foundry et à Microsoft Foundry Agent Service.
- **Projet Microsoft Foundry** — Un projet avec un modèle déployé (par exemple, `gpt-5-mini`). Voir l’ [étape 1](#step-1-create-a-microsoft-foundry-project) ci-dessous.

Nous avons inclus un fichier `requirements.txt` à la racine de ce dépôt, qui contient tous les packages Python nécessaires à l’exécution des exemples de code.

Vous pouvez les installer en exécutant la commande suivante dans votre terminal, à la racine du dépôt :

```bash
pip install -r requirements.txt
```

Nous recommandons de créer un environnement virtuel Python pour éviter les conflits et les problèmes.

## Configurer VSCode

Assurez-vous d’utiliser la bonne version de Python dans VSCode.

![image](https://github.com/user-attachments/assets/a85e776c-2edb-4331-ae5b-6bfdfb98ee0e)

## Configurer Microsoft Foundry et Microsoft Foundry Agent Service

### Étape 1 : créer un projet Microsoft Foundry

Vous avez besoin d’un **projet** Microsoft Foundry avec un modèle déployé pour exécuter les notebooks. Si vous avez déjà accès à un tel projet, passez à l’étape 2. Sinon, créez le projet dans l’expérience Microsoft Foundry actuelle ; aucun hub n’est nécessaire.

1. Accédez à [ai.azure.com](https://ai.azure.com) et connectez-vous avec votre compte Azure.
2. Sélectionnez **Créer un projet** et suivez les instructions pour créer votre projet.
3. Dans le projet, accédez à **Créer** → **Modèles**, sélectionnez un modèle pris en charge et déployez-le.

### Étape 2 : récupérer le point de terminaison du projet et le nom du déploiement du modèle

Dans votre projet sur le portail Microsoft Foundry :

- **Point de terminaison du projet** — Accédez à la page **Vue d’ensemble** et copiez l’URL du point de terminaison.

![Chaîne de connexion du projet](../../../translated_images/fr/project-endpoint.8cf04c9975bbfbf1.webp)

- **Nom du déploiement du modèle** — Accédez à **Créer** → **Modèles**, sélectionnez votre modèle déployé et notez son nom de déploiement.

### Étape 3 : se connecter à Azure avec `az login`

Exécutez `az login` dans un terminal **sur la machine ou dans le Codespace qui exécute votre noyau Jupyter**. Choisissez l’abonnement contenant le projet de l’étape 1.

#### Comptes Microsoft personnels

Un compte Microsoft personnel (tel que `@hotmail.com` ou `@outlook.com`) associé à un abonnement Azure gratuit ou à paiement à l’utilisation peut utiliser ces notebooks. Vous **n’avez pas** besoin d’un compte professionnel ou scolaire ni d’un nouveau locataire. Votre abonnement est déjà associé à un locataire Microsoft Entra, souvent appelé **Default Directory**. Vous avez toujours besoin d’un déploiement de modèle et d’un quota disponibles ; les appels au modèle peuvent entraîner des frais.

Dans le portail Azure, basculez vers l’annuaire contenant votre abonnement et copiez **Microsoft Entra ID → Vue d’ensemble → ID du locataire**. Si le bon abonnement est déjà sélectionné dans l’interface CLI, `az account show --query tenantId -o tsv` renvoie le même ID. Remplacez les espaces réservés ci-dessous (y compris les chevrons):

```azurecli
az login --tenant "<tenant-id>"
az account set --subscription "<subscription-id>"
```

> **Pourquoi `az login`?** Ces notebooks utilisent `AzureCliCredential` afin d’employer l’identité CLI que vous avez choisie, et non un autre compte mis en cache par votre éditeur. Aucune clé API de modèle n’est nécessaire. Normalement, vous ne devez **pas** transmettre `--scope`: le SDK demande un jeton pour le service. Si la CLI vous demande explicitement de vous reconnecter pour l’audience Foundry, utilisez `az login --tenant "<tenant-id>" --scope https://ai.azure.com/.default`. Conservez le préfixe `https://` .

#### Donner à l’apprenant accès au projet

Pour exécuter ces notebooks avec un déploiement existant, utilisez le rôle **Foundry User** (anciennement **Azure AI User**) sur le **projet Foundry**, ou des autorisations équivalentes sur le plan de données, héritées de sa ressource parente. Ce rôle permet l’inférence dans le projet et la création d’agents. L’autorisation de consulter ou de gérer la ressource Azure ne donne pas à elle seule accès au plan de données. La création d’un projet et le déploiement d’un modèle à l’étape 1 sont des tâches administratives distinctes.

Dans le **Contrôle d’accès (IAM)**, du projet, vérifiez l’accès de l’apprenant avant d’ajouter un rôle. Si nécessaire, demandez à une personne autorisée à attribuer des rôles à cette étendue (par exemple, un **Owner** à cette étendue) d’exécuter la commande suivante. Utilisez l’ **ID d’objet utilisateur de l’apprenant dans le locataire du projet**, et non son adresse e-mail, son ID de locataire ou son ID d’abonnement. L’apprenant peut l’obtenir après connexion avec `az ad signed-in-user show --query id -o tsv`. Copiez l’ **ID de ressource** (se terminant par `/accounts/<account>/projects/<project>`) Azure complet du projet depuis ses propriétés dans le portail ; ce **n’est pas** le point de terminaison HTTPS.

```azurecli
az role assignment create --assignee-object-id "<learner-object-id>" --assignee-principal-type User --role "53ca6127-db72-4b80-b1b0-d745d6d5456d" --scope "<project-resource-id>" --output none
```

Il s’agit de l’ID de rôle stable recommandé dans [Microsoft Learn : contrôle d’accès en fonction du rôle pour Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry). Patientez quelques minutes pour qu’une nouvelle attribution prenne effet.

### Étape 4 : créer votre fichier `.env` personnel

Copiez le fichier d’exemple :

```bash
# zsh/bash
cp .env.example .env
```

```powershell
# PowerShell
Copy-Item .env.example .env
```

Ouvrez `.env` et renseignez ces deux valeurs :

```env
AZURE_AI_PROJECT_ENDPOINT=https://<your-foundry-account>.services.ai.azure.com/api/projects/<your-project-name>
AZURE_AI_MODEL_DEPLOYMENT_NAME=gpt-5-mini
```

| Variable | Où la trouver |
|----------|-----------------|
| `AZURE_AI_PROJECT_ENDPOINT` | Portail Foundry → votre projet → page **Vue d’ensemble** du projet |
| `AZURE_AI_MODEL_DEPLOYMENT_NAME` | Portail Foundry → **Créer** → **Modèles** → nom du déploiement de votre modèle déployé |
| `AZURE_TENANT_ID` (facultatif) | Définissez l’ID du locataire de l’étape 3 pour limiter les demandes de jetons à l’annuaire du projet. Ne renseignez pas cette valeur pour utiliser l’annuaire CLI actif. |

C’est tout pour la plupart des leçons! Les notebooks s’authentifieront automatiquement via votre session `az login` .

### Étape 5 : installer les dépendances Python

```bash
pip install -r requirements.txt
```

Exécutez cette commande dans l’environnement virtuel créé précédemment, puis sélectionnez cet environnement comme noyau Jupyter du notebook.

### Vérifier votre configuration

- [ ] Exécutez `az account show` dans l’environnement du noyau. Vérifiez `tenantId` et l’abonnement `id` par rapport à l’annuaire et à l’abonnement affichés pour le projet Foundry dans le portail Azure.
- [ ] Exécutez `az account get-access-token --resource https://ai.azure.com --query expires_on -o tsv`. Un horodatage indique qu’Entra a émis un jeton Foundry ; la requête évite d’afficher le jeton lui-même. Cela ne vérifie **pas** les autorisations du projet.
- [ ] Ouvrez la ressource Foundry et le projet de cet abonnement. Comparez son **Vue d’ensemble → Point de terminaison du projet** avec `AZURE_AI_PROJECT_ENDPOINT` dans votre fichier `.env`, y compris le nom d’hôte du compte et `/api/projects/<project-name>`. Vérifiez le nom du déploiement dans ce même projet. L’URL seule ne permet pas d’identifier l’abonnement ou le locataire.
- [ ] Après `az login`, `az account set` ou une modification de `.env` , redémarrez le noyau Jupyter, puis exécutez le notebook à partir de la première cellule. Les vérifications préalables contrôlent la configuration et l’obtention du jeton ; la première exécution de l’agent vérifie l’accès au service. Ne partagez pas de jetons ni de données de compte non masquées lorsque vous demandez de l’aide.

## Configuration facultative : Foundry IQ (Azure AI Search ; leçons 5 et 16)

Les leçons 5 et 16 utilisent par défaut une **base de connaissances en mémoire** . La leçon 5 ne contacte jamais de service Search. La leçon 16 ne bascule vers un index existant que lorsque **les deux variables** `AZURE_SEARCH_SERVICE_ENDPOINT` et `AZURE_SEARCH_API_KEY` sont définies. Elle interroge uniquement l’index ; utilisez donc une **clé de requête**, et non une clé d’administration. Consultez les [prérequis de la leçon 16](../16-deploying-scalable-agents/README.md#prerequisites) pour connaître les champs de l’index.

Les étapes RBAC ci-dessous s’appliquent au guide distinct de création d’index et à votre propre code. Ignorez-les pour les notebooks des leçons ; elles n’activent pas Search sans clé dans la leçon 16.

1. **Activez le contrôle d’accès en fonction du rôle** sur votre service de recherche :

    ```bash
    az search service update --name <service-name> --resource-group <resource-group> --auth-options aadOrApiKey
    ```

2. **Attribuez-vous les rôles requis** (créer/charger des index et effectuer des requêtes):

    ```bash
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Service Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    az role assignment create --assignee <your-user-or-principal-id> --role "Search Index Data Contributor" --scope $(az search service show -g <resource-group> -n <service-name> --query id -o tsv)
    ```

3. **Ajoutez le point de terminaison** à votre fichier `.env` :

| Variable | Où la trouver |
|----------|-----------------|
| `AZURE_SEARCH_SERVICE_ENDPOINT` | Portail Azure → votre ressource **Azure AI Search** → **Vue d’ensemble** → URL |
| `AZURE_SEARCH_API_KEY` | Pour l’intégration facultative de la leçon 16 : portail Azure → votre service de recherche → **Paramètres** → **Clés** → **Gérer les clés de requête** |

> **Pourquoi utiliser une authentification sans clé?** Les clés d’administration accordent un accès complet en écriture à votre service de recherche et peuvent être divulguées via les fichiers `.env` . Avec RBAC, c’est votre identité `az login` qui est utilisée à la place, selon le même modèle Entra ID sans clé que celui utilisé par les notebooks du cours (via `AzureCliCredential` / `DefaultAzureCredential`). Voir [Se connecter à Azure AI Search à l’aide de rôles](https://learn.microsoft.com/azure/search/search-security-rbac).

Consultez le [guide de configuration d’Azure AI Search](./AzureSearch.md) pour obtenir des exemples complets de création d’index en Python et .NET.

## Configuration supplémentaire pour les notebooks qui appellent directement Azure OpenAI

La variante Azure OpenAI de la leçon 2 et le notebook sur les messages système de la leçon 6 appellent directement **Azure OpenAI** au lieu de passer par un projet Foundry. Définissez les variables suivantes uniquement pour les exemples qui les utilisent ; elles ne sont pas requises pour `*-python-agent-framework.ipynb`.

| Variable | Où la trouver |
|----------|-----------------|
| `AZURE_OPENAI_ENDPOINT` | Portail Azure → votre ressource **Azure OpenAI** → **Clés et point de terminaison** → Point de terminaison (par ex. `https://<your-resource>.openai.azure.com`) |
| `AZURE_OPENAI_DEPLOYMENT` | Nom de votre modèle déployé (par ex. `gpt-5-mini`) qui prend en charge l’API Responses |
| `AZURE_OPENAI_API_KEY` | Facultatif — uniquement si vous utilisez l’authentification par clé au lieu de `az login` / Microsoft Entra ID |

> L’API Responses utilise le point de terminaison stable `/openai/v1/` ; aucun `api-version` n’est donc requis. Connectez-vous avec `az login` pour utiliser l’authentification Microsoft Entra ID sans clé.

## Fournisseur alternatif : MiniMax (compatible avec OpenAI)

[MiniMax](https://platform.minimaxi.com/) fournit des modèles à grand contexte (jusqu’à 204K jetons) par le biais d’une API compatible avec OpenAI. Comme `OpenAIChatClient` de Microsoft Agent Framework fonctionne avec n’importe quel point de terminaison compatible avec OpenAI, vous pouvez utiliser MiniMax comme solution de remplacement pour les leçons qui utilisent `OpenAIChatClient`.

Ajoutez ces variables à votre fichier `.env` :

| Variable | Où la trouver |
|----------|-----------------|
| `MINIMAX_API_KEY` | [Plateforme MiniMax](https://platform.minimaxi.com/) → Clés API |
| `MINIMAX_BASE_URL` | Utilisez `https://api.minimax.io/v1` (valeur par défaut) |
| `MINIMAX_MODEL_ID` | Nom du modèle à utiliser (par ex. `MiniMax-M3`) |

**Exemples de modèles** : `MiniMax-M3` (recommandé), `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` (réponses plus rapides). Les noms des modèles et leur disponibilité peuvent évoluer au fil du temps, et l’accès à un modèle donné peut dépendre de votre compte.

Les exemples de code qui utilisent `OpenAIChatClient` (par ex., le workflow de réservation d’hôtel de la leçon 14) détecteront automatiquement votre configuration MiniMax et l’utiliseront lorsque `MINIMAX_API_KEY` est défini.

## Fournisseur alternatif : Novita AI (compatible avec OpenAI)

[Novita AI](https://novita.ai/llm-api) fournit une API compatible avec OpenAI pour les LLM open source et de pointe (DeepSeek, Llama, Qwen, etc.). Comme `OpenAIChatClient` de Microsoft Agent Framework fonctionne avec n’importe quel point de terminaison compatible avec OpenAI, vous pouvez utiliser Novita AI comme solution de remplacement à Azure OpenAI ou OpenAI.

Ajoutez ces variables à votre fichier `.env` :

| Variable | Où la trouver |
|----------|-----------------|
| `NOVITA_API_KEY` | [Tableau de bord Novita AI](https://novita.ai/settings/key-management) → Clés API |
| `NOVITA_BASE_URL` | Utilisez `https://api.novita.ai/openai/v1` (valeur par défaut) |
| `NOVITA_MODEL_ID` | Nom du modèle à utiliser (par ex. `moonshotai/kimi-k3`) |

**Exemples de modèles** : `moonshotai/kimi-k3`, `zai-org/glm-5.2`, `deepseek/deepseek-v4-flash-0731`. Novita AI héberge également de nombreuses autres familles de modèles open source (Llama, Qwen, GLM, etc.) — consultez la [bibliothèque de modèles Novita AI](https://novita.ai/llm-api) pour obtenir la liste actuelle des modèles disponibles et leurs identifiants.

Les exemples actuels ne prennent pas automatiquement en compte les variables `NOVITA_*`. Pour utiliser Novita AI, transmettez explicitement ces valeurs lors de la création de `OpenAIChatClient` dans l’exemple que vous exécutez.

## Fournisseur alternatif : Foundry Local (exécuter des modèles sur l’appareil)

[Foundry Local](https://foundrylocal.ai) est un environnement d’exécution léger qui télécharge, gère et sert des modèles de langage **entièrement sur votre propre machine** au moyen d’une API compatible avec OpenAI — aucun service cloud requis.

Comme `OpenAIChatClient` de Microsoft Agent Framework fonctionne avec n’importe quel point de terminaison compatible avec OpenAI, Foundry Local constitue une solution locale de remplacement à Azure OpenAI.

**1. Installer Foundry Local**

```bash
# Windows
winget install Microsoft.FoundryLocal

# macOS
brew install foundrylocal
```

**2. Télécharger et exécuter un modèle** (cela démarre également le service local) :

```bash
foundry model list          # see available models
foundry model run phi-4-mini
```

**3. Installer le SDK Python** utilisé pour charger le modèle et démarrer le point de terminaison local :

```bash
pip install "foundry-local-sdk>=2.0.1,<3"
```

**4. Configurer Microsoft Agent Framework pour utiliser votre modèle local :**

```python
from foundry_local_sdk import Configuration, FoundryLocalManager
from agent_framework.openai import OpenAIChatCompletionClient

# Downloads (if needed) and loads the model, then starts the local OpenAI-compatible web service.
FoundryLocalManager.initialize(Configuration(app_name="ai_agents_for_beginners"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model("phi-4-mini")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()

# Foundry Local serves the Chat Completions API, so use the Chat Completions client.
chat_client = OpenAIChatCompletionClient(
    base_url=manager.urls[0].rstrip("/") + "/v1",   # e.g. http://127.0.0.1:<port>/v1
    api_key="not-required",                          # Foundry Local does not check the key
    model=model.id,
)

agent = chat_client.as_agent(
    name="LocalAgent",
    instructions="You are a helpful assistant running fully on-device.",
)
```

> **Remarque :** Foundry Local expose un point de terminaison **Chat Completions** compatible avec OpenAI. Utilisez-le pour le développement local et les scénarios hors ligne. Pour bénéficier de l’ensemble des fonctionnalités de l’**API Responses** (conversations avec état, etc.), utilisez Azure OpenAI ou un projet Microsoft Foundry.

## Configuration supplémentaire pour la leçon 8 (workflow Bing Grounding)

L’exemple de workflow conditionnel de la leçon 8 utilise **Grounding with Bing Search**. Il nécessite une ressource Bing distincte et payante, connectée à votre projet Foundry, ainsi qu’un déploiement de modèle prenant en charge l’outil. Demandez à un administrateur de projet de provisionner et de connecter la ressource ; les utilisateurs des notebooks n’ont besoin que de l’autorisation d’utiliser la connexion existante du projet. Consultez [Grounding agents with Bing Search tools](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools) pour connaître les étapes de configuration à jour.

Définissez cette variable dans `.env` si vous prévoyez d’exécuter l’exemple :

| Variable | Où la trouver |
|----------|-----------------|
| `BING_CONNECTION_ID` | Dans votre projet Foundry, ouvrez **Connexions**, sélectionnez la connexion Bing Search et copiez l’ID complet de connexion au projet. Consultez le [guide de configuration de Bing Search](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/bing-tools). |

## Résolution des problèmes

### « Échec de l’authentification auprès du locataire » ou erreurs AADSTS

Vérifiez l’annuaire du projet, puis exécutez `az login --tenant "<tenant-id>"` et sélectionnez à nouveau son abonnement. Si vous avez défini `AZURE_TENANT_ID`, cette valeur doit correspondre. Répondez à toute demande interactive d’authentification multifacteur ou de consentement. Si l’erreur persiste, utilisez le code AADSTS spécifique pour en rechercher la cause ; créer un nouvel annuaire ne donne pas accès au projet existant.

### Erreur 401 ou 403 PermissionDenied

Une erreur **401** signifie généralement que le service n’a pas accepté le jeton : vérifiez la connexion, le locataire, le point de terminaison du projet et l’audience du jeton dans [Vérifier votre configuration](#verify-your-setup). Une erreur **403** après l’obtention réussie du jeton signifie généralement que le principal connecté ne dispose pas du rôle **Foundry User** sur ce projet. Vérifiez l’attribution effective, l’étendue et le délai de propagation avant de réessayer. La réussite d’un appel direct à un modèle Azure OpenAI ne prouve pas que vous avez accès à Foundry Agent Service.

### Le terminal fonctionne, mais pas le notebook

Dans VS Code, utilisez **Sélectionner le noyau** pour choisir l’environnement Python dans lequel vous avez installé `requirements.txt`. En cas de doute, vérifiez `import sys; print(sys.executable)` dans le notebook. Un terminal local, un noyau distant et un Codespace peuvent chacun avoir des sessions CLI différentes. Connectez-vous là où le noyau s’exécute, vérifiez que des variables d’environnement shell obsolètes ne remplacent pas `.env`, redémarrez le noyau et relancez l’exécution depuis la première cellule. Le compte Azure de VS Code peut être différent de `az account show` ; ces notebooks utilisent délibérément ce dernier.

Si un autre exemple utilise `DefaultAzureCredential`, [sa chaîne d’informations d’identification](https://learn.microsoft.com/azure/developer/python/sdk/authentication/credential-chains) peut sélectionner un principal de service configuré dans l’environnement, une identité managée ou une identité VS Code mise en cache avant la CLI. Vérifiez quelle identité possède le rôle sur le projet. Pour un exercice local basé sur la CLI, utilisez `AzureCliCredential` au lieu d’attribuer des autorisations à une identité non souhaitée.

### La fenêtre de connexion échoue sous Windows ou ne s’ouvre pas à distance

En cas d’erreur Windows Web Account Manager (WAM), essayez de vous connecter avec un navigateur : exécutez `az config set core.enable_broker_on_windows=false`, puis `az login --tenant "<tenant-id>"`. Rétablissez `true` pour réactiver WAM. Pour Codespaces, SSH ou tout autre environnement sans navigateur, exécutez `az login --tenant "<tenant-id>" --use-device-code` **dans le terminal distant** et suivez les instructions. Consultez [Connexion interactive avec Azure CLI](https://learn.microsoft.com/cli/azure/authenticate-azure-cli-interactively?view=azure-cli-latest).

### Erreurs de vérification du certificat SSL sous macOS

Si vous utilisez macOS et rencontrez une erreur de ce type :

```plaintext
ssl.SSLCertVerificationError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain
```

Il s’agit d’un problème connu de Python sous macOS : les certificats SSL du système ne sont pas automatiquement approuvés. Essayez les solutions suivantes dans l’ordre :

**Option 1 : Exécuter le script d’installation des certificats de Python (recommandé)**

```bash
# Replace 3.XX with your installed Python version (e.g., 3.12 or 3.13):
/Applications/Python\ 3.XX/Install\ Certificates.command
```

**Option 2 : Installer et utiliser `truststore`**

```bash
pip install truststore
```

Ajoutez ensuite ce qui suit au début de votre notebook ou de votre script, avant tout appel réseau :

```python
import truststore
truststore.inject_into_ssl()
```

## Vous êtes bloqué ?

Si vous rencontrez des problèmes lors de la configuration, rejoignez notre <a href="https://discord.gg/kzRShWzttr" target="_blank">serveur Discord de la communauté Azure AI</a> ou <a href="https://github.com/microsoft/ai-agents-for-beginners/issues?WT.mc_id=academic-105485-koreyst" target="_blank">créez un problème</a>.

## Leçon suivante

Vous êtes maintenant prêt à exécuter le code de ce cours. Bonne découverte du monde des agents IA !

[Introduction aux agents IA et à leurs cas d’utilisation](../01-intro-to-ai-agents/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->