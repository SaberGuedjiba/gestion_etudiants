from django.shortcuts import render, redirect
from django.contrib import messages
import sqlite3

# Fonction de connexion à la base SQLite
def get_connection():
    return sqlite3.connect("db.sqlite3")


# Vue Accueil
def home(request):
    return render(request, "home.html")


# Vue Liste des étudiants (avec mode édition en ligne)
def liste_etudiants(request):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM etudiants")
    etudiants = cursor.fetchall()
    conn.close()

    # Vérifie si on est en mode édition (id de l'étudiant à modifier)
    edit_id = request.GET.get("edit")

    return render(
        request,
        "liste_etudiants.html",
        {"etudiants": etudiants, "edit_id": edit_id},
    )


# Vue Ajouter un étudiant
def ajouter_etudiant(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        age = request.POST.get("age")
        inscrit = 1 if request.POST.get("inscrit") else 0

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO etudiants (nom, prenom, email, age, inscrit) VALUES (?, ?, ?, ?, ?)",
            (nom, prenom, email, age, inscrit),
        )
        conn.commit()
        conn.close()

        messages.success(request, "✅ Étudiant ajouté avec succès !")
        return redirect("liste_etudiants")

    return render(request, "ajouter_etudiant.html")


# Vue Modifier un étudiant (inline dans la liste)
def modifier_etudiant(request, etudiant_id):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        email = request.POST.get("email")
        age = request.POST.get("age")
        inscrit = 1 if request.POST.get("inscrit") else 0

        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE etudiants SET nom=?, prenom=?, email=?, age=?, inscrit=? WHERE id=?",
            (nom, prenom, email, age, inscrit, etudiant_id),
        )
        conn.commit()
        conn.close()

        messages.success(request, "✏️ Étudiant modifié avec succès !")

    # Après modification, retour à la liste
    return redirect("liste_etudiants")


# Vue Supprimer un étudiant
def supprimer_etudiant(request, etudiant_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM etudiants WHERE id = ?", (etudiant_id,))
    conn.commit()
    conn.close()

    messages.error(request, "🗑️ Étudiant supprimé avec succès !")
    return redirect("liste_etudiants")
