
from authentification import (
    creer_mot_de_passe_maitre,
    verifier_mot_de_passe_maitre
)

# Utiliser uniquement un mot de passe fictif pour ce test
mot_de_passe = "Test-SecurePass-2026!"

creer_mot_de_passe_maitre(mot_de_passe)

print("Bon mot de passe :",
      verifier_mot_de_passe_maitre(mot_de_passe))

print("Mauvais mot de passe :",
      verifier_mot_de_passe_maitre("Mauvais-Test-123!"))
