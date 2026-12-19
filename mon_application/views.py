from django.shortcuts import render, redirect, get_object_or_404
from mon_application.models import Etablissement
from .forms import EtablissementForm, EtablissementModelForm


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