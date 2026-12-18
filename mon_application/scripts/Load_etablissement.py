from pathlib import Path
import unicodedata

from django.contrib.gis.gdal import DataSource
from django.contrib.gis.geos import GEOSGeometry
from django.db import transaction

from mon_application.models import Etablissement, Categorie, Commune


# =====================================================
# 1. CHEMIN DU SHAPEFILE
# =====================================================

sante_shp = (
    Path(__file__).resolve().parent
    / 'data'
    / 'data'
    / 'Sante_thies'
    / 'sante_thies.shp'
)


# =====================================================
# 2. NORMALISATION DES TEXTES
# =====================================================

def normaliser(texte):
    texte = str(texte).strip().upper()
    texte = unicodedata.normalize('NFD', texte)

    texte = ''.join(
        c for c in texte
        if unicodedata.category(c) != 'Mn'
    )

    return ' '.join(texte.split())


# =====================================================
# 3. CORRESPONDANCE DES CATÉGORIES
# =====================================================

categories_mapping = {
    'HOPITAL PRIVE': 'Hôpital privé',
    'HOPITAL PUBLIC': 'Hôpital public',
    'CENTRE DE SANTE': 'Centre de santé',
    'CENTRE MEDICO SOCIAL': 'Centre médico-social',
    'POSTE DE SANTE': 'Poste de santé',
}


# =====================================================
# 4. CORRESPONDANCE DES COMMUNES
# =====================================================

communes_mapping = {
    'KEUR MOUSSA': 'KEUR MOUSSEU (KEUR MOUSSA)',
    'TASSETE': 'TASSETTE',
}


# =====================================================
# 5. FONCTION PRINCIPALE D'IMPORTATION
# =====================================================

def run():

    print("\n===== IMPORTATION DES ETABLISSEMENTS =====")

    # Vérifier l'existence du shapefile
    if not sante_shp.exists():
        print("ERREUR : shapefile introuvable.")
        print(sante_shp)
        return

    # Charger le shapefile
    ds = DataSource(str(sante_shp))
    layer = ds[0]

    print("Nombre d'entités dans le shapefile :", len(layer))


    # =================================================
    # 6. PRÉPARER LES CATÉGORIES
    # =================================================

    categories_db = {}

    for valeur in categories_mapping.values():

        categorie, created = Categorie.objects.get_or_create(
            nom=valeur
        )

        categories_db[normaliser(valeur)] = categorie


    # =================================================
    # 7. PRÉPARER LES COMMUNES
    # =================================================

    communes_db = {
        normaliser(c.nom): c
        for c in Commune.objects.all()
    }

    # Ajouter les correspondances des communes
    for alias, nom_reel in communes_mapping.items():

        commune = communes_db.get(normaliser(nom_reel))

        if commune:
            communes_db[normaliser(alias)] = commune


    # Compteurs
    importes = 0
    ignores = 0
    deja_presents = 0


    # =================================================
    # 8. IMPORTATION DES ÉTABLISSEMENTS
    # =================================================

    with transaction.atomic():

        for feature in layer:

            nom = feature.get('DESIGNATIO')
            descriptif = feature.get('DESCRIPTIF')
            nom_commune = feature.get('CCRCA')


            # Vérifier les informations obligatoires
            if not nom or not descriptif or not nom_commune:

                print("Enregistrement ignoré : information manquante.")
                ignores += 1
                continue


            # Récupérer la catégorie
            categorie_nom = categories_mapping.get(
                normaliser(descriptif)
            )

            if not categorie_nom:

                print("Catégorie inconnue :", descriptif)
                ignores += 1
                continue

            categorie = categories_db[normaliser(categorie_nom)]


            # Récupérer la commune
            commune_nom = normaliser(nom_commune)

            commune = communes_db.get(commune_nom)

            if not commune:

                print("Commune introuvable :", nom_commune)
                ignores += 1
                continue


            # Vérifier la géométrie
            if not feature.geom:

                print("Géométrie absente :", nom)
                ignores += 1
                continue


            # Transformer la géométrie de EPSG:32628 vers EPSG:4326
            geom = GEOSGeometry(feature.geom.wkt, srid=32628)
            geom.transform(4326)


            # =============================================
            # 9. DÉTECTION DES DOUBLONS
            # =============================================

            # On vérifie le nom, la catégorie, la commune
            # ET la géométrie pour distinguer deux établissements
            # qui portent le même nom mais sont situés
            # à des endroits différents.

            existant = Etablissement.objects.filter(
                nom=str(nom).strip(),
                categorie=categorie,
                commune=commune,
                geom=geom
            ).exists()


            # =============================================
            # 10. CRÉATION DE L'ÉTABLISSEMENT
            # =============================================

            if not existant:

                Etablissement.objects.create(
                    nom=str(nom).strip(),
                    categorie=categorie,
                    commune=commune,
                    geom=geom
                )

                importes += 1

                print("Importé :", nom, "|", commune.nom)

            else:

                deja_presents += 1


    # =================================================
    # 11. BILAN FINAL
    # =================================================

    print("\n===== BILAN DE L'IMPORTATION =====")

    print("Nouveaux établissements importés :", importes)
    print("Établissements déjà présents :", deja_presents)
    print("Enregistrements ignorés :", ignores)

    print("Total dans la base :", Etablissement.objects.count())

    print("\nImportation terminée !")