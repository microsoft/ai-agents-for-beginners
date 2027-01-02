# Exemple de serveur MCP GitHub

## Description

Il s’agit d’une démonstration créée pour le hackathon AI Agents organisé par Microsoft Reactor.

Cet outil sert à recommander des projets de hackathon en fonction des dépôts GitHub d’un utilisateur.
Cela se fait ainsi :

1. **Agent GitHub** - Utilise le serveur MCP GitHub pour récupérer les dépôts et les informations les concernant.
2. **Agent Hackathon** - Récupère les données de l’agent GitHub et propose des idées créatives de projets de hackathon en fonction des projets de l’utilisateur, des langages utilisés et des catégories du hackathon AI Agents.
3. **Agent Événements** - À partir des suggestions de l’agent Hackathon, l’agent Événements recommande des événements pertinents de la série AI Agent Hackathon.
## Exécuter le code 

### Installer les dépendances

Cette interface Chainlit facultative utilise l’intégration MCP intégrée de Chainlit. Chainlit
2.12.0 nécessite actuellement `mcp<2`, tandis que les autres exemples MCP du cours utilisent
le SDK MCP 2.3.0. Exécutez cette démonstration dans son propre environnement virtuel :

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
```

### Variables d’environnement

Cette démonstration utilise Microsoft Agent Framework, Azure OpenAI Service, le serveur MCP GitHub et Azure AI Search.

Assurez-vous que les variables d’environnement requises sont définies pour utiliser ces outils :

```python
AZURE_AI_PROJECT_ENDPOINT=""
AZURE_AI_MODEL_DEPLOYMENT_NAME=""
AZURE_SEARCH_SERVICE_ENDPOINT=""
AZURE_SEARCH_API_KEY=""
``` 

## Exécuter le serveur Chainlit

Pour se connecter au serveur MCP, cette démonstration utilise Chainlit comme interface de conversation. 

Pour exécuter le serveur, utilisez la commande suivante dans votre terminal :

```bash
chainlit run app.py -w
```

Cela devrait démarrer votre serveur Chainlit sur `localhost:8000` et remplir également votre index Azure AI Search avec le contenu `event-descriptions.md` . 

## Se connecter au serveur MCP

Pour vous connecter au serveur MCP GitHub, sélectionnez l’icône « prise » sous la zone de conversation « Saisissez votre message ici… » :

![Connexion MCP](../../../../../translated_images/fr/mcp-chainlit-1.7ed66d648e3cfb28.webp)

Vous pouvez ensuite cliquer sur « Connect an MCP » pour ajouter la commande permettant de se connecter au serveur MCP GitHub :

```bash
npx -y @modelcontextprotocol/server-github --env GITHUB_PERSONAL_ACCESS_TOKEN=[YOUR PERSONAL ACCESS TOKEN]
```

Remplacez "[YOUR PERSONAL ACCESS TOKEN]" par votre véritable jeton d’accès personnel. 

Après la connexion, vous devriez voir un (1) à côté de l’icône de prise, confirmant que la connexion est établie. Sinon, essayez de redémarrer le serveur Chainlit avec `chainlit run app.py -w`.

## Utiliser la démonstration 

Pour lancer le flux de travail de l’agent qui recommande des projets de hackathon, vous pouvez saisir un message comme : 

« Recommande des projets de hackathon pour l’utilisateur GitHub koreyspace »

L’agent Routeur analysera votre demande et déterminera quelle combinaison d’agents (GitHub, Hackathon et Événements) est la mieux adaptée pour traiter votre demande. Les agents collaborent pour fournir des recommandations détaillées fondées sur l’analyse des dépôts GitHub, la conception d’idées de projets et les événements technologiques pertinents.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->