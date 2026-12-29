from fuites import nombre_de_fuites


def controler(mot_de_passe, comptes):
    alertes = []

    # Vérifier la longueur
    if len(mot_de_passe) < 12:
        alertes.append("Mot de passe trop court (12 caractères minimum).")

    # Vérifier la réutilisation
    reutilisations = sum(
        1 for compte in comptes
        if compte.get("mot_de_passe") == mot_de_passe
    )

    if reutilisations > 1:
        alertes.append("Mot de passe réutilisé sur plusieurs comptes.")

    # Vérifier les fuites
    try:
        nombre = nombre_de_fuites(mot_de_passe)

        if nombre > 0:
            alertes.append(
                f"Mot de passe trouvé dans {nombre} fuite(s) connue(s)."
            )

    except Exception:
        alertes.append("Vérification des fuites impossible.")

    return alertes