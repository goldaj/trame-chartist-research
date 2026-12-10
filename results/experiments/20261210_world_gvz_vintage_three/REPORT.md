# WORLD · Échantillon de millésimes GVZ/VIX non obtenu
Le [portail ALFRED](https://alfred.stlouisfed.org/series/downloaddata?seid=GVZCLS) décrit la récupération par millésime ; son [aide](https://alfred.stlouisfed.org/help) précise que la date peut provenir de la source, du fournisseur ou, à défaut, de la première présence dans FRED. Aucun de ces cas ne donne une heure automatiquement.

Le pilote préenregistré s’est arrêté **avant le premier export valide** : le point d’accès CSV renvoie une erreur de connexion (`URLError`) sur le cloud. On ne peut conclure ni à la présence ni à l’absence d’une clôture à J0/J1/J2, ni avancer une latence. Aucune valeur ni fichier brut enregistré ou publié, aucun fit, réserve fermée. Ne pas répéter à l’identique ; garder le bloc GVZ non qualifié sur ces cohortes, ou reprendre avec un vrai export d’époque accessible. Pas d’action requise de Jason : les autres sources continuent.
 
`python research/trame_parallel/world_gvz_vintage_three.py`
