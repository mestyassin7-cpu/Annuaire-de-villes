
import requests


def chercher_ville(nom):
    """Rechercher une ville avec l'API Open-Meteo."""

    url = "https://geocoding-api.open-meteo.com/v1/search"

    parametres = {
        "name": nom,
        "count": 1,
        "language": "fr",
        "format": "json"
    }

    try:
        reponse = requests.get(
            url,
            params=parametres,
            timeout=10
        )

        if reponse.status_code != 200:
            print("Erreur : impossible de contacter l'API.")
            return None

        donnees = reponse.json()

        if not donnees.get("results"):
            print("Ville introuvable.")
            return None

        resultat = donnees["results"][0]

        ville = {
            "name": resultat.get("name"),
            "country": resultat.get("country", "Inconnu"),
            "latitude": resultat.get("latitude"),
            "longitude": resultat.get("longitude")
        }

        return ville

    except requests.exceptions.RequestException:
        print("Erreur de connexion Internet.")
        return None

    except ValueError:
        print("Erreur : réponse JSON invalide.")
        return None
