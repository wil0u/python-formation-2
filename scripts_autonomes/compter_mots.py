"""Corrigé du TP texte : une fonction réutilisable et un appel de démonstration."""

from collections import Counter


def compter_mots(texte: str) -> Counter:
    """Compte les mots sans distinguer la casse, en séparant sur les blancs."""
    return Counter(texte.casefold().split())


if __name__ == "__main__":
    print(compter_mots("Bonjour   Python\nbonjour"))
