
def ajouter_compte(comptes, site, identifiant, mot_de_passe):
    if not site or not identifiant or not mot_de_passe:
        raise ValueError("Tous les champs sont obligatoires.")

    compte = {
        "site": site,
        "identifiant": identifiant,
        "mot_de_passe": mot_de_passe
    }

    comptes.append(compte)
    return comptes


def chercher_compte(comptes, site):
    return [
        compte for compte in comptes
        if compte["site"].lower() == site.lower()
    ]


def modifier_compte(
    comptes, site, identifiant,
    nouvel_identifiant=None,
    nouveau_mot_de_passe=None
):
    for compte in comptes:
        if (
            compte["site"] == site
            and compte["identifiant"] == identifiant
        ):
            if nouvel_identifiant is not None:
                compte["identifiant"] = nouvel_identifiant

            if nouveau_mot_de_passe is not None:
                compte["mot_de_passe"] = nouveau_mot_de_passe

            return True

    return False


def supprimer_compte(comptes, site, identifiant):
    for compte in comptes:
        if (
            compte["site"] == site
            and compte["identifiant"] == identifiant
        ):
            comptes.remove(compte)
            return True

    return False
