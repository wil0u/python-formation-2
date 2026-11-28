# Guide formateur : consignes et indices

Les durées ci-dessous concernent la recherche des participants. Prévoir une courte restitution dans les créneaux du déroulé. Donner d’abord l’objectif et le résultat attendu, puis distribuer les indices un à un. Constituer si possible des binômes de niveaux différents. Les extensions ne conditionnent pas la réussite du socle.

## TP venv — 30 minutes — slide 32

**Objectif** : créer un environnement isolé et vérifier quel Python est utilisé.

**Départ** : terminal à la racine, [guide venv](guide_venv_corrige.pdf). Le formateur a déjà ouvert le Codespace ; les participants refont le venv dans leur espace.

**Résultat attendu** : le chemin retourné par `sys.executable` se trouve dans `.venv`, pandas est importable et `python -m pip check` ne signale pas de conflit.

**Indices progressifs** :

1. `python -m venv .venv` crée le dossier ; il ne l’active pas.
2. Bash : `source .venv/bin/activate`. PowerShell : `.\.venv\Scripts\Activate.ps1`.
3. Installer les dépendances puis comparer `sys.executable`, `python -m pip list` et le noyau du notebook.

**Extension** : installer `./package` en mode éditable et produire `requirements-session.txt`. Ne pas remplacer le fichier de départ requirements.txt par un gel personnel.

## TP Matplotlib — 20 minutes — slide 38

**Objectif** : choisir les variables et rendre une visualisation lisible.

**Départ** : le nuage du notebook `demo/2.1_DEMO_matplotlib.ipynb`, sur les données iris déjà chargées.

**Résultat attendu** : nuage longueur/largeur des pétales, couleurs par espèce, axes en cm, titre, légende et fichier PNG dans output. Une boîte à moustaches permet la comparaison en extension.

**Indices progressifs** :

1. Remplacer `sepal length (cm)` et `sepal width (cm)` par `petal length (cm)` et `petal width (cm)`.
2. Garder `fig, ax = plt.subplots()` et la boucle sur les espèces.
3. `ax.set(...)`, puis créer output avec pathlib et appeler `fig.savefig(...)`.

**Exemple de corrigé court**, à exécuter après le chargement d’iris dans le même notebook :

```python
from pathlib import Path
fig, ax = plt.subplots(figsize=(8, 4), layout='constrained')
for classe, espece in enumerate(iris.target_names):
    groupe = df[df['target'] == classe]
    ax.scatter(groupe['petal length (cm)'], groupe['petal width (cm)'], label=espece)
ax.set(xlabel='Longueur du pétale (cm)', ylabel='Largeur du pétale (cm)', title='Pétales par espèce')
ax.legend()
output = Path('../output') if Path.cwd().name == 'demo' else Path('output')
output.mkdir(exist_ok=True)
fig.savefig(output / 'petales.png', dpi=150)
```

**Extension** : comparer la distribution de la longueur des pétales entre espèces. Demander pourquoi l’histogramme de densité ne donne pas directement un pourcentage par barre.

## TP texte et script — 15 minutes — slides 2 et 79

**Objectif** : extraire une fonction d’un notebook et l’utiliser dans un script.

**Départ** : `demo/3.6_DEMO_manipulation_string.ipynb`, cellules Counter.

**Résultat attendu** : `compter_mots(texte)` renvoie un Counter, sans élément vide dû aux espaces multiples. Le script affiche son résultat sans demander de vraie donnée personnelle.

**Indices progressifs** :

1. `casefold()` uniformise la casse ; `split()` gère les espacements.
2. Retourner `Counter(...)` au lieu d’afficher dans la fonction.
3. Placer un appel d’exemple sous `if __name__ == '__main__':`.

```python
from collections import Counter

def compter_mots(texte):
    return Counter(texte.casefold().split())

if __name__ == '__main__':
    print(compter_mots('Bonjour   Python\nbonjour'))
```

**Extension** : définir des règles pour ponctuation et accents. Reprendre cette même fonction dans le TP package, puis l’appeler depuis une CLI.

## TP nettoyage RH — 45 minutes — slide 80

**Objectif** : réparer des champs sans perdre la trace des données exclues.

**Départ** : `demo/exercices/3.1_exercice_lire_corriger_erreurs_fichier.ipynb`. Source réelle : `data/exercice_RH/JOBS_jouet_aparse.csv`. Le corrigé se trouve dans le sous-dossier correction.

**Règles explicites** : UTF-8 avec BOM éventuel, séparateur `;`, lecture par `csv.reader` avec `newline=''`. Les guillemets structurent les champs et les retours internes. Après lecture seulement, supprimer tabulations, retours CR/LF et BOM parasites, puis enlever les blancs aux extrémités. Accepter trois champs et un ID composé de chiffres ASCII. L’ID n’est pas supposé unique. Ne pas inventer le Job absent.

