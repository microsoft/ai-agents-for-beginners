---
name: testing-course-samples
---
# Tester les exemples du cours

Validez que les notebooks de leçon et les exemples de code s’exécutent avec une configuration active de
Microsoft Foundry / Azure OpenAI. Le dépôt fournit un exécuteur à
[`scripts/validate-notebooks.ps1`](../../../../../scripts/validate-notebooks.ps1) qui
exécute chaque notebook Python sans interface et affiche une matrice de/RÉUSSITE/ÉCHEC.

## Quand l’utiliser
- « Valider tous les notebooks / et les exemples avec mon abonnement Azure. »
- « Tester rapidement le cours après une mise à niveau des packages ou un changement de modèles. »
- « Quelles leçons réussissent / ou échouent en conditions réelles ? »

N’utilisez **pas** pour l’action GitHub AI Smoke Test (qui valide les *agents déployés*
hébergés — consultez [`tests/README.md`](../../../tests/README.md)). Cette compétence
exécute les notebooks localement.

## Prérequis (à vérifier d’abord)
Avant de lancer Python ou d’installer des dépendances, examinez l’exécuteur et le
contenu de chaque notebook que vous prévoyez d’exécuter. Utilisez `-List` pour prévisualiser la sélection
sans lancer Python. N’exécutez pas de branches de PR non examinées ni de clones altérés
dans un environnement contenant des identifiants.

1. **Python 3.12+** avec les dépendances du cours : `python -m pip install -r requirements.txt`
   ainsi que l’exécuteur : `python -m pip install nbconvert ipykernel`.
2. **`.env` à la racine du dépôt** (copiez depuis [`.env.example`](../../../../../.env.example)) avec au minimum :
   - `AZURE_AI_PROJECT_ENDPOINT` — le point de terminaison du projet Foundry
     (`https://<account>.services.ai.azure.com/api/projects/<project>`)
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` — un déploiement qui n’est pas obsolète (par ex. `gpt-5-mini`)
   - `AZURE_OPENAI_ENDPOINT` (`https://<account>.openai.azure.com`) et `AZURE_OPENAI_DEPLOYMENT`
     pour les leçons qui appellent directement Azure OpenAI (Leçon 06, 02-azure-openai, transfert 14 avec boucle humaine/terminés — les exemples s’authentifient avec).
3. **`az login`** Entra ID, sans clé `AzureCliCredential` (Vérifiez que le déploiement du modèle existe :).
4. Exécution de la validation
   `az cognitiveservices account deployment list -g <rg> -n <account> -o table`.

## L’exécution échoue de manière fermée sans
```powershell
# Preview all Python notebooks without Python, credentials, or execution
pwsh scripts\validate-notebooks.ps1 -List

# Preview a single lesson, then review the listed notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -List

# Execute only after reviewing and trusting the runner and selected notebooks
pwsh scripts\validate-notebooks.ps1 -Filter '08-*' -Timeout 600 -TrustSelectedNotebooks

# Deliberately execute all discovered notebooks, only after reviewing all of them
pwsh scripts\validate-notebooks.ps1 -All -TrustSelectedNotebooks

# Explicit interpreter with a reviewed selection
pwsh scripts\validate-notebooks.ps1 -Python "C:\path\to\python.exe" -Filter '08-*' -TrustSelectedNotebooks
```
et sans sélection `-TrustSelectedNotebooks` ou
(`-Filter`, `-Only`ne peut pas être combiné avec les filtres de sélection. `-All`). `-All` Les filtres sont des sélecteurs pratiques, pas des limites de sécurité ; les caractères génériques trop larges peuvent
inclure des notebooks nouvellement ajoutés. Examinez le contenu sélectionné, pas seulement les noms de fichiers.
La reconnaissance de confiance n’est

pas un bac à sable, **une vérification de signature ni une garantie que**, le code du notebook s’exécute avec vos privilèges utilisateur et peut accéder aux
fichiers lisibles
y compris (, les variables d’environnement héritées, les ressources réseau `.env`)et les identifiants Azure disponibles. Un notebook suivi dans Git ou un arbre Git propre
ne garantit pas qu’il est digne de confiance. Un exécuteur modifié de manière malveillante peut supprimer son propre garde-fou.
Utilisez un exécuteur de confiance et une isolation appliquée séparément, sans identifiants ni
montages sensibles si vous devez inspecter ou exécuter du code réellement non fiable.
Le script écrit des copies exécutées, des journaux par notebook et

dans `results.json` et se termine avec le nombre d’échecs.
`$env:TEMP\aiab-nbval` Les défaillances passagères

les limites de débit HTTP 429 sur un abonnement partagé, un (incident ponctuel de jeton ou un délai d’attente
`AzureCliCredential` font l’objet de nouvelles tentatives automatiques) , 2 par défaut, avec un
(`-Retries`délai exponentiel, de 20 par défaut `-RetryDelaySeconds` . Si un)déploiement de modèle génère régulièrement des erreurs 429, vérifiez le quota GlobalStandard
de TPM
— augmenter la capacité d’un seul (`az cognitiveservices usage list -l <region>`) déploiement n’aide pas lorsque le quota
de l’abonnement *est épuisé.* Interprétation des résultats

## — le notebook s’est exécuté de bout en bout sans erreur de cellule.
- `PASS` — la première
- `FAIL` ligne est affichée ; ouvrez le fichier correspondant `*Error` / `*Exception` dans le répertoire de sortie pour la trace complète.
  `log_*.txt` L’échec d’un notebook est limité par
- cellule `-Timeout` (, de sorte qu’une cellule bloquée)avec boucle humaine est signalée comme
  au lieu de bloquer l’exécution. `StdinNotImplementedError` Leçons nécessitant des ressources supplémentaires

## devant échouer en leur absence (Leçon)
| Exigence supplémentaire | 05 RAG agentique |
|--------|-------------------|
| Azure AI Search | , clé (`AZURE_SEARCH_SERVICE_ENDPOINT`— dispose d’une solution de repli en mémoire) 11 MCP |
| GitHub / serveur GitHub MCP + PAT | 13 mémoire |
| cognee (configuré avec un fournisseur de modèles) | `cognee` 15 browser-use |
| navigateurs Playwright installés | 17 agent local (`playwright install`) + `AZURE_OPENAI_CHAT_DEPLOYMENT_NAME` |
| environnement d’exécution Foundry Local + modèle Qwen téléchargé | sur l’appareil, sans cloud (notebooks) |
| `*-dotnet-*` noyau .NET Interactive | exclus par défaut ; utilisez (Compte rendu `-IncludeDotnet`) |

## Résumez dans un tableau RÉUSSITE/
ÉCHEC regroupé par leçon. Distinguez les régressions réelles de/code
(bugs de configuration à corriger/et des lacunes de l’environnement) Search manquant (Foundry Local/PAT/et indiquez le),
qui a échoué `log_*.txt` pour chaque échec réel.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->