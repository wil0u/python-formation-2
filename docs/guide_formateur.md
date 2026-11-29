# Guide formateur : consignes et indices

Les durées ci-dessous concernent la recherche des participants. Prévoir une courte restitution dans les créneaux du déroulé. Donner d’abord l’objectif et le résultat attendu, puis distribuer les indices un à un. Constituer si possible des binômes de niveaux différents. Les extensions ne conditionnent pas la réussite du socle.

## Accès aux corrigés

Les quatre TP effectués dans un notebook ont chacun un corrigé complet, autonome et exécuté :

- [Matplotlib : première courbe guidée et extensions iris](../demo/exercices/correction/2.1_correction_matplotlib.ipynb).
- [Texte, script et regex : compter_mots, téléphone, liste de zones et domaine e-mail](../demo/exercices/correction/3.6_correction_manipulation_string.ipynb).
- [Nettoyage RH : CSV nettoyé, rejets et signalements](../demo/exercices/correction/3.1_correction_lire_corriger_erreurs_fichier.ipynb).
- [Classes : carré, produit scalaire et entrées invalides](../demo/exercices/correction/4.1_correction_classe.ipynb).

Les TP venv, package et CLI se font au terminal ; leurs commandes de correction figurent dans les sections correspondantes ci-dessous.

## TP venv — 30 minutes — diapositive 37

Depuis le terminal, à la racine du dépôt ([guide venv](guide_venv_corrige.pdf)) :

1. Créez et activez un environnement virtuel nommé **`venv2`**.
2. Installez **trois packages de votre choix**.
3. Figez votre environnement dans **`requirements2.txt`**.

**Corrigé d'exemple — Codespaces / Bash** :

```bash
python -m venv venv2
source venv2/bin/activate
python -m pip install requests rich Unidecode
python -m pip freeze > requirements2.txt
```

Sous **PowerShell**, remplacer l'activation par `.\venv2\Scripts\Activate.ps1`.

**Résultat attendu** : les trois packages choisis apparaissent avec leurs versions dans `requirements2.txt`. Leurs dépendances peuvent ajouter d'autres lignes. Le `requirements.txt` du projet reste inchangé.

**Fin du TP** : `deactivate`, puis réactiver `.venv` pour la suite de la formation.

## TP Matplotlib — 20 minutes — slide 38

Le créneau propose **un premier exercice guidé de 10 minutes pour tous**, puis des extensions facultatives pour les participants plus rapides.

**Départ** : [notebook Matplotlib](../demo/2.1_DEMO_matplotlib.ipynb), qui commence directement par l’exercice débutant. Deux listes de cinq valeurs sont fournies ; aucune préparation de données n’est demandée.

**Corrigé complet** : [notebook Matplotlib corrigé](../demo/exercices/correction/2.1_correction_matplotlib.ipynb), dans le même ordre : première courbe, puis extensions iris. Les graphiques et sorties sont enregistrés. La figure « Anatomy of a figure » reste disponible hors ligne comme repère.

### Exercice 1 — Ma première courbe — 10 minutes

**Objectif** : exécuter un tracé déjà fourni et lui ajouter un titre et les noms des axes.

**Consignes** :

1. Exécuter la cellule fournie : les jours et les températures sont déjà dans deux listes et la courbe est déjà tracée.
2. Compléter les trois chaînes vides des lignes `ax.set_title(...)`, `ax.set_xlabel(...)` et `ax.set_ylabel(...)`.
3. Relancer la cellule et indiquer quel jour la température est la plus élevée.

**Attendu** : cinq points, le titre « Température sur cinq jours », les axes « Jour » et « Température (°C) ». La valeur maximale est 22 °C au jour 4.

**Indices progressifs** : repérer les trois lignes à compléter ; écrire les textes entre guillemets ; relancer la cellule entière.

**Corrigé du premier exercice** :

