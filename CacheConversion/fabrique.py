# fabrique.py  ← À COMPLÉTER

from convertisseurs import ConvertisseurCSVversJSON, ConvertisseurJSONversCSV

def get_convertisseur(format_entree: str, format_sortie: str):
    _convertisseurs = {
        ("csv", "json"): ConvertisseurCSVversJSON,
        ("json", "csv"): ConvertisseurJSONversCSV,
    }

    cle = (format_entree.lower(), format_sortie.lower())
    classe = _convertisseurs.get(cle)
    if classe is None:
        raise ValueError(f"Conversion non supportée : {format_entree} → {format_sortie}")
    return classe()