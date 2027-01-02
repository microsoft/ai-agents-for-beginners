---
name: jupyter-notebook
description: À utiliser lorsque l’utilisateur demande de créer, de mettre en place
  ou de modifier des notebooks Jupyter (`.ipynb`) pour des expériences, des explorations
  ou des tutoriels ; privilégiez les modèles fournis et exécutez le script d’aide
  `new_notebook.py` pour générer un notebook de départ vierge.
---
# Compétence Jupyter Notebook

Créez des notebooks Jupyter clairs et reproductibles pour deux usages principaux :

- Expériences et analyses exploratoires
- Tutoriels et guides pédagogiques

Privilégiez les modèles fournis et le script d’aide pour obtenir une structure cohérente et éviter les erreurs JSON.

## Quand l’utiliser
- Créer un nouveau `.ipynb` carnet à partir de zéro.
- Convertir des notes ou des scripts bruts en un carnet structuré.
- Refactoriser un carnet existant pour le rendre plus reproductible et plus facile à parcourir.
- Créer des expériences ou des tutoriels destinés à être lus ou réexécutés par d’autres personnes.

## Arbre de décision
- Si la demande est exploratoire, analytique ou fondée sur une hypothèse, choisissez `experiment`.
- Si la demande est pédagogique, étape par étape ou adaptée à un public particulier, choisissez `tutorial`.
- Si vous modifiez un carnet existant, traitez-le comme une refactorisation : préservez l’intention et améliorez la structure.

## Chemin d’installation de la compétence (défini une seule fois)

```bash
export CODEX_HOME="${CODEX_HOME:-$HOME/.codex}"
export JUPYTER_NOTEBOOK_CLI="$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py"
```

Les compétences installées pour l’utilisateur se trouvent dans `$CODEX_HOME/skills` (par défaut : `~/.codex/skills`).

## Flux de travail
1. Définir précisément l’objectif.
Déterminez le type de carnet : `experiment` ou `tutorial`.
Précisez l’objectif, le public visé et les critères de réussite.

2. Commencer à partir du modèle.
Utilisez le script d’aide pour éviter de rédiger manuellement du JSON brut pour le carnet.

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind experiment \
  --title "Compare prompt variants" \
  --out output/jupyter-notebook/compare-prompt-variants.ipynb
```

```bash
uv run --python 3.12 python "$JUPYTER_NOTEBOOK_CLI" \
  --kind tutorial \
  --title "Intro to embeddings" \
  --out output/jupyter-notebook/intro-to-embeddings.ipynb
```

3. Remplissez le carnet avec de petites étapes exécutables.
Limitez chaque cellule de code à une seule étape.
Ajoutez de brèves cellules Markdown qui expliquent l’objectif et le résultat attendu.
Évitez les sorties volumineuses et bruyantes lorsqu’un bref résumé suffit.

4. Appliquer le modèle approprié.
Pour les expériences, suivez `references/experiment-patterns.md`.
Pour les tutoriels, suivez `references/tutorial-patterns.md`.

5. Modifier sans risque les carnets existants.
Préservez la structure du carnet ; évitez de réorganiser les cellules, sauf si cela améliore le fil de lecture du début à la fin.
Privilégiez les modifications ciblées plutôt que les réécritures complètes.
Si vous devez modifier le JSON brut, consultez d’abord `references/notebook-structure.md` au préalable.

6. Valider le résultat.
Exécutez le carnet de bout en bout lorsque l’environnement le permet.
Si l’exécution est impossible, indiquez-le clairement et précisez comment effectuer la validation localement.
Utilisez la liste de vérification finale dans `references/quality-checklist.md`.

## Modèles et script d’aide
- Les modèles se trouvent dans `assets/experiment-template.ipynb` et `assets/tutorial-template.ipynb`.
- Le script d’aide charge un modèle, met à jour la cellule de titre et écrit un carnet.

Chemin du script :
- `$JUPYTER_NOTEBOOK_CLI` (emplacement par défaut après installation : `$CODEX_HOME/skills/jupyter-notebook/scripts/new_notebook.py`)

## Conventions relatives aux fichiers temporaires et aux sorties
- Utilisez `tmp/jupyter-notebook/` pour les fichiers intermédiaires ; supprimez-les une fois le travail terminé.
- Enregistrez les fichiers finaux dans `output/jupyter-notebook/` lorsque vous travaillez dans ce dépôt.
- Utilisez des noms de fichiers stables et descriptifs (par exemple, `ablation-temperature.ipynb`).

## Dépendances (à installer uniquement si nécessaire)
Privilégiez `uv` pour la gestion des dépendances.

Packages Python facultatifs pour l’exécution locale des carnets :

```bash
uv pip install jupyterlab ipykernel
```

Le script de création fourni utilise uniquement la bibliothèque standard de Python et ne nécessite aucune dépendance supplémentaire.

## Environnement
Aucune variable d’environnement requise.

## Références
- `references/experiment-patterns.md`: structure et heuristiques des expériences.
- `references/tutorial-patterns.md`: structure des tutoriels et déroulement pédagogique.
- `references/notebook-structure.md`: format JSON des carnets et règles de modification sécurisée.
- `references/quality-checklist.md`: liste de vérification finale.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->