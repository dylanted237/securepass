
import secrets
import string

SYMBOLES = "!@#$%&*-_=+?"

GROUPES = [
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    SYMBOLES
]


def generer(longueur=20):

    if longueur < 12:
        raise ValueError("12 caractères minimum")

    tous = "".join(GROUPES)

    while True:
        mot = "".join(
            secrets.choice(tous)
            for _ in range(longueur)
        )

        if all(
            any(c in groupe for c in mot)
            for groupe in GROUPES
        ):
            return mot


if __name__ == "__main__":
    print(generer())
