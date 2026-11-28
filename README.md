# Formation Python : supports corrigés sur deux jours

Ce dépôt rassemble les activités corrigées guidées par les 118 diapositives visibles du PowerPoint, leurs corrigés et les données nécessaires. Les codes additionnels, les exemples Gradio et Pygwalker, les autres notebooks et les BONUS sont également conservés pour une utilisation complémentaire. Ils ne font pas tous partie du parcours de deux jours ni de sa validation automatique.

## Démarrer dans GitHub Codespaces

1. Ouvrir le dépôt GitHub de formation sur la branche `main`, qui contient les supports corrigés et la configuration cachée `.devcontainer`.
2. Dans GitHub : **Code > Codespaces > Create codespace**. Si le Codespace existait avant l’ajout de la configuration, lancer **Codespaces: Rebuild Container** depuis la palette de commandes.
3. Dans le terminal Bash, vérifier que `ls` affiche `demo`, `data`, `package`, `requirements.txt` et `scripts_autonomes`. Le chemin a la forme `/workspaces/<nom-du-depot>` ; ne pas recopier un chemin personnel Windows.
4. Créer et activer l’environnement, puis installer les dépendances :

```bash
python --version
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python -c "import sys; print(sys.executable)"
```

La configuration demande Python 3.11. Le correctif a été validé sous **Windows, Python 3.11.4**, dans un venv neuf sans héritage des packages du système. La version corrective du Python fourni par Codespaces peut différer. Les versions directes du parcours corrigé sont fixées dans requirements.txt ; les dépendances des supports supplémentaires, dont Gradio et Pygwalker, restent également déclarées. La résolution complète Windows testée figure dans le dossier de vérification du livrable.

5. Ouvrir un notebook, sélectionner le noyau Python du dossier `.venv` en haut à droite. Dans une cellule, `import sys; print(sys.executable)` doit afficher `.venv/bin/python`. Activer le terminal ne change pas le noyau d’un notebook déjà ouvert.
6. Pour repartir proprement : **Restart Kernel**, puis **Run All**. Les cellules d’erreurs volontaires s’arrêtent pour permettre la lecture du message ; poursuivre ensuite. Dans les énoncés, les cellules à compléter ne sont pas des corrigés exécutables.

En cas de réseau indisponible pour la démo API, le notebook affiche qu’il utilise `data/geocodage_secours.json`. Ce fichier est un exemple pédagogique local identifié. Pour imposer le mode hors ligne, définir `FORMATION_HORS_LIGNE=1` avant de lancer le noyau.

## Les supports de la session

| Slides originales | Activité | Point de départ |
| --- | --- | --- |
| 23–32 | Codespaces et venv, TP 30 min | Ce README et [guide venv](docs/guide_venv_corrige.pdf) |
| 38 | Matplotlib, TP 20 min | [notebook](demo/2.1_DEMO_matplotlib.ipynb) |
| 38 | Plotly et rapport HTML | [notebook](demo/2.2_DEMO_Plotly.ipynb) |
| 40 | Streamlit, inclus malgré son dossier BONUS | [script](demo/BONUS/DEMO_streamlit_local.py) |
| 45 | Identité, égalité, mémoire | [notebook](demo/3.1_DEMO_objets_occupation_memoire.ipynb) |
| 49 | SQLite et transactions | [notebook](demo/3.2_DEMO_sqlite.ipynb) |
| 58–59 | HTTP et JSON | [notebook](demo/3.3_DEMO_apicall.ipynb) |
| 65 | Pickle | [notebook](demo/3.4_DEMO_pickle.ipynb) |
| 79 | Chaînes et petit script, TP 15 min | [notebook](demo/3.6_DEMO_manipulation_string.ipynb) |
| 80 | Nettoyage RH, TP 45 min | [énoncé](demo/exercices/3.1_exercice_lire_corriger_erreurs_fichier.ipynb), [corrigé](demo/exercices/correction/3.1_correction_lire_corriger_erreurs_fichier.ipynb) |
| 88 | itertools | [notebook](demo/4.1_DEMO_itertools.ipynb) |
| 97 | Fonctions et standardisation | [notebook](demo/4.2_DEMO_fonction.ipynb) |
| 104 | Classe et standardisation | [notebook](demo/4.3_DEMO_classe.ipynb) |
| 105 | Classes et produit scalaire, TP 45 min | [énoncé](demo/exercices/4.1_exercice_classe.ipynb), [corrigé](demo/exercices/correction/4.1_correction_classe.ipynb) |
| 109–111 | Premier package, TP 60 min | [package](package/README.md) |
| 118–121 | Scripts autonomes | [standardisation](scripts_autonomes/standardisation.py) et [multiplication](scripts_autonomes/demo_script.py) |
| 125 | Première CLI, puis réemploi du calcul | [hello_cli](scripts_autonomes/hello_cli.py), puis [standardisation_cli](scripts_autonomes/standardisation_cli.py) |
| 157, 159–160 | Petite application | [mon_application](mon_application/app.py) |

