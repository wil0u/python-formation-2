# Formation Python

## Setup

Dans GitHub : **Code → Codespaces → Create codespace**, puis dans le terminal :

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt -e ./package
```

Dans les notebooks, sélectionne le noyau **.venv**, puis **Run All**.

En local : **Python 3.11**. Sous PowerShell, active le venv avec `.\.venv\Scripts\Activate.ps1`.

## Exemples

```bash
python scripts_autonomes/hello_cli.py --name Alice
python scripts_autonomes/standardisation_cli.py 1 2 3 4
python -m mon_application
```

Pour Streamlit :

```bash
python -m streamlit run demo/BONUS/DEMO_streamlit_local.py --server.port 8501 --server.address 0.0.0.0
```

Dans Codespaces, ouvre le port **8501** depuis l'onglet **Ports**.

## Supports

- [Notebooks et exercices](demo/) · [Corrigés](demo/exercices/correction/)
- [Codes additionnels](demo/codes_additionnels/) · [Gradio](demo/gradio_exemple1.py) · [Pygwalker](demo/pyg_walker_demo.ipynb)
- [Package](package/README.md) · [Scripts](scripts_autonomes/)
- [Guide formateur](docs/guide_formateur.md) · [Guide venv](docs/guide_venv_corrige.pdf)

Données : `data/`. Résultats : `output/`.

Parcours retenu :

- [Démonstration SQLite](demo/3.2_DEMO_sqlite.ipynb) : lecture complète, puis lecture par lots pandas. Une manipulation corrigée de 5 minutes fait varier la taille des lots.
- [Démonstration API avec Slumber](demo/3.3_DEMO_apicall.ipynb) : appel du service Géoplateforme, lecture de la réponse et aller-retour JSON. Elle nécessite Internet.
- [Complément API avec requests](demo/codes_additionnels/3.3_DEMO_apicall_requests.ipynb) : référence facultative pour les erreurs réseau, les réponses vides et le secours local. `FORMATION_HORS_LIGNE=1` active ce secours dans ce complément.
- [Manipulation des chaînes et regex](demo/3.6_DEMO_manipulation_string.ipynb) : exercice téléphone en `03`, extension facultative avec une liste de zones, puis exercice e-mail `@sfr.com`.

Les cellules **Préparation** retrouvent les fichiers du projet : les exécuter sans les modifier, puis poursuivre avec les cellules de la démonstration.

Démo formateur en local : [Notebook BigFrames sur les manchots](demo/3.5_DEMO_bigframes.ipynb). Elle lit le jeu public Penguins, utilise le projet RetD (`retd-283409`) pour les calculs et les exports, et nécessite une authentification Google Cloud ; elle se lance séparément du parcours hors ligne.

<a id="corriges-des-tp"></a>
## Corrigés des TP

Chaque TP réalisé dans un notebook dispose d’un **notebook de correction autonome**, avec le code complet et les résultats enregistrés. Un lien vers le corrigé figure aussi dans chaque énoncé.

| TP | Énoncé | Corrigé |
| --- | --- | --- |
| Matplotlib | [Démonstration et TP](demo/2.1_DEMO_matplotlib.ipynb) | [Notebook corrigé : première courbe guidée et extensions iris](demo/exercices/correction/2.1_correction_matplotlib.ipynb) |
| Texte, script et regex | [Démonstration et exercices](demo/3.6_DEMO_manipulation_string.ipynb) | [Notebook corrigé : mots, téléphone, liste de zones et e-mail](demo/exercices/correction/3.6_correction_manipulation_string.ipynb) · [Script compter_mots.py](scripts_autonomes/compter_mots.py) |
| Nettoyage RH | [Notebook d’exercice](demo/exercices/3.1_exercice_lire_corriger_erreurs_fichier.ipynb) | [Notebook corrigé](demo/exercices/correction/3.1_correction_lire_corriger_erreurs_fichier.ipynb) |
| Classes | [Notebook d’exercice](demo/exercices/4.1_exercice_classe.ipynb) | [Notebook corrigé](demo/exercices/correction/4.1_correction_classe.ipynb) |

Les TP **venv**, **premier package** et **CLI** se réalisent au terminal : leurs corrections et commandes se trouvent dans le [guide formateur](docs/guide_formateur.md). Les scripts [hello_cli.py](scripts_autonomes/hello_cli.py) et [standardisation_cli.py](scripts_autonomes/standardisation_cli.py) fournissent les solutions de la mise en pratique CLI.

Le TP Matplotlib et son corrigé contiennent la figure [« Anatomy of a figure » de la documentation officielle](https://matplotlib.org/3.11.0/gallery/showcase/anatomy.html), intégrée pour être consultable hors ligne.

## Vérification

Depuis le venv actif :

```bash
python verification/verifier_supports.py
```

Teste les 16 notebooks du parcours, dont les quatre corrigés, ainsi que le complément API requests, les CLI et Streamlit ; construit et installe aussi le package local. Les appels réels Slumber et requests sont vérifiés pendant ce contrôle complet.

Pour vérifier seulement les notebooks et enregistrer les sorties des corrigés :

```bash
python verification/verifier_supports.py --notebooks-only --save-corrections
```

Ce contrôle sans réseau simule la réponse Slumber et utilise le secours explicite du complément requests. Pour enregistrer aussi les sorties des démonstrations, ajouter `--save-notebooks`.
