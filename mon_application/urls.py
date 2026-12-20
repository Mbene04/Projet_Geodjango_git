from django.contrib import admin
from django.urls import path
from mon_application import views

urlpatterns = [
    #path('admin/', admin.site.urls),
    path('',views.home, name='home'),
    path('etablissements/',views.etablissements_list, name='etablissement_liste'),
    path('detail_etablissement/<int:id>/', views.detail_etablissement, name='detail_etablissement'),
    path('creer_etablissement/', views.creer_etablissement, name='creer_etablissement'),
    path('carte/', views.carte, name='carte'),
    path('geojson_etalissement/', views.geojson_data, name='geojson_data'),
    path('communes/', views.communes_geojson, name='communes_geojson'),
]