```python
import matplotlib.pyplot as plt

jours = [1, 2, 3, 4, 5]
temperatures = [18, 20, 19, 22, 21]

fig, ax = plt.subplots()
ax.plot(jours, temperatures, marker='o')
ax.set_title("Température sur cinq jours")
ax.set_xlabel("Jour")
ax.set_ylabel("Température (°C)")
plt.show()

```

**Animation** : laisser tous les participants obtenir cette première courbe avant la restitution. Les personnes qui terminent peuvent poursuivre avec l’extension 1. La réussite du premier exercice suffit pour le socle.

### Extension 1 facultative — Les pétales des iris — 10 minutes

L’ancien exercice devient cette extension. Reprendre le nuage des sépales des démonstrations complémentaires et utiliser `petal length (cm)` et `petal width (cm)`.

**Attendu** : un nuage longueur/largeur des pétales, une couleur par espèce, les axes en cm, un titre, une légende et le fichier `output/petales.png`.

**Indices** : garder `fig, ax = plt.subplots()` et la boucle sur les espèces ; utiliser `ax.set(...)` et `ax.legend()` ; créer le dossier output et appeler `fig.savefig(...)` avant `plt.show()`.

### Extension 2 facultative — Comparer les distributions

Comparer la longueur des pétales entre espèces avec une boîte à moustaches. Le corrigé conserve cette solution et la sauvegarde dans `output/petales_par_espece.png`.

## Démonstration SQLite et manipulation — diapositive 54

**Support** : [Démonstration SQLite](../demo/3.2_DEMO_sqlite.ipynb). Présenter la création de la table et ses 12 transactions, la lecture complète avec pandas, puis la lecture d'un million de transactions fictives par lots.

**À vous — 5 minutes, dans le créneau SQLite** : demander aux participants de prévoir le nombre de lots avec `chunksize=10_000`, de modifier cette seule valeur et de relancer la boucle de lecture, sans recréer les données.

**Attendu** : 20 lots de 50 000 deviennent 100 lots de 10 000 ; le nombre total de lignes et le prix moyen affiché restent identiques. La solution exécutable se trouve à la suite du notebook.

**Point à expliquer** : conserver sommes et effectifs pour la moyenne globale, plutôt que faire une moyenne des moyennes des lots.

## Démonstration API : Slumber puis JSON — diapositives 66–67

**Support principal** : [ancien déroulé avec Slumber](../demo/3.3_DEMO_apicall.ipynb), avec l'URL actuelle de la Géoplateforme. Envoyer l'adresse, lire les clés du dictionnaire et sa liste `features`, nommer longitude et latitude, sauvegarder puis relire le JSON.

Cette démonstration nécessite Internet. Tester l'adresse fournie avant la séance. Si une autre adresse ne renvoie aucun résultat, revenir à l'exemple fourni avant de lire `features[0]`.

**Référence facultative** : [complément requests](../demo/codes_additionnels/3.3_DEMO_apicall_requests.ipynb), conservé pour le délai d'attente, les erreurs et les réponses vides. Pour utiliser sa réponse locale identifiée, définir `FORMATION_HORS_LIGNE=1` avant de lancer son noyau. Le parcours principal conserve les petites cellules Slumber.

## Mini-exercices regex — téléphone puis e-mail — diapositive 86

**Départ** : [notebook chaînes et regex](../demo/3.6_DEMO_manipulation_string.ipynb). Les solutions figurent dans le [corrigé associé](../demo/exercices/correction/3.6_correction_manipulation_string.ipynb).

### Cas simple pour tous : téléphone en 03 — 5 minutes

Modifier uniquement `[1-9]` en `3` dans la regex fournie. Tester `03 81 12 34 56` et `+33381123456` (acceptés), puis un numéro en `01`, un mobile et une longueur incorrecte (refusés). Conserver `re.fullmatch`.

Présenter `03` comme l'ancienne zone Nord-Est, plus large que la Franche-Comté. Depuis 2023, ce préfixe ne prouve plus la localisation du titulaire : [explication Arcep](https://www.arcep.fr/mes-demarches-et-services/consommateurs/fiches-pratiques/fin-du-decoupage-geographique-des-numeros-fixes-les-nouvelles-regles-en-vigueur.html).

