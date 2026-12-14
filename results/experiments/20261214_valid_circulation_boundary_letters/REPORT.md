# VALID · Le premier tour tient dans deux lettres et une frontière

Sur **65 610 mots** (longueurs 8 et 10), les deux parseurs s’accordent sur la frontière et le sens ; **29 724** mots ferment, avec circulation toujours **+3 ou −3**, et le signe est exactement celui de la dernière transition orientée. Entre deux visites à la lettre de départ, il n'y a que ses deux voisines : les mouvements qui alternent entre elles se compensent par paires. C'est uniquement si la sortie et le retour utilisent des voisines différentes qu’il subsiste un tour. Au premier retour non neutre, le reste de l’historique n’ajoute donc pas de signe indépendant une fois la frontière fixée.

Renverser cette seule excursion inverse le signe sans changer les histogrammes ni les arêtes non dirigées ni la date. Pour un test à marché, comparer au même masque avec le signe du **pas de retour**, égal par construction, et à un autre choix d'instant d'activation. Ne jamais joindre le signe avant la fermeture. Aucun fit.

`python run.py` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).
