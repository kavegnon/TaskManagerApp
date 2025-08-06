###troisième fichier: main.py - lancer l'application
from task import creer_tache, marquer_faite, afficher_taches
from db import ajouter_tache, obtenir_toutes_les_taches

# Ajouter des tâches
ajouter_tache(creer_tache("Apprendre Python"))
ajouter_tache(creer_tache("Créer une app de tâches"))

# Marquer la première comme faite
toutes_les_taches = obtenir_toutes_les_taches()
marquer_faite(toutes_les_taches[0])

# Afficher les tâches
afficher_taches(toutes_les_taches)
