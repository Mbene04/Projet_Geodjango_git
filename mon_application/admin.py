from django.contrib import admin

# Register your models here.
from mon_application.models import Categorie, Etablissement

admin.site.register(Categorie)
admin.site.register(Etablissement)
