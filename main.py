
# Application Python de gestion des tâches

taches = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1 - Ajouter une tâche")
    print("2 - Afficher les tâches")
    print("3 - Rechercher une tâche")
    print("4 - Modifier une tâche")
    print("5 - Supprimer une tâche")
    print("6 - Marquer comme terminée")
    print("0 - Quitter")

    choix = input("Votre choix : ")

    # 1 - Ajouter une tâche
    if choix == "1":
        titre = input("Titre de la tâche : ")

        if titre.strip() == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches.append({"titre": titre, "etat": "À faire"})
            print("Tâche ajoutée avec succès.")

    # 2 - Afficher les tâches
    elif choix == "2":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            print("\n=== MES TÂCHES ===")

            for i in range(len(taches)):
                print(i + 1, "-", taches[i]["titre"], "-", taches[i]["etat"])

    # 3 - Rechercher une tâche
    elif choix == "3":
        mot_cle = input("Mot-clé à rechercher : ")
        trouve = False

        for i in range(len(taches)):
            if mot_cle.lower() in taches[i]["titre"].lower():
                print(i + 1, "-", taches[i]["titre"], "-", taches[i]["etat"])
                trouve = True

        if trouve == False:
            print("Aucune tâche correspondante.")

    # 4 - Modifier une tâche
    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tâche à modifier.")
        else:
            print("\n=== MES TÂCHES ===")

            for i in range(len(taches)):
                print(i + 1, "-", taches[i]["titre"])

            try:
                numero = int(input("Numéro de la tâche à modifier : "))

                if numero < 1 or numero > len(taches):
                    print("Erreur : numéro de tâche inexistant.")
                else:
                    nouveau_titre = input("Nouveau titre : ")

                    if nouveau_titre.strip() == "":
                        print("Erreur : le titre ne peut pas être vide.")
                    else:
                        taches[numero - 1]["titre"] = nouveau_titre
                        print("Tâche modifiée avec succès.")

            except ValueError:
                print("Erreur : veuillez saisir un numéro valide.")

    # 5 - Supprimer une tâche
    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tâche à supprimer.")
        else:
            print("\n=== MES TÂCHES ===")

            for i in range(len(taches)):
                print(i + 1, "-", taches[i]["titre"])

            try:
                numero = int(input("Numéro de la tâche à supprimer : "))

                if numero < 1 or numero > len(taches):
                    print("Erreur : numéro de tâche inexistant.")
                else:
                    confirmation = input(
                        "Voulez-vous vraiment supprimer cette tâche ? (o/n) : "
                    )

                    if confirmation.lower() == "o":
                        taches.pop(numero - 1)
                        print("Tâche supprimée avec succès.")
                    else:
                        print("Suppression annulée.")

            except ValueError:
                print("Erreur : veuillez saisir un numéro valide.")

    # 6 - Marquer comme terminée
    elif choix == "6":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            print("\n=== MES TÂCHES ===")

            for i in range(len(taches)):
                print(i + 1, "-", taches[i]["titre"], "-", taches[i]["etat"])

            try:
                numero = int(input("Numéro de la tâche à terminer : "))

                if numero < 1 or numero > len(taches):
                    print("Erreur : numéro de tâche inexistant.")

                elif taches[numero - 1]["etat"] == "Terminée":
                    print("Cette tâche est déjà terminée.")

                else:
                    taches[numero - 1]["etat"] = "Terminée"
                    print("La tâche est maintenant terminée !")

            except ValueError:
                print("Erreur : veuillez saisir un numéro valide.")

    # 0 - Quitter
    elif choix == "0":
        print("Au revoir !")
        break

    # Choix invalide
    else:
        print("Choix invalide. Veuillez reessayer.")
        print("Choix invalide. Veuillez réessayer.")
