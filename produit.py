
import donnees
import api


def afficher_villes():
    villes = donnees.charger()

    if not villes:
        print("\nAucune ville enregistrée.")
        return

    print("\n===== LISTE DES VILLES =====")

    for ville in villes:
        print("-------------------------")
        print("Nom :", ville["name"])
        print("Pays :", ville["country"])
        print("Latitude :", ville["latitude"])
        print("Longitude :", ville["longitude"])


def ajouter_ville():
    nom = input("\nDonner le nom de la ville : ").strip()

    if not nom:
        print("Erreur : le nom est obligatoire.")
        return

    villes = donnees.charger()

    for ville in villes:
        if ville["name"].lower() == nom.lower():
            print("Cette ville existe déjà.")
            return

    nouvelle_ville = api.chercher_ville(nom)

    if nouvelle_ville is not None:
        donnees.ajouter(nouvelle_ville)
        print("Ville ajoutée avec succès !")


def rechercher_ville():
    nom = input("\nNom de la ville à rechercher : ").strip()

    villes = donnees.charger()

    for ville in villes:
        if ville["name"].lower() == nom.lower():
            print("\nVille trouvée :")
            print("Nom :", ville["name"])
            print("Pays :", ville["country"])
            print("Latitude :", ville["latitude"])
            print("Longitude :", ville["longitude"])
            return

    print("Ville non trouvée dans la liste.")


def supprimer_ville():
    nom = input("\nNom de la ville à supprimer : ").strip()

    resultat = donnees.supprimer(nom)

    if resultat:
        print("Ville supprimée avec succès !")
    else:
        print("Ville introuvable.")


def menu():
    while True:
        print("\n===== ANNUAIRE DE VILLES =====")
        print("1. Ajouter une ville")
        print("2. Afficher les villes")
        print("3. Rechercher une ville")
        print("4. Supprimer une ville")
        print("5. Quitter")

        choix = input("\nVotre choix : ").strip()

        if choix == "1":
            ajouter_ville()

        elif choix == "2":
            afficher_villes()

        elif choix == "3":
            rechercher_ville()

        elif choix == "4":
            supprimer_ville()

        elif choix == "5":
            print("Merci ! Au revoir.")
            break

        else:
            print("Choix invalide. Réessayez.")


if __name__ == "__main__":
    menu()
