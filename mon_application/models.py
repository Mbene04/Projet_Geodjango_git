from django.contrib.gis.db import models


class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nom']
        verbose_name = "Catégorie"
        verbose_name_plural = "Catégories"

    def __str__(self):
        return self.nom


class Commune(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    poly = models.PolygonField(
        srid=4326,
        blank=True,
        null=True
    )

    class Meta:
        ordering = ['nom']
        verbose_name = "Commune"
        verbose_name_plural = "Communes"

    def __str__(self):
        return self.nom


class Etablissement(models.Model):
    nom = models.CharField(max_length=180)

    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.PROTECT,
        related_name='etablissements'
    )

    geom = models.PointField(
        srid=4326,
        blank=True,
        null=True
    )

    commune = models.ForeignKey(
        Commune,
        on_delete=models.PROTECT,
        blank=True,
        null=True,
        related_name='etablissements'
    )

    class Meta:
        ordering = ['nom']
        verbose_name = "Établissement"
        verbose_name_plural = "Établissements"

    def __str__(self):
        return f'{self.nom} - {self.categorie}'