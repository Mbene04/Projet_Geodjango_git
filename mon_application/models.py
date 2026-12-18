from django.db  import models

class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering=['nom']
    def __str__(self):
        return self.nom
   

class Etablissement(models.Model):
    nom = models.CharField(max_length=180)
    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)

    geom=models.PointField(srid=4326, blank=True, null=True)
    commune = models.ForeignKey('communes.Commune', on_delete=models.PROTECT, blank=True, null=True)
    def __str__(self):
        return f'{self.nom}-{self.categorie}'

class Commune(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    poly = models.PolygonField(srid=4326, blank=True, null=True)

    class Meta:
        ordering=['nom']

    def __str__(self):
        return self.nom    

