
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


def ajouter_produit(inventaire, produits, nom, quantite, prix):
   #validation de securiter (n'est jamais faire confiance aux donnees entrant)
   if prix < 0 or quantite < 0:
       return {"succes": False, "erreur": "negatif"}
   
   #logique de mise a jour iou ajout

   if nom in inventaire:
       inventaire[nom]["quantite"] += quantite
       inventaire[nom]["prix"] = prix
       
    #on met a jour le prix avec les derniers saisies
       return {"succes": True, "action":"mise a jour"}
   else:
       inventaire[nom] = {"quantite": quantite, "prix": prix}
       return {"succes": True, "action":"ajouter"}


def achat_produit(inventaire, nom, quantite):
        # Vérifier si le produit existe dans l'inventaire
        produit = inventaire.get(nom)
        if not produit:
             return {"succes": False, "erreur": "introuvable."}
        # verification assez des stocks
        if produit["quantite"] < quantite:
            return {"succes": False, "erreur": "Stock insuffisant."}
        #3 action : on met a jour la donner
        produit["quantite"] -= quantite
        total = quantite * produit["prix"]
        #succes on renvoie les infos de la vente
        return {"succes": True, "total": total}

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


def interface_utilisateur(produits):
    while True:
            print("\nMenu:")
            print("1. Afficher les produits")
            print("2. Ajouter un produit")
            print("3. Acheter un produit")
            print("4. Quitter")

            choix = input("Entrez votre choix: ")

            if choix == "1":
                print("\nProduits disponibles:")
                for nom, details in produits.items():
                    print(f"{nom}: Quantité: {details['quantite']}, Prix: {details['prix']}$")
                    produits.get(nom, details)
                    choisir = input("Veuillez choisir un produit:")
                    
            elif choix == "2":
               nom = input("Veuillez entrez le nom du produit:")
               try:
                   #on essaie de convertir les entrees
                   quantite = int(input("quantite :"))
                   prix = float(input("Prix :"))
               except ValueError:
                   print("Erreur: Veuillez entrer des valeurs valides pour la quantité et le prix." )
                   #on utilise continue pour revenir au menu sans interrompre le programme
                   continue
               #on appelle la machine(la fonction qui effectue les calculs)
               resultat = ajouter_produit(produits, produits, nom, quantite, prix)
               #on intercepte le signal de return
               if resultat["succes"]:
                   if resultat["action"] == "ajouter":
                       print(f"{nom} ajouté avec succès.")
                   elif resultat["action"] == "mise a jour":
                       print(f"{nom} mis à jour avec succès.")
                   elif resultat["erreur"] == "negatif":
                        print("Erreur: La quantité et le prix doivent être des valeurs positives.") 

            elif choix == "3":
                 nom = input("Quel produit voulez-vous acheter ? : ")
                 try:
                    quantite = int(input("Quantité à acheter: "))
                 except ValueError:
                    print("Entrée invalide.")
                    return
                 
                 #on appelle la machine(la fonction qui effectue les calculs)
                 resultat = achat_produit(produits, nom, quantite)

                 #on intercepte le signal de return
                 if resultat["succes"]:
                    print(f"Achat réussi. {nom} | Quantité: {quantite} | Total: {resultat['total']}$")
                 else:
                     if resultat["erreur"] == "introuvable.":
                        print("Desoler nous n'avons pas ce produit.")
                     elif resultat["erreur"] == "Stock insuffisant.":
                        print("Pas assez des Stock disponible.")

                
            elif choix == "4":
                print("Au revoir!")
            break

interface_utilisateur(produits)