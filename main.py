# Question 2 
import utils

d={
    'A': ['B'],
    'B': [],
    'C': ['B', 'A'],
    'D': ['C'],
    'E': ['D', 'C']
}

print(utils.display_graph_from_dict(d))

# Question 3 

from graph import ajouter_arete
from graph import ajouter_noeud
# Ajout de noeuds
ajouter_noeud(d, "A")
ajouter_noeud(d, "B")
ajouter_noeud(d, "C")

# Ajout d'arêtes
ajouter_arete(d, "A", "B")
ajouter_arete(d, "A", "C")
ajouter_arete(d, "B", "C")

print(utils.display_graph_from_dict(d))


