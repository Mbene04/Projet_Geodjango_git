from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from mon_application.models import Etablissement
from .forms import EtablissementForm, EtablissementModelForm
from django.core.serializers import serialize
from django.http import HttpResponse
from .models import Commune

# Afficher la liste des établissements
def etablissements_list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


# Afficher les détails d'un établissement
def detail_etablissement(request, id):
    etablissement = get_object_or_404(Etablissement, id=id)
    context = {
        'etablissement': etablissement
    }
    return render(request, 'detail_etablissement.html', context)


# Page d'accueil
def home(request):
    return render(request, 'home.html')


# Créer un établissement
#def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementForm(request.POST)

        if form.is_valid():
            nom = form.cleaned_data['nom']
            categorie = form.cleaned_data['categorie']

            etablissement = Etablissement(nom=nom, categorie=categorie)
            etablissement.save()

            return redirect('etablissement_liste')

    else:
        form = EtablissementForm()

    return render(request, 'creer_etablissement.html', {'form': form})


def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)

        if form.is_valid():
            etablissement = form.save
            nom = form.cleaned_data['nom']
            categorie = form.cleaned_data['categorie']

            etablissement = Etablissement(nom=nom, categorie=categorie)
            etablissement.save()

            return redirect('etablissement_liste')

    else:
        form = EtablissementModelForm()

    return render(request, 'creer_etablissement.html', {'form': form})


def carte(request):
    return render(request, 'carte.html')

def geojson_data(request):
    geojson={
    "type": "FeatureCollection",
    "features": []
        }
    etablissements = Etablissement.objects.select_related('categorie').all()

    for eta in etablissements:
        geojson['features'].append({
            "type": "Feature",
            "properties":{
                "nom": eta.nom,
                "categorie": eta.categorie.nom
                },
            "geometry": {
                "type": "Point",
                "coordinates": [
                    eta.geom.x,
                    eta.geom.y
                    ]
                }   
                


        })
    return JsonResponse(geojson,json_dumps_params={
        "ensure_ascii": False
})    
def communes_geojson(request):
    communes = Commune.objects.all()

    data = serialize(
        'geojson',
        communes,
        geometry_field='poly',
        fields=('nom',)
    )

    return HttpResponse(data, content_type='application/json')