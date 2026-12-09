
import math


def calculer_discriminant(a: int, b: int, c: int) -> int:
    """Calcule le discriminant."""
    return b ** 2 - 4 * a * c


def resoudre_equation(a: int, b: int, c: int) -> dict:
    """Résout une équation du second degré."""

    # Vérification des coefficients
    if any(type(value) is not int for value in (a, b, c)):
        raise ValueError("Les coefficients doivent être des entiers.")

    if a == 0:
        raise ValueError("Le coefficient a doit être différent de 0.")

    # Calcul du discriminant
    delta = calculer_discriminant(a, b, c)

    # Cas 1 : deux solutions réelles
    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)

        return {
            "delta": delta,
            "solutions": [x1, x2],
            "message": "Deux solutions réelles distinctes"
        }

    # Cas 2 : une solution réelle
    if delta == 0:
        x = -b / (2 * a)

        return {
            "delta": delta,
            "solutions": [x],
            "message": "Une seule solution réelle"
        }

    # Cas 3 : aucune solution réelle
    return {
        "delta": delta,
        "solutions": [],
        "message": "Pas de solution réelle"
    }
