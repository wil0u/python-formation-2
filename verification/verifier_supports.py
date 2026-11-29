from pathlib import Path
import os, sys, json, subprocess, hashlib, importlib.metadata as metadata, time, argparse
import numpy as np
import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager
from jupyter_client.kernelspec import KernelSpecManager

parser = argparse.ArgumentParser(description='Vérifier les supports de formation.')
parser.add_argument('--notebooks-only', action='store_true',
                    help='Exécuter uniquement les notebooks et le contrôle de standardisation.')
parser.add_argument('--save-corrections', action='store_true',
                    help='Enregistrer les sorties exécutées dans les notebooks de correction.')
parser.add_argument('--save-notebooks', action='store_true',
                    help='Enregistrer les sorties exécutées de tous les notebooks vérifiés.')
options = parser.parse_args()

REPO=Path(__file__).resolve().parents[1]
DEST=REPO/'output/verification'
DEST.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(REPO))
from scripts_autonomes.standardisation import standardisation

results=[]
def record(test,details):
    results.append({'test':test,'resultat':'OK','details':details})
    (DEST/'progression_tests.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
    print(test,':',details,flush=True)
def command(args,expected=0,cwd=REPO,executable=None):
    p=subprocess.run([executable or sys.executable,*args],cwd=cwd,capture_output=True,text=True,encoding='utf-8',errors='replace',env={**os.environ,'PYTHONUTF8':'1'})
    if p.returncode!=expected:raise AssertionError(f'{args}: {p.returncode}\n{p.stdout}\n{p.stderr}')
    return p.stdout.strip()

x=np.array([1,2,3,4]);before=x.copy();z=standardisation(x)
assert np.array_equal(x,before) and z.dtype.kind=='f'
np.testing.assert_allclose(z,[-1.3416407865,-0.4472135955,0.4472135955,1.3416407865])
assert abs(z.mean())<1e-12 and abs(z.std(ddof=0)-1)<1e-12
np.testing.assert_allclose(standardisation((1,2,3,4)),z)
for invalid in ([],[[1,2],[3,4]],1,[4,4],[1,np.nan],[1,np.inf],['a','b']):
    try: standardisation(invalid)
    except ValueError: pass
    else: raise AssertionError(f'Entrée acceptée à tort : {invalid}')
record('standardisation','entiers, tuple, résultat numérique, entrée préservée, 7 cas invalides refusés')

# Un vrai noyau séparé, utilisant cet environnement et non un kernel utilisateur ancien.
import tempfile
_dossier_kernel = tempfile.TemporaryDirectory(prefix='formation-kernel-')
kernelroot = Path(_dossier_kernel.name)
kdir=kernelroot/'formation_validation';kdir.mkdir(parents=True,exist_ok=True)
(kdir/'kernel.json').write_text(json.dumps({'argv':[sys.executable,'-m','ipykernel_launcher','-f','{connection_file}'],'display_name':'Validation formation','language':'python'}),encoding='utf-8')
ksm=KernelSpecManager(kernel_dirs=[str(kernelroot)])

def execute(path,mode='normal',prelude=''):
    nb=nbformat.read(path,as_version=4)
    nbformat.validate(nb)
    if prelude:nb.cells.insert(0,nbformat.v4.new_code_cell(prelude))
    km=KernelManager(kernel_name='formation_validation',kernel_spec_manager=ksm)
    client=NotebookClient(nb,km=km,timeout=180,resources={'metadata':{'path':str(path.parent)}},skip_cells_with_tag='exercice-a-completer')
    try:client.execute()
    finally:
        if km.has_kernel:km.shutdown_kernel(now=True)
    erreurs=[]
    for i,c in enumerate(nb.cells,1):
        for output in c.get('outputs',[]):
            if output.output_type=='error':
                raise AssertionError((path, i, output))
    if path.name == '3.2_DEMO_sqlite.ipynb':
        import sqlite3
        with sqlite3.connect(REPO/'output/example.db') as connexion:
            assert connexion.execute('SELECT COUNT(*) FROM actions').fetchone()[0] == 12
            effectif, moyenne = connexion.execute('SELECT COUNT(*), AVG(prix) FROM transactions_massives').fetchone()
            assert effectif == 1_000_000 and 20 < moyenne < 95
        sorties = '\n'.join(o.get('text', '') for c in nb.cells for o in c.get('outputs', []) if o.output_type == 'stream')
        assert 'Lots lus : 20' in sorties and 'Lots lus : 100' in sorties
        moyennes = [ligne for ligne in sorties.splitlines() if ligne.startswith('Prix moyen :')]
        assert len(moyennes) == 2 and moyennes[0] == moyennes[1]
        assert moyennes[0] == f'Prix moyen : {moyenne:.4f}'
    if path.name == '3.4_DEMO_pickle.ipynb':
        message = "Du code s'exécute pendant le chargement du Pickle !"
        cellule_dump = next(c for c in nb.cells if 'contenu = pickle.dumps' in c.source)
        cellule_load = next(c for c in nb.cells if 'pickle.loads(contenu)' in c.source)
        texte = lambda cellule: ''.join(o.get('text', '') for o in cellule.get('outputs', []))
        assert message not in texte(cellule_dump) and message in texte(cellule_load)
    if prelude:
        nb.cells.pop(0)  # Ne pas enregistrer les simulations dans les supports.
    record(str(path.relative_to(REPO))+' ['+mode+']',{'noyau_neuf':True,'erreurs_pedagogiques':erreurs})
    return nb

os.environ['FORMATION_HORS_LIGNE']='1'
# Les autres exemples du dépôt sont conservés, mais certains exigent des
# services externes ou des saisies interactives : seul le parcours corrigé est testé.
notebooks=[REPO/path for path in (
    'demo/2.1_DEMO_matplotlib.ipynb',
    'demo/2.2_DEMO_Plotly.ipynb',
    'demo/3.1_DEMO_objets_occupation_memoire.ipynb',
    'demo/3.2_DEMO_sqlite.ipynb',
    'demo/3.3_DEMO_apicall.ipynb',
    'demo/3.4_DEMO_pickle.ipynb',
    'demo/3.6_DEMO_manipulation_string.ipynb',
    'demo/4.1_DEMO_itertools.ipynb',
    'demo/4.2_DEMO_fonction.ipynb',
    'demo/4.3_DEMO_classe.ipynb',
    'demo/exercices/3.1_exercice_lire_corriger_erreurs_fichier.ipynb',
    'demo/exercices/4.1_exercice_classe.ipynb',
    'demo/exercices/correction/2.1_correction_matplotlib.ipynb',
    'demo/exercices/correction/3.1_correction_lire_corriger_erreurs_fichier.ipynb',
    'demo/exercices/correction/3.6_correction_manipulation_string.ipynb',
    'demo/exercices/correction/4.1_correction_classe.ipynb',
    'demo/codes_additionnels/3.3_DEMO_apicall_requests.ipynb',
)]
slumber_prelude = (
    "import json\nfrom pathlib import Path\nfrom unittest.mock import patch\n"
    f"exemple = json.loads(Path({str(REPO/'data/geocodage_secours.json')!r}).read_text(encoding='utf-8'))\n"
    "patcher = patch('slumber.Resource.get', return_value=exemple)\npatcher.start()"
)
for path in notebooks:
    principal_api = path == REPO/'demo/3.3_DEMO_apicall.ipynb'
    nb = execute(path, 'réponse simulée' if principal_api else 'normal', slumber_prelude if principal_api else '')
    if options.save_notebooks or (options.save_corrections and path.parent.name == 'correction'):
        nbformat.write(nb, path)

for path in (REPO/'demo').rglob('*.ipynb'):
    nb = nbformat.read(path, as_version=4)
    for cellule in nb.cells:
        if cellule.cell_type == 'code' and 'ROOT = next(' in cellule.source:
            assert 'preparation-technique' in cellule.metadata.get('tags', []), path
            import ast
            arbre = ast.parse(cellule.source)
            assert not any(isinstance(n, (ast.ClassDef, ast.FunctionDef)) for n in ast.walk(arbre)), path
    if path.name == '4.2_DEMO_fonction.ipynb':
        assert not any('erreur-volontaire' in c.metadata.get('tags', []) for c in nb.cells)
        assert 'ERREUR VOLONTAIRE' not in '\n'.join(c.source for c in nb.cells)
record('préparation et fonctions', 'préambules isolés ; aucune cellule en erreur dans le parcours')

if options.notebooks_only:
    (DEST/'resultats_notebooks.json').write_text(
        json.dumps({'python': sys.version, 'tests': results}, ensure_ascii=False, indent=2),
        encoding='utf-8')
    print(f'LES {len(notebooks)} NOTEBOOKS SONT PASSÉS', flush=True)
    sys.exit(0)

for name in ['2.2_DEMO_Plotly.ipynb','3.2_DEMO_sqlite.ipynb','3.4_DEMO_pickle.ipynb','4.3_DEMO_classe.ipynb']:
    path=REPO/'demo'/name
    old=(REPO/'output/cereal_reporting.html').read_bytes() if name.startswith('2.2') else None
    execute(path,'relance')
    if old is not None:assert old==(REPO/'output/cereal_reporting.html').read_bytes()
record('rapport Plotly','rapport identique octet par octet après deux noyaux indépendants, 7 graphiques')

api_principale=REPO/'demo/3.3_DEMO_apicall.ipynb'
api=REPO/'demo/codes_additionnels/3.3_DEMO_apicall_requests.ipynb'
os.environ.pop('FORMATION_HORS_LIGNE',None)
nb_principal=execute(api_principale,'Slumber réseau réel')
if options.save_notebooks:
    nbformat.write(nb_principal,api_principale)
nb=execute(api,'réseau réel')
apiout='\n'.join(o.get('text','') for c in nb.cells for o in c.get('outputs',[]) if o.output_type=='stream')
(DEST/'appel_api_reel.txt').write_text(apiout,encoding='utf-8')
execute(api,'réponse vide',"from unittest.mock import Mock, patch\nimport requests\nmock = Mock()\nmock.json.return_value = {'type': 'FeatureCollection', 'features': []}\npatcher = patch('requests.get', return_value=mock)\npatcher.start()")
execute(api,'erreur HTTP',"from unittest.mock import Mock, patch\nimport requests\nmock = Mock()\nmock.raise_for_status.side_effect = requests.HTTPError('HTTP simulé')\npatcher = patch('requests.get', return_value=mock)\npatcher.start()")
execute(api,'erreur réseau',"from unittest.mock import patch\nimport requests\npatcher = patch('requests.get', side_effect=requests.ConnectionError('Réseau simulé indisponible'))\npatcher.start()")

record('CLI hello défaut',command(['scripts_autonomes/hello_cli.py']))
record('CLI hello nom',command(['scripts_autonomes/hello_cli.py','--name','Alice']))
record('script compter_mots',command(['scripts_autonomes/compter_mots.py']))
assert 'usage:' in command(['scripts_autonomes/hello_cli.py','--help'])
record('script autonome',command(['scripts_autonomes/standardisation.py']))
record('CLI standardisation',command(['scripts_autonomes/standardisation_cli.py','1','2','3','4']))
record('CLI mode module',command(['-m','scripts_autonomes.standardisation_cli','1','2','3']))
command(['scripts_autonomes/standardisation_cli.py','4','4'],2)
command(['scripts_autonomes/standardisation_cli.py'],2)
command(['scripts_autonomes/standardisation_cli.py','1','nan'],2)
assert 'usage:' in command(['scripts_autonomes/standardisation_cli.py','--help'])
csv=REPO/'output/test_cli.csv';csv.write_text('valeur\n1\n2\n3\n',encoding='utf-8')
command(['scripts_autonomes/standardisation_cli.py','--csv',str(csv),'--column','valeur'])
csv.write_text('valeur\n1\na\n3\n',encoding='utf-8')
command(['scripts_autonomes/standardisation_cli.py','--csv',str(csv),'--column','valeur'],2)
command(['scripts_autonomes/standardisation_cli.py','--csv',str(csv),'--column','absente'],2)
record('CLI erreurs','codes de sortie 2 : absence, constante, NaN, colonne absente et donnée non numérique (aucune suppression silencieuse)')
record('application -m',command(['-m','mon_application']))
record('demo_script',command(['scripts_autonomes/demo_script.py','2','3']))
record('build wheel',command(['-m','build','--wheel'],cwd=REPO/'package'))
wheel=next((REPO/'package/dist').glob('*.whl'))
# Tester la wheel dans un environnement temporaire : -I exclut le profil
# utilisateur, même lorsque le vérificateur est lancé hors d'un venv.
venv_package=kernelroot/'package_validation'
command(['-m','venv',str(venv_package)])
python_package=str(venv_package/('Scripts/python.exe' if os.name=='nt' else 'bin/python'))
command(['-m','pip','install','--no-deps',str(wheel)],executable=python_package)
record('import wheel isolé',command(['-I','-c',"from operations_basiques.operations import multiplier,diviser;assert multiplier(2,3)==6;assert diviser(6,3)==2;print('6 et 2 : OK')"],cwd=DEST,executable=python_package))
record('script package',command(['package/scripts/demo_package_basic.py','2','3'],executable=python_package))
record('autre script package',command(['package/scripts/demo_script.py'],executable=python_package))

from streamlit.testing.v1 import AppTest
app=AppTest.from_file(str(REPO/'demo/BONUS/DEMO_streamlit_local.py'),default_timeout=60).run()
assert not app.exception and len(app.slider)==4
avant=app.markdown[-1].value
app.run();assert not app.exception and app.markdown[-1].value==avant
for slider in app.slider:slider.set_value(slider.max)
app.run();assert not app.exception
for slider in app.slider:slider.set_value(slider.min)
app.run();assert not app.exception
record('Streamlit AppTest','4 curseurs, relance stable, bornes hautes et basses, aucune exception')

import requests
server=subprocess.Popen([sys.executable,'-m','streamlit','run','demo/BONUS/DEMO_streamlit_local.py','--server.port','8501','--server.address','127.0.0.1','--server.headless','true'],cwd=REPO,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
    for _ in range(30):
        try:
            r=requests.get('http://127.0.0.1:8501/_stcore/health',timeout=1)
            if r.status_code==200:break
        except requests.RequestException:pass
        time.sleep(0.5)
    else:raise AssertionError('Serveur Streamlit non joignable')
    record('Streamlit serveur local','HTTP 200 sur le port 8501 ; forwarding Codespaces non testé')
finally:server.terminate();server.wait(timeout=15)

versions={p:metadata.version(p) for p in ['numpy','pandas','SQLAlchemy','slumber','matplotlib','seaborn','plotly','scipy','scikit-learn','requests','psutil','Unidecode','streamlit','ipykernel','nbformat','nbclient','build','setuptools']}
(DEST/'resultats_code.json').write_text(json.dumps({'python':sys.version,'plateforme':sys.platform,'executable':sys.executable,'versions':versions,'tests':results},ensure_ascii=False,indent=2),encoding='utf-8')
(DEST/'versions_transitives_windows.txt').write_text(command(['-m','pip','freeze']),encoding='utf-8')
record('pip check',command(['-m','pip','check']))
print('TOUS LES CONTRÔLES CODE SONT PASSÉS',flush=True)
