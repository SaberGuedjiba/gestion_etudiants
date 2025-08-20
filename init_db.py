import sqlite3

# Connexion à la base (db.sqlite3 sera créée automatiquement si elle n’existe pas)
conn = sqlite3.connect("db.sqlite3")
cursor = conn.cursor()

# Création de la table 'etudiants'
cursor.execute("""
CREATE TABLE IF NOT EXISTS etudiants (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nom TEXT NOT NULL,
    prenom TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    age INTEGER NOT NULL,
    inscrit BOOLEAN DEFAULT 1
)
""")

conn.commit()
conn.close()

print("✅ Table 'etudiants' créée avec succès !")
