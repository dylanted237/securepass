
from pathlib import Path
from getpass import getpass

from main import main
from authentification import (
    creer_mot_de_passe_maitre,
    verifier_mot_de_passe_maitre
)


def lancer_application():
    print("==========================")
    print("      BIENVENUE SUR")
    print("       SECUREPASS")
    print("==========================")

    if not Path("auth.json").exists():
        print("\nCréation du mot de passe maître.")
        while True:
            mot_de_passe = getpass("Choisissez votre mot de passe maître : ")
            confirmation = getpass("Confirmez votre mot de passe : ")

            if mot_de_passe != confirmation:
                print("Les mots de passe ne correspondent pas.")
                continue

            try:
                creer_mot_de_passe_maitre(mot_de_passe)
                break
            except ValueError as erreur:
                print(erreur)

    print("\nConnexion à SecurePass")

    for tentative in range(3):
        mot_de_passe = getpass("Mot de passe maître : ")

        if verifier_mot_de_passe_maitre(mot_de_passe):
            print("Authentification réussie !")
            main()
            return

        print("Mot de passe incorrect.")

    print("Accès refusé. Nombre de tentatives dépassé.")


if __name__ == "__main__":
    lancer_application()