### Continuité facultative : une liste de zones — 5 à 10 minutes

Après le cas simple, remplacer `3` par `[135]`, puis construire cette classe depuis `zones_autorisees = ["01", "03", "05"]`. La liste des cinq anciennes zones est fournie dans l'énoncé. Retirer `"05"`, reconstruire le motif et constater que les formes `05` et `+335` sont refusées. Cette extension est réservée aux participants qui terminent plus vite.

**Indices** : `prefixe[1]`, puis `"".join(...)`. Avec une f-string, doubler les accolades des répétitions pour obtenir `{2}` et `{4}` dans la regex. La liste de l'exercice contient uniquement les préfixes `01` à `05`.

### Cas simple pour tous : domaine @sfr.com — 5 minutes

Partir de la regex e-mail simplifiée fournie et remplacer le domaine par `sfr\.com`. Avec `re.fullmatch` et `re.IGNORECASE`, accepter `alice@sfr.com` et `prenom.nom@SFR.COM`. Refuser un autre domaine, un sous-domaine, `sfrXcom` et un suffixe après `.com`. Le domaine demandé est bien `sfr.com`.

Les deux exercices de base prennent 10 minutes dans le créneau chaînes/regex existant ; la continuité reste facultative.

## TP texte et script — 15 minutes — slides 2 et 79

**Objectif** : extraire une fonction d’un notebook et l’utiliser dans un script.

**Départ** : `demo/3.6_DEMO_manipulation_string.ipynb`, cellules Counter.

**Corrigé complet** : [notebook texte et script](../demo/exercices/correction/3.6_correction_manipulation_string.ipynb) et [script compter_mots.py](../scripts_autonomes/compter_mots.py), exécutable depuis la racine avec `python scripts_autonomes/compter_mots.py`.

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

## TP nettoyage RH — 45 minutes — diapositive 88

**Objectif** : produire un fichier propre et garder à part ce qu'on ne sait pas corriger automatiquement.

**Départ** : `demo/exercices/3.1_exercice_lire_corriger_erreurs_fichier.ipynb`. Source réelle : `data/exercice_RH/JOBS_jouet_aparse.csv`. Le corrigé se trouve dans le sous-dossier correction.

**Quatre étapes** : observer le fichier ; nettoyer les champs ; garder les enregistrements corrects et conserver les autres à part ; sauvegarder et vérifier. Les imports, les chemins, les réglages d'ouverture et une fonction `nettoyer_champ` sont fournis.

**Règles à annoncer simplement** : garder trois champs et un ID contenant seulement les chiffres de 0 à 9. Retirer les caractères invisibles gênants et les espaces autour des valeurs, après lecture du CSV. Garder les répétitions d'ID. Si un Job est absent, laisser la valeur vide et le signaler. Ne pas inventer de valeur ni supprimer des champs supplémentaires.

Les mots BOM et ASCII sont expliqués dans une note facultative du notebook ; ils ne sont pas des prérequis du TP. Expliquer par exemple qu'une tabulation au milieu d'une date doit disparaître. Un enregistrement peut occuper plusieurs lignes : les réglages CSV fournis gèrent ce cas.

**Résultat attendu** : 1 027 acceptés, trois rejets documentés en JSON, un signalement pour le Job vide de l’ID 1001. L’enregistrement `999;2;01/06/2013` est conservé. Certaines valeurs d’ID se répètent ; aucune déduplication n’est demandée.

**Indices progressifs** :

1. Compter les champs avec `len(champs)` ; appliquer la fonction fournie à chaque champ.
2. Utiliser le lecteur CSV fourni, qui respecte les guillemets et les valeurs sur plusieurs lignes.
3. Conserver `champs_bruts` dans les rejets, avec la raison, et les Jobs absents dans les signalements.
4. Écrire avec `csv.writer`, relire et vérifier que `1027 + 3 == 1030` enregistrements, sans l'en-tête.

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

