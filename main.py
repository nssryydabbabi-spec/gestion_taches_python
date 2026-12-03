taches = []

while True:
    print("\n=== GESTION DES TACHES ===")
    print("1 - Ajouter une tache")
    print("2 - Afficher les taches")
    print("3 - Rechercher une tache")
    print("4 - Modifier une tache")
    print("5 - Marquer une tache comme terminee")
    print("0 - Quitter")

    choix = input("Votre choix : ")

    # 1 - Ajouter une tache
    if choix == "1":
        titre = input("Titre de la tache : ")
        if titre.strip() == "":
            print("Erreur : le titre ne peut pas etre vide.")
        else:
            taches.append({"titre": titre, "statut": "A faire"})
            print("Tache ajoutee avec succes.")

    # 2 - Afficher les taches
    elif choix == "2":
        if len( taches ) == 0:
            print("Aucune tache enregistree.")
        else:
            print("\n=== MES TACHES ===")
            for i in range(len(taches)):
                print(f"{i + 1} - {taches[i]['titre']} [{taches[i]['statut']}]")

    # 3 - Rechercher une tache
    elif choix == "3":
        mot_cle = input("Mot-cle a rechercher : ")
        trouve = False
        for i in range(len(taches)):
            if mot_cle.lower() in taches[i]["titre"].lower():
                print(f"{i + 1} - {taches[i]['titre']} [{taches[i]['statut']}]")
                trouve = True
        if not trouve:
            print("Aucune tache correspondante.")

    # 4 - Modifier une tache
    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tache a modifier.")
        else:
            num = input("Numero de la tache a modifier : ")
            if num.isdigit() and 1 <= int(num) <= len(taches):
                nouveau_titre = input("Nouveau titre : ")
                if nouveau_titre.strip() == "":
                    print("Erreur : le titre ne peut pas etre vide.")
                else:
                    taches[int(num) - 1]["titre"] = nouveau_titre
                    print("Tache modifiee avec succes.")
            else:
                print("Erreur : numero de tache inexistant.")

    # 5 - Marquer comme terminee
    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tache disponible.")
        else:
            num = input("Numero de la tache terminee : ")
            if num.isdigit() and 1 <= int(num) <= len(taches):
                taches[int(num) - 1]["statut"] = "Terminee"
                print("Tache marquee comme terminee.")
            else:
                print("Erreur : numero de tache inexistant.")

    # 0 - Quitter
    elif choix == "0":
        print("Au revoir !")
        break

    # Choix invalide
    else:
        print("Choix invalide. Veuillez reessayer.")