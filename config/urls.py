from django.contrib import admin
from django.urls import path
from etudiants.views import (
    home,
    liste_etudiants,
    ajouter_etudiant,
    modifier_etudiant,
    supprimer_etudiant,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", home, name="home"),  # 👈 page d’accueil
    path("etudiants/", liste_etudiants, name="liste_etudiants"),
    path("etudiants/ajouter/", ajouter_etudiant, name="ajouter_etudiant"),
    path("etudiants/modifier/<int:etudiant_id>/", modifier_etudiant, name="modifier_etudiant"),
    path("etudiants/supprimer/<int:etudiant_id>/", supprimer_etudiant, name="supprimer_etudiant"),
]