**Corrigé d’exemple** : ajouter cette fonction dans `package/src/operations_basiques/operations.py`. `collections` appartient à la bibliothèque standard ; aucune dépendance supplémentaire n’est nécessaire.

```python
from collections import Counter


def compter_mots(texte):
    """Compte les mots sans distinguer la casse, en séparant sur les blancs."""
    return Counter(texte.casefold().split())
```

Depuis la racine du dépôt, dans l’environnement de formation actif :

```bash
python -m pip install -e ./package
python package/scripts/demo_package_basic.py 2 3
python -c "from operations_basiques.operations import compter_mots; print(compter_mots('Bonjour   Python bonjour'))"
python -m build --wheel ./package
```

**Sorties attendues** : `Multiplication de 2 et 3 : 6`, puis `Counter({'bonjour': 2, 'python': 1})`. La dernière commande produit `package/dist/operations_basiques-0.1.0-py3-none-any.whl`.

**Extension** : adapter hello_cli pour appeler la fonction du package. Si l’on choisit de déplacer standardisation à la place, il faut déclarer NumPy dans les dépendances du package et changer les imports ; ce déplacement est une extension, le corrigé de base conserve un package sans dépendance.

## Mise en pratique CLI — 20 minutes — slide 125

**Objectif** : transmettre un argument à un calcul déjà écrit.

**Départ** : `scripts_autonomes/hello_cli.py`, puis `standardisation_cli.py`.

**Résultat attendu** : appel sans argument, `--name Alice`, `--help`, puis standardisation de 1 2 3 4 avec moyenne proche de 0 et écart-type proche de 1. Une série constante doit être refusée avec un message compréhensible.

**Indices progressifs** : 1. lire `add_argument` ; 2. retrouver `args.name` ; 3. suivre l’import de la fonction commune ; 4. modifier une option à la fois.

**Corrigé** : [hello_cli.py](../scripts_autonomes/hello_cli.py) et [standardisation_cli.py](../scripts_autonomes/standardisation_cli.py) contiennent les implémentations complètes. Depuis la racine :

```bash
python scripts_autonomes/hello_cli.py
python scripts_autonomes/hello_cli.py --name Alice
python scripts_autonomes/hello_cli.py --help
python scripts_autonomes/standardisation_cli.py 1 2 3 4
python scripts_autonomes/standardisation_cli.py 4 4
```

**Sorties attendues** : `Hello world!`, `Hello Alice!`, l’aide, puis `[-1.341641, -0.447214, 0.447214, 1.341641]` avec une moyenne proche de 0 et un écart-type proche de 1. Le dernier appel affiche une erreur sur la série constante et se termine avec le code 2 : ce refus est attendu.

**Extension** : brancher la fonction créée dans le TP package sur une CLI. Pour un CSV, refuser les données invalides plutôt que les éliminer silencieusement.

## Conduite de séance et points d’attention

- Le notebook de fonctions utilise des exemples valides, sans erreurs volontaires. Les validations de la fonction commune restent disponibles dans le module.
- Les cellules Préparation sont séparées des démonstrations : les exécuter sans les modifier.
- La fin du notebook Pickle montre qu'une reconstruction peut appeler une fonction : seul un message est affiché dans cet exemple local.
- La fonction commune de standardisation porte le calcul. La classe conserve l’état ; la CLI s’occupe des arguments. Cette séparation suffit à la formation.
- Réserver les saisies interactives, matrices de graphiques et détails de packaging aux extensions. Le socle doit fonctionner avec les exemples courts.
- Le calcul d’une moyenne par blocs conserve sommes et effectifs ; ne pas moyenner des moyennes de blocs de tailles différentes.
- Ne pas exécuter une allocation de 500 millions de float64. Le notebook n’alloue que 500 000 éléments et calcule le grand volume théorique.
- Vérifier les chemins du noyau et le port 8501 dans le Codespace réel avant l’arrivée des participants. Précharger les données locales.
