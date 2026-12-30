
import json
from pathlib import Path
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

FICHIER_AUTH = Path("auth.json")
hasher = PasswordHasher()


def creer_mot_de_passe_maitre(mot_de_passe):
    if len(mot_de_passe) < 12:
        raise ValueError("Le mot de passe doit contenir au moins 12 caractères.")

    empreinte = hasher.hash(mot_de_passe)

    FICHIER_AUTH.write_text(
        json.dumps({"empreinte": empreinte}),
        encoding="utf-8"
    )


def verifier_mot_de_passe_maitre(mot_de_passe):
    if not FICHIER_AUTH.exists():
        return False

    donnees = json.loads(FICHIER_AUTH.read_text(encoding="utf-8"))

    try:
        return hasher.verify(donnees["empreinte"], mot_de_passe)
    except VerifyMismatchError:
        return False
