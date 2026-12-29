import json
from pathlib import Path
from cryptography.fernet import Fernet, InvalidToken


def creer_cle(chemin="cle.key"):
    cle = Fernet.generate_key()
    Path(chemin).write_bytes(cle)
    return cle


def charger_cle(chemin="cle.key"):
    return Path(chemin).read_bytes()


def sauvegarder(coffre, cle, chemin="coffre.enc"):
    fernet = Fernet(cle)
    donnees = json.dumps(coffre).encode("utf-8")
    chiffre = fernet.encrypt(donnees)
    Path(chemin).write_bytes(chiffre)


def charger(cle, chemin="coffre.enc"):
    fernet = Fernet(cle)
    chiffre = Path(chemin).read_bytes()
    donnees = fernet.decrypt(chiffre)
    return json.loads(donnees.decode("utf-8"))