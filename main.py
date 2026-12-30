
from coffre import creer_cle, charger_cle, sauvegarder, charger
from gestion import (
    ajouter_compte,
    chercher_compte,
    modifier_compte,
    supprimer_compte
)


def main():
    try:
        cle = charger_cle()
        comptes = charger(cle)
    except FileNotFoundError:
        cle = creer_cle()
        comptes = []
        sauvegarder(comptes, cle)

    while True:
        print("\n===== SECUREPASS =====")
        print("1. Ajouter un compte")
        print("2. Rechercher un compte")
        print("3. Afficher les comptes")
        print("4. Modifier un compte")
        print("5. Supprimer un compte")
        print("6. Quitter")

        choix = input("\nVotre choix : ")

        if choix == "1":
            site = input("Nom du site : ")
            identifiant = input("Identifiant : ")
            mot_de_passe = input("Mot de passe : ")

            ajouter_compte(comptes, site, identifiant, mot_de_passe)
            sauvegarder(comptes, cle)
            print("Compte ajouté avec succès.")

        elif choix == "2":
            site = input("Site à rechercher : ")
            resultats = chercher_compte(comptes, site)
            print(resultats if resultats else "Aucun compte trouvé.")

        elif choix == "3":
            if comptes:
                for compte in comptes:
                    print(compte)
            else:
                print("Le coffre est vide.")

        elif choix == "4":
            site = input("Site : ")
            identifiant = input("Identifiant actuel : ")
            nouvel_identifiant = input("Nouvel identifiant (Entrée pour garder) : ")
            nouveau_mot_de_passe = input("Nouveau mot de passe (Entrée pour garder) : ")

            resultat = modifier_compte(
                comptes,
                site,
                identifiant,
                nouvel_identifiant or None,
                nouveau_mot_de_passe or None
            )

            if resultat:
                sauvegarder(comptes, cle)
                print("Compte modifié.")
            else:
                print("Compte introuvable.")

        elif choix == "5":
            site = input("Site : ")
            identifiant = input("Identifiant : ")

            if supprimer_compte(comptes, site, identifiant):
                sauvegarder(comptes, cle)
                print("Compte supprimé.")
            else:
                print("Compte introuvable.")

        elif choix == "6":
            print("Fermeture de SecurePass.")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