Les chemins des données partent de la racine du dépôt. Les notebooks recherchent cette racine à partir de leur dossier courant. Les résultats vont dans `output/`, sans modifier les données sources. Ne pas déplacer un notebook hors du dépôt pendant la séance.

## Lancer Streamlit dans Codespaces

Depuis la racine, avec le venv actif :

```bash
python -m streamlit run demo/BONUS/DEMO_streamlit_local.py --server.port 8501 --server.address 0.0.0.0
```

Dans l’onglet **Ports**, repérer **8501**, puis **Ouvrir dans le navigateur**. Si nécessaire, ajouter manuellement le port 8501. Garder la visibilité privée. L’adresse ouverte est l’adresse HTTPS fournie par Codespaces, pas le localhost de votre ordinateur. Arrêter avec **Ctrl+C**. Le lancement local a été testé ; l’interface et la redirection réseau propres à Codespaces restent à vérifier par le formateur avant la session.

## Installer et construire le package local

Depuis la racine du dépôt :

```bash
python -m pip install -e ./package
python package/scripts/demo_package_basic.py 2 3
python -m build --wheel ./package
```

La wheel attendue est `package/dist/operations_basiques-0.1.0-py3-none-any.whl`. Installation possible dans un autre environnement :

```bash
python -m pip install package/dist/operations_basiques-0.1.0-py3-none-any.whl
python -c "from operations_basiques.operations import multiplier; print(multiplier(2, 3))"
```

Le résultat est 6. Le package local s’appelle `operations_basiques`, à l’installation comme à l’import. Les exemples historiques externes `operations_basique` et `operations-basiques` désignent d’autres distributions ; ils ne servent pas de dépendances à ce parcours.

## Scripts et CLI

```bash
python scripts_autonomes/standardisation.py
python scripts_autonomes/hello_cli.py
python scripts_autonomes/hello_cli.py --name Alice
python scripts_autonomes/hello_cli.py --help
python scripts_autonomes/standardisation_cli.py 1 2 3 4
python scripts_autonomes/standardisation_cli.py --help
python -m mon_application
```

La standardisation emploie l’écart-type de population (`ddof=0`), sans modifier l’entrée. La CLI peut lire un CSV avec `--csv fichier.csv --column colonne --sep ";"`. Toute valeur manquante ou non numérique doit être corrigée explicitement : elle n’est pas supprimée automatiquement. Une erreur d’argument ou de données produit un message et un code de sortie 2.

## Consignes, indices et vérification

Le [guide formateur](docs/guide_formateur.md) détaille les objectifs, résultats, indices progressifs et extensions. Les cellules 8 et 17 du notebook de fonctions sont des erreurs intentionnelles expliquées. Les saisies interactives du notebook de chaînes sont désactivées par défaut (`INTERACTIF = False`). Le motif d’identifiant fictif n’est pas une recommandation de mot de passe.

Pour rejouer les contrôles locaux depuis le venv :

```bash
python verification/verifier_supports.py
```

Ce contrôle exécute uniquement les 14 notebooks corrigés du parcours dans des noyaux neufs, écrit des résultats dans output, construit la wheel et installe le package local dans **le venv actif**. Les autres notebooks, les codes additionnels et les exemples Gradio/Pygwalker sont conservés sans être exécutés par ce validateur. Il teste aussi Streamlit et le port local 8501, qui doit être libre. Il ne crée ni ne valide un vrai Codespace. Les cellules à compléter du TP classes sont signalées et exclues de l’exécution automatique ; le corrigé est exécuté entièrement.

## Références officielles

- [Python 3.11 : venv](https://docs.python.org/3.11/library/venv.html), [CSV](https://docs.python.org/3.11/library/csv.html), [sqlite3](https://docs.python.org/3.11/library/sqlite3.html), [Pickle](https://docs.python.org/3.11/library/pickle.html), [regex](https://docs.python.org/3.11/library/re.html).
- [NumPy 1.26 : std et ddof](https://numpy.org/doc/1.26/reference/generated/numpy.std.html).
- [Matplotlib 3.11 : boxplot](https://matplotlib.org/3.11.0/api/_as_gen/matplotlib.axes.Axes.boxplot.html), [Seaborn : kdeplot](https://seaborn.pydata.org/generated/seaborn.kdeplot.html).
- [Streamlit 1.51 : plotly_chart](https://docs.streamlit.io/1.51.0/develop/api-reference/charts/st.plotly_chart).
- [API Géoplateforme, IGN](https://www.data.gouv.fr/dataservices/api-geoplateforme-geocodage), [redirection des ports Codespaces](https://docs.github.com/en/codespaces/developing-in-a-codespace/forwarding-ports-in-your-codespace).
