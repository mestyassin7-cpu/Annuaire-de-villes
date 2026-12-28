
import json

FICHIER = "data.json"


def charger():
    """Lire les villes enregistrées."""
    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            return json.load(fichier)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Erreur : fichier JSON invalide.")
        return []


def sauvegarder(villes):
    """Enregistrer les villes dans le fichier JSON."""
    with open(FICHIER, "w", encoding="utf-8") as fichier:
        json.dump(villes, fichier, indent=4, ensure_ascii=False)


def ajouter(ville):
    """Ajouter une ville."""
    villes = charger()
    villes.append(ville)
    sauvegarder(villes)


def supprimer(nom):
    """Supprimer une ville par son nom."""
    villes = charger()

    nouvelles_villes = [
        ville for ville in villes
        if ville["name"].lower() != nom.lower()
    ]

    if len(nouvelles_villes) == len(villes):
        return False

    sauvegarder(nouvelles_villes)
    return True
