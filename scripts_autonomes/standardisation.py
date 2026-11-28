"""Centrer et réduire une série, avec l'écart-type de population (ddof=0)."""
import numpy as np


def standardisation(valeurs):
    """Renvoie un nouveau tableau de moyenne 0 et d'écart-type 1."""
    try:
        x = np.array(valeurs, dtype=float, copy=True)
    except (TypeError, ValueError) as exc:
        raise ValueError("Les valeurs doivent être numériques.") from exc
    if x.ndim != 1 or x.size == 0:
        raise ValueError("Une série non vide à une dimension est attendue.")
    if not np.isfinite(x).all():
        raise ValueError("Toutes les valeurs doivent être finies (sans NaN ni infini).")
    ecart_type = x.std(ddof=0)
    if not np.isfinite(ecart_type):
        raise ValueError("L'écart-type dépasse la capacité de calcul des float64.")
    if ecart_type == 0:
        raise ValueError("Une série constante ne peut pas être standardisée.")
    return (x - x.mean()) / ecart_type


def main():
    valeurs = np.array([1, 2, 3, 4])
    resultat = standardisation(valeurs)
    print("Valeurs originales :", valeurs)
    print("Valeurs standardisées :", resultat)
    print(f"Moyenne : {resultat.mean():.6f}, écart-type (ddof=0) : {resultat.std():.6f}")


if __name__ == '__main__':
    main()
