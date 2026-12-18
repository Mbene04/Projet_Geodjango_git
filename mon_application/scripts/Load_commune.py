from pathlib import Path

from django.contrib.gis.utils import LayerMapping
from mon_application.models import Commune


# Correspondance entre les champs du shapefile et le modèle Django
Layer_Mapping = {
    "nom": "NOM_COMM",
    "poly": "POLYGON",
}


# Dossier contenant le script
DOSSIER_SCRIPT = Path(__file__).resolve().parent

# Emplacements possibles du shapefile selon l'organisation des dossiers
CHEMINS_POSSIBLES = [
    DOSSIER_SCRIPT / "data" / "Com_dept_Thies" / "Limites_communes_thies.shp",
    DOSSIER_SCRIPT / "data" / "data" / "Com_dept_Thies" / "Limites_communes_thies.shp",
    DOSSIER_SCRIPT.parent / "script" / "data" / "data" / "Com_dept_Thies" / "Limites_communes_thies.shp",
]

# Recherche automatique du shapefile
communes_shp = next(
    (chemin for chemin in CHEMINS_POSSIBLES if chemin.is_file()),
    None
)


def run():

    print("Chargement des communes de Thiès...")

    # Vérification de l'existence du fichier
    if communes_shp is None:
        print("ERREUR : shapefile introuvable.")
        print("Emplacements recherchés :")

        for chemin in CHEMINS_POSSIBLES:
            print(chemin)

        return

    print(f"Shapefile trouvé : {communes_shp}")

    # Importation des communes dans PostgreSQL/PostGIS
    mapping = LayerMapping(
        Commune,
        str(communes_shp),
        Layer_Mapping,
        transform=True
    )

    mapping.save(strict=False)

    print("Importation des communes terminée avec succès !")