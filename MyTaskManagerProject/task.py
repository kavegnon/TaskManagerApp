###premier fichier: task.py - fonctions liées aux tâches
def creer_tache(titre):
    return {"titre": titre, "faite": False}

def marquer_faite(tache):
    tache["faite"] = True

def afficher_taches(taches):
    for i, t in enumerate(taches):
        statut = "✔️" if t["faite"] else "❌"
        print(f"{i+1}. {t['titre']} [{statut}]")
