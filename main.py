
# Application de gestion des taches - Version 2

taches = []


def afficher_menu():
    print("\n=== GESTION DES TACHES ===")
    print("1. Ajouter une tache")
    print("2. Afficher les taches")
    print("3. Rechercher une tache")
    print("4. Modifier une tache")
    print("5. Supprimer une tache")
    print("6. Marquer une tache comme terminee")
    print("0. Quitter")


def ajouter_tache():
    titre = input("Titre de la tache : ").strip()

    if titre == "":
        print("Erreur : le titre ne peut pas etre vide.")
    else:
        taches.append({"titre": titre, "etat": "A faire"})
        print("Tache ajoutee avec succes.")


def afficher_taches():
    if len(taches) == 0:
        print("Aucune tache pour le moment.")
    else:
        print("\nListe des taches :")
        for i in range(len(taches)):
            print(i + 1, "-", taches[i]["titre"], "-", taches[i]["etat"])


def rechercher_tache():
    mot = input("Mot-cle a rechercher : ").strip().lower()
    trouve = False

    for i in range(len(taches)):
        if mot in taches[i]["titre"].lower():
            print(i + 1, "-", taches[i]["titre"], "-", taches[i]["etat"])
            trouve = True

    if not trouve:
        print("Aucune tache trouvee.")


def modifier_tache():
    afficher_taches()

    if len(taches) > 0:
        try:
            numero = int(input("Numero de la tache a modifier : "))

            if numero >= 1 and numero <= len(taches):
                nouveau_titre = input("Nouveau titre : ").strip()

                if nouveau_titre != "":
                    taches[numero - 1]["titre"] = nouveau_titre
                    print("Tache modifiee avec succes.")
                else:
                    print("Le titre ne peut pas etre vide.")
            else:
                print("Numero de tache invalide.")

        except ValueError:
            print("Veuillez saisir un numero valide.")


def supprimer_tache():
    afficher_taches()

    if len(taches) > 0:
        try:
            numero = int(input("Numero de la tache a supprimer : "))

            if numero >= 1 and numero <= len(taches):
                confirmation = input("Confirmer la suppression ? (oui/non) ")

                if confirmation.lower() == "oui":
                    taches.pop(numero - 1)
                    print("Tache supprimee avec succes.")
                else:
                    print("Suppression annulee.")
            else:
                print("Numero de tache invalide.")

        except ValueError:
            print("Veuillez saisir un numero valide.")


def terminer_tache():
    afficher_taches()

    if len(taches) > 0:
        try:
            numero = int(input("Numero de la tache terminee : "))

            if numero >= 1 and numero <= len(taches):
                taches[numero - 1]["etat"] = "Terminee"
                print("Tache marquee comme terminee.")
            else:
                print("Numero de tache invalide.")

        except ValueError:
            print("Veuillez saisir un numero valide.")


choix = ""

while choix != "0":
    afficher_menu()
    choix = input("Votre choix : ").strip()

    if choix == "1":
        ajouter_tache()
    elif choix == "2":
        afficher_taches()
    elif choix == "3":
        rechercher_tache()
    elif choix == "4":
        modifier_tache()
    elif choix == "5":
        supprimer_tache()
    elif choix == "6":
        terminer_tache()
    elif choix == "0":
        print("Au revoir !")
    else:
        print("Choix invalide, veuillez reessayer.")
