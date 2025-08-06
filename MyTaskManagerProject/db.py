###deuxieme fichier: db.py - simuler une base de données (liste en memoire)
taches = []

def ajouter_tache(tache):
    taches.append(tache)

def obtenir_toutes_les_taches():
    return taches
