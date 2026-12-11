from abc import ABC, abstractmethod

class Convertisseur(ABC):
    @abstractmethod
    def envoyer(self, destinataire: str, message: str) -> None:
        pass

class ConvertisseurEmail(Convertisseur):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"Email envoyé à {destinataire} : {message}")

class ConvertisseurSMS(Convertisseur):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"SMS envoyé à {destinataire} : {message}")

class ConvertisseurConsole(Convertisseur):
    def envoyer(self, destinataire: str, message: str) -> None:
        print(f"Message envoyé sur console à {destinataire} : {message}")       

class FabriqueNotification:
    _convertisseurs = {
        "courriel" : ConvertisseurEmail,
        "sms" : ConvertisseurSMS,
        "console" : ConvertisseurConsole
    }


    @classmethod
    def creer_notification(cls, canal: str) ->  Convertisseur:
        cle = canal.lower()
        classe = cls._convertisseurs.get(cle)
        if classe is None:
            raise ValueError(f"Canal inconnu : {cle}")
        return classe()