**Résultat attendu** : 1 027 acceptés, trois rejets documentés en JSON, un signalement pour le Job vide de l’ID 1001. L’enregistrement `999;2;01/06/2013` est conservé. Certaines valeurs d’ID se répètent ; aucune déduplication n’est demandée.

**Indices progressifs** :

1. Comparer lignes physiques et enregistrements CSV. `readlines()` aide à observer, sans définir les enregistrements.
2. Ne pas utiliser `split(';')` pour analyser le CSV ni supprimer les guillemets avant lecture.
3. Conserver `champs_bruts` dans les rejets. Ne jamais tronquer des champs supplémentaires.
4. Écrire avec `csv.writer`, relire et vérifier que `1027 + 3 == 1030` enregistrements hors en-tête.

**Extension** : contrôler les dates et journaliser les champs transformés. Les trois rejets restent disponibles pour un examen humain ; ils ne sont pas réparés arbitrairement.

## TP classes — 45 minutes — slide 105

**Objectif** : construire un objet à partir de fonctions connues.

**Départ** : `demo/exercices/4.1_exercice_classe.ipynb`, après la démonstration Standardisation.

**Résultat attendu** : `MaClasseCarre(5).carre()` conserve 5 et calcule 25 ; le produit scalaire de `[1,0,0,1]` et `[0.25]*4` vaut 0.5. `__str__` retourne un texte décrivant l’état. Un nouvel appel part des valeurs d’origine.

**Indices progressifs** :

1. Dans `__init__`, affecter les paramètres aux attributs `self...`.
2. La méthode calcule depuis les attributs d’origine et stocke le résultat.
3. Le produit scalaire se calcule avec `np.dot`, avec des vecteurs de même longueur.
4. `return self` permet de chaîner les appels ; `__str__` retourne une chaîne.

**Extension** : refuser dimensions incompatibles et valeurs non numériques. Les tests 2 et 3 sont volontairement invalides ; ils servent à construire ce comportement. Les cellules de test de l’énoncé sont marquées « à compléter » pour l’exécution automatique ; le participant les utilise après avoir complété la classe.

## TP premier package — 60 minutes — slide 111

**Objectif** : réutiliser un code court depuis un autre fichier et fabriquer une wheel.

**Départ** : `package/` et son pyproject.toml. Le package fourni contient multiplier et diviser, sans dépendance. Reprendre ensuite le carré du TP classes ou compter_mots du TP texte, en fonction du niveau.

**Résultat attendu** : installer le projet en mode éditable, importer ses fonctions depuis `package/scripts/demo_package_basic.py`, ajouter une fonction réutilisée et construire la wheel. Le nom local est `operations_basiques` ; les anciens noms externes de la slide 32 ne sont pas requis.

**Indices progressifs** :

1. Garder `src/operations_basiques/__init__.py` et `operations.py`.
2. `python -m pip install -e ./package` se lance depuis la racine du dépôt.
3. Ajouter une fonction courte et une docstring utile, puis vérifier un résultat connu dans un autre processus.
4. `python -m build --wheel ./package` écrit dans `package/dist/`.

**Extension** : adapter hello_cli pour appeler la fonction du package. Si l’on choisit de déplacer standardisation à la place, il faut déclarer NumPy dans les dépendances du package et changer les imports ; ce déplacement est une extension, le corrigé de base conserve un package sans dépendance.

## Mise en pratique CLI — 20 minutes — slide 125

**Objectif** : transmettre un argument à un calcul déjà écrit.

**Départ** : `scripts_autonomes/hello_cli.py`, puis `standardisation_cli.py`.

**Résultat attendu** : appel sans argument, `--name Alice`, `--help`, puis standardisation de 1 2 3 4 avec moyenne proche de 0 et écart-type proche de 1. Une série constante doit être refusée avec un message compréhensible.

**Indices progressifs** : 1. lire `add_argument` ; 2. retrouver `args.name` ; 3. suivre l’import de la fonction commune ; 4. modifier une option à la fois.

**Extension** : brancher la fonction créée dans le TP package sur une CLI. Pour un CSV, refuser les données invalides plutôt que les éliminer silencieusement.

## Conduite de séance et points d’attention

- Les cellules 8 et 17 du notebook de fonctions sont des erreurs volontaires : TypeError puis UFuncTypeError. Elles restent visibles et commentées. Les autres erreurs corrigées étaient involontaires.
- La fonction commune de standardisation porte le calcul. La classe conserve l’état ; la CLI s’occupe des arguments. Cette séparation suffit à la formation.
- Réserver les saisies interactives, matrices de graphiques et détails de packaging aux extensions. Le socle doit fonctionner avec les exemples courts.
- Le calcul d’une moyenne par blocs conserve sommes et effectifs ; ne pas moyenner des moyennes de blocs de tailles différentes.
- Ne pas exécuter une allocation de 500 millions de float64. Le notebook n’alloue que 500 000 éléments et calcule le grand volume théorique.
- Vérifier les chemins du noyau et le port 8501 dans le Codespace réel avant l’arrivée des participants. Précharger les données locales.
