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

## Vérification

Depuis le venv actif :

```bash
python verification/verifier_supports.py
```

Teste les 14 notebooks du parcours, les CLI et Streamlit ; construit et installe aussi le package local.
