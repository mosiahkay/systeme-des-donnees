
produits = {
        "pomme": {"quantite": 10, "prix": 1.5},
        "banane": {"quantite": 20, "prix": 0.5},
        "chips" : {"quantite": 15, "prix": 2.0},
        "biscuit": {"quantite": 30, "prix": 1.0},
        "orange": {"quantite": 25, "prix": 1.2},
        "chocolat": {"quantite": 5, "prix": 3.0},
        "eau": {"quantite": 50, "prix": 0.8},
        "soda": {"quantite": 40, "prix": 1.0},
        "cafe": {"quantite": 20, "prix": 2.5},
        "the": {"quantite": 15, "prix": 2.0},
    }

def afficher_produits(produits):
    print("\nProduits disponibles:")
    for nom, details in produits.items():
        print(f"{nom} | Quantité: {details['quantite']} | Prix: {details['prix']}$")


def ajouter_produit(produits):
    nom = input("Nom du produit: ")

    try:
        quantite = int(input("Quantité: "))
        prix = float(input("Prix: "))
    except ValueError:
        print("Entrée invalide.")
        return

    produits[nom] = {"quantite": quantite, "prix": prix}
    print(f"{nom} ajouté avec succès.")


def acheter_produit(produits):
    nom = input("Quel produit voulez-vous acheter ? ")

    if nom not in produits:
        print("Produit introuvable.")
        return

    try:
        quantite = int(input("Quantité à acheter: "))
    except ValueError:
        print("Entrée invalide.")
        return

    if quantite <= produits[nom]["quantite"]:
        produits[nom]["quantite"] -= quantite
        total = quantite * produits[nom]["prix"]
        print(f"--------- VOICI VOTRE REÇU ---------")
        print(f"Achat réussi. {nom} | Quantité: {quantite} | Total: {total}$")
    else:
        print("Stock insuffisant.")


def interface_utilisateur(produits):
    while True:
        print("\nMenu:")
        print("1. Afficher les produits")
        print("2. Ajouter un produit")
        print("3. Acheter un produit")
        print("4. Quitter")

        choix = input("Votre choix: ")

        if choix == "1":
            afficher_produits(produits)

        elif choix == "2":
            ajouter_produit(produits)

        elif choix == "3":
            acheter_produit(produits)

        elif choix == "4":
            print("Au revoir!")
            break

        else:
            print("Choix invalide.")


interface_utilisateur(produits)