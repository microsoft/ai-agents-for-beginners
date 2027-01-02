# Guide d’intégration du serveur MCP

## Prérequis
- Node.js installé (version 14 ou ultérieure)
- gestionnaire de paquets npm
- environnement Python avec les dépendances requises

## Étapes de configuration

1. **Installer le package du serveur MCP**
   ```bash
   npm install -g @modelcontextprotocol/server-github
   ```

2. **Démarrer le serveur MCP**
   ```bash
   npx @modelcontextprotocol/server-github
   ```
   Le serveur devrait démarrer et afficher une URL de connexion.

3. **Vérifier la connexion**
   - Recherchez l’icône de prise (🔌) dans votre interface Chainlit
   - Un chiffre (1) devrait apparaître à côté de l’icône de prise, indiquant que la connexion a réussi
   - La console devrait afficher : « Configuration du plugin GitHub terminée avec succès » (ainsi que des lignes d’état supplémentaires)

## Dépannage

### Problèmes courants

1. **Conflit de port**
   ```bash
   Error: listen EADDRINUSE: address already in use
   ```
   Solution : Modifiez le port à l’aide de :
   ```bash
   npx @modelcontextprotocol/server-github --port 3001
   ```

2. **Problèmes d’authentification**
   - Assurez-vous que les identifiants GitHub sont correctement configurés
   - Vérifiez que le fichier .env contient les jetons requis
   - Vérifiez l’accès à l’API GitHub

3. **Échec de la connexion**
   - Confirmez que le serveur fonctionne sur le port prévu
   - Vérifiez les paramètres du pare-feu
   - Vérifiez que l’environnement Python contient les packages requis

## Vérification de la connexion

Votre serveur MCP est correctement connecté lorsque :
1. La console affiche « Configuration du plugin GitHub terminée avec succès »
2. Les journaux de connexion affichent « ✓ État de la connexion MCP : actif »
3. Les commandes GitHub fonctionnent dans l’interface de chat

## Variables d’environnement

Requis dans votre fichier .env :
```
GITHUB_TOKEN=your_github_token
MCP_SERVER_PORT=3000  # Optional, default is 3000
```

## Tester la connexion

Envoyez ce message de test dans le chat :
```
Show me the repositories for username: [GitHub Username]
```
Une réponse réussie affichera les informations du dépôt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->