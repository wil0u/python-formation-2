"""Réutiliser la fonction de la démonstration depuis une CLI."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
if __package__:
    from .standardisation import standardisation
else:
    from standardisation import standardisation


def main():
    parser = argparse.ArgumentParser(description='Standardiser une série (ddof=0).')
    parser.add_argument('values', nargs='*', type=float, help='Valeurs numériques')
    parser.add_argument('--csv', type=Path, help='Fichier CSV')
    parser.add_argument('--column', help='Colonne numérique du CSV')
    parser.add_argument('--sep', default=';', help='Séparateur du CSV')
    args = parser.parse_args()
    if bool(args.csv) == bool(args.values):
        parser.error('Donnez soit des valeurs, soit --csv avec --column.')
    if args.column and not args.csv:
        parser.error('--column exige --csv.')
    try:
        if args.csv:
            if not args.column:
                parser.error('--csv exige --column.')
            df = pd.read_csv(args.csv, sep=args.sep)
            valeurs = pd.to_numeric(df[args.column], errors='raise').to_numpy()
        else:
            valeurs = args.values
        resultat = standardisation(valeurs)
    except (OSError, KeyError, ValueError, pd.errors.ParserError) as erreur:
        parser.error(str(erreur))
    print(np.array2string(resultat, precision=6, separator=', '))
    print(f'Moyenne : {resultat.mean():.6f}, écart-type : {resultat.std(ddof=0):.6f}')


if __name__ == '__main__':
    main()
