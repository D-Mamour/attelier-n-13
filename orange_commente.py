# Initialisation des variables globales
solde = 3000              # Solde principal de l'utilisateur
mot_de_passe = "1250"     # Mot de passe pour l'authentification
solde_credit = 0          # Crédit acheté
montant_transfert = 0    # Total des montants transférés


# Fonction de vérification du mot de passe
def verification():
    tentative = 3  # Nombre de tentatives autorisées

    # Boucle tant qu'il reste des tentatives
    while tentative > 0:
        mdp = input("Veuillez saisir votre mot de passe (0 pour annuler) : ").strip()

        # Annulation de l'opération
        if mdp == "0":
            return False

        # Mot de passe correct
        if mdp == mot_de_passe:
            print("Mot de passe correct.")
            return True

        # Mot de passe incorrect
        tentative -= 1
        print(f"Mot de passe incorrect. Tentatives restantes : {tentative}")

    # Tentatives épuisées
    print("Nombre de tentatives épuisé.")
    return False


# Fonction pour consulter le solde
def consulter_le_solde():
    # Vérification du mot de passe avant affichage
    if verification():
        print(f"Votre solde est : {solde} FCFA")


# Fonction pour acheter du crédit
def acheter_du_credit():
    global solde, solde_credit  # Accès aux variables globales

    # Vérification du mot de passe
    if not verification():
        return

    # Boucle pour saisir un montant valide
    while True:
        try:
            montant = int(input("Montant de crédit à acheter (0 pour quitter) : "))

            # Quitter l'opération
            if montant == 0:
                break

            # Vérification du montant
            if montant < 0:
                print("Montant invalide.")
            elif montant > solde:
                print("Solde insuffisant.")
            else:
                # Débit du solde et ajout du crédit
                solde -= montant
                solde_credit += montant
                print("Achat réussi.")
                print("Nouveau solde :", solde)
                break

        # Gestion des erreurs de saisie
        except ValueError:
            print("Veuillez entrer un nombre valide.")


# Fonction pour effectuer un transfert
def effectuer_un_transfert():
    global solde, montant_transfert  # Accès aux variables globales

    # Vérification du mot de passe
    if not verification():
        return

    # Saisie et validation du numéro du destinataire
    while True:
        destinataire = input("Numéro du destinataire (77xxxxxxx ou 78xxxxxxx) : ").replace(" ", "")

        # Vérification du format du numéro
        if (
            len(destinataire) == 9
            and destinataire.isdigit()
            and (destinataire.startswith("77") or destinataire.startswith("78"))
        ):
            break
        print("Numéro invalide.")

    # Saisie du montant à transférer
    try:
        montant = int(input("Montant à transférer : "))

        # Vérification du montant
        if montant <= 0:
            print("Montant invalide.")
        elif montant > solde:
            print("Solde insuffisant.")
        else:
            # Débit du solde et enregistrement du transfert
            solde -= montant
            montant_transfert += montant
            print("Transfert effectué vers :", destinataire)
            print("Montant transféré :", montant)
            print("Nouveau solde :", solde)

    except ValueError:
        print("Veuillez entrer un nombre valide.")


# Menu principal Orange Money
def menu_orange_money():
    while True:
        print("""
1. Consulter le solde
2. Acheter du crédit
3. Effectuer un transfert
0. Retour
9. Quitter
""")
        choix = input("Votre choix : ").strip()

        # Traitement du choix utilisateur
        if choix == "1":
            consulter_le_solde()
        elif choix == "2":
            acheter_du_credit()
        elif choix == "3":
            effectuer_un_transfert()
        elif choix == "0":
            break
        elif choix == "9":
            print("Merci. Au revoir.")
            exit()
        else:
            print("Choix invalide.")


# Menu USSD principal
def menu_ussd():
    while True:
        code = input("Entrez #144# pour accéder au menu ou 0 pour quitter : ").strip()

        if code == "#144#":
            menu_orange_money()
        elif code == "0":
            print("Merci à la prochaine.")
            break
        else:
            print("Code USSD invalide.")


# Lancement du programme
menu_ussd()
