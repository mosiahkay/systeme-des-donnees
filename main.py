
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


def ajouter_produit(produits, nom, quantite, prix):
    produits[nom] = {"quantite": quantite, "prix": prix},
    produits.append(produits)

    ajouter_produit()

def interface_utilisateur(produits):
    while True:
        try:
            print("\nMenu:")
            print("1. Afficher les produits")
            print("2. Ajouter un produit")
            print("3. Quitter")
            choix = input("Entrez votre choix: ")
        except ValueError:
            print("Entrée invalide. Veuillez réessayer.")
            if choix == "1":
                print("\nProduits disponibles:")
                for nom, details in produits.items():
                    print(f"{nom}: Quantité: {details['quantite']}, Prix: {details['prix']}$")
                    produits.get(nom, details)
                    choisir = input("Veuillez choisir un produit:")
                    
            elif choix == "2":
                nom = input("Entrez le nom du produit:")
                quantite = int(input("Entrez la quantité:"))
                prix = float(input("Entrez le prix:"))  
                ajouter_produit(produits, nom, quantite, prix)
            elif choix == "3":
                print("Au revoir!")
            break

interface_utilisateur(produits)

def achat_produit(interface_utilisateur):
        if choisir in produits:
            quantite_achat = int(input("Entrez la quantité à acheter:"))
            if quantite_achat <= produits[choisir]:
                produits[choisir]["quantite"] -= quantite_achat
                print(f"Vous avez acheté {quantite_achat} {choisir}(s).")
            else:
                print("Quantité insuffisante en stock.")
achat_produit(produits)

def vendre_produit(nom, quantite, prix):

    print("Bienvenue dans notre magasin!")
    print("------- Votre Facture -------")

    if quantite in produits == 0:
        print("Quantité insuffisante en stock.")

    if nom in produits:
            produits[nom]["quantite"] += quantite
            produits[nom]["prix"] = prix

            produits[quantite] =  quantite - 1

            total = quantite * prix
            print(f"Vous avez acheter {quantite} {nom}(s) pour un total) de {total}$")