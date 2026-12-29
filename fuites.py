import hashlib
import requests


def nombre_de_fuites(mot_de_passe):
    empreinte = hashlib.sha1(
        mot_de_passe.encode(),
        usedforsecurity=False
    )
    empreinte = empreinte.hexdigest().upper()

    debut, fin = empreinte[:5], empreinte[5:]

    reponse = requests.get(
        f"https://api.pwnedpasswords.com/range/{debut}",
        headers={"Add-Padding": "true"},
        timeout=5,
    )

    reponse.raise_for_status()

    for ligne in reponse.text.splitlines():
        suite, nombre = ligne.split(":")
        if suite == fin:
            return int(nombre)

    return 0