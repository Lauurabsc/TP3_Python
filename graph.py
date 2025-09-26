def ajouter_noeud (d, noeud):
    if noeud not in d:
        d[noeud] = []


def ajouter_arete (d, noeud1, noeud2):
    # Vérifier que les deux noeuds existent
    if noeud1 not in d or noeud2 not in d:
        raise ValueError(f"Un des noeuds ({noeud1}, {noeud2}) n'existe pas dans le graphe.")

    # Ajouter l'arête seulement si elle n'existe pas déjà
    if noeud2 not in d[noeud1]:
        d[noeud1].append(noeud2)

#Update !