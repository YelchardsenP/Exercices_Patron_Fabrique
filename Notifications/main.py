# main.py
from notifications import FabriqueNotification

canaux = ["console", "courriel", "sms"]

destinateur = {"console": "Alice", "courriel": "alice@example.com", "sms": "555-1234"}

for canal in canaux:
    notif = FabriqueNotification.creer_notification(canal)
    notif.envoyer(destinateur[canal], "Votre conversion est terminée.")

print()

try:
    FabriqueNotification.creer_notification("fax")
except ValueError as e:
    print(f"Erreur : {e}")