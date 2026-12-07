def calcul_gain_perte(prix_ouverture, prix_cloture, taille_lot, valeur_pip, type_position):
    if type_position.lower() == "achat":
        variation = prix_cloture - prix_ouverture
    elif type_position.lower() == "vente":
        variation = prix_ouverture - prix_cloture
    else:
        return "Type de position invalide"
    
    gain_perte = variation * taille_lot * 100000 * (valeur_pip / 10)
    return round(gain_perte, 2)

def menu():
    print("=== CALCULATEUR DE GAIN/PERTE FOREX ===")
    while True:
        try:
            paire = input("Paire de devises (ex: EUR/USD) : ")
            type_position = input("Type de position (achat / vente) : ").lower()
            prix_ouverture = float(input("Prix d'ouverture : "))
            prix_cloture = float(input("Prix de clôture : "))
            taille_lot = float(input("Taille du lot (ex: 1 pour 100k) : "))
            valeur_pip = float(input("Valeur d’un pip (souvent 10) : "))

            resultat = calcul_gain_perte(
                prix_ouverture,
                prix_cloture,
                taille_lot,
                valeur_pip,
                type_position
            )

            print(f"\n>>> Résultat pour {paire} : {resultat} USD\n")

        except ValueError:
            print("Entrée invalide. Veuillez entrer des nombres valides.")
        
        choix = input("Voulez-vous faire un autre calcul ? (o/n) : ")
        if choix.lower() != 'o':
            print("Merci d'avoir utilisé le calculateur Forex !")
            break

menu()