
def stock():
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

    return produits

def afficher_stock(produits):
    print("Stock actuel :")