taches = []
while True:
    print("\n=== GESTION DES TACHES ===")
    print("1. ajouter une tache")
    print("2. afficher les taches")
    print("3. rechercher une tache")
    print("0. quitter")

    choix = input("votre choix :")
    if choix == "1":
        titre = input("titre de la tache :")
        if titre.strip() == "" :
            print("erreur : la titre ne peut pas etre vide")
        else:
            taches.append(titre)
            print("tache ajoutee avec succes")
    elif choix == "2":
        if len(taches) == 0:
            print("aucune tache enregistree")
        else:
            print("\nliste des taches :")
            for numero, titre in enumerate(taches,start=1):
                print(numero, "-", titre)
    elif choix == "3":
        mot_cle = input("mot_cle a rechercher :") # test recherche
        trouve = False
        for numero, titre in enumerate(taches,start=1):
            if mot_cle.lower() in titre.lower():
                print(numero, "-", titre)
                trouve = True
        if not trouve :
            print("aucune tache trouvee")
    elif choix == "0" :
        print("au revoir !")
        break
    else:
        print("choix invalide reessayez")