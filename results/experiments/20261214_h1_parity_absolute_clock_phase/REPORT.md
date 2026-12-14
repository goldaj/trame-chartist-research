# H+1 · Aucun repère d’horloge ne fixe une parité prédictive

Sur 8 759 heures 2021, CUT **53,813 %**, histogramme **53,730 %**, parité de fenêtre **53,681 %**, UTC **53,751 %**, croisement UTC **53,633 %**, New York **53,610 %**, phase pseudo-aléatoire **53,775 %**. Le croisement ne change pas les données ni le coefficient appris. UTC et New York changent le repère sur 3 048 heures (décalage de fuseau selon saison). Décaler UTC de 24 h donne exactement les mêmes phases.

La variante UTC ne dépasse pas le témoin aléatoire et reste sous CUT (76 réparations, 81 nuisances, borne −0,446 point). New York a le meilleur Brier des bras, mais ne prévoit pas mieux le sens. Pas de modèle promu. Il ne faut pas transposer les résultats simulés d’une phase latente visible à une heure de marché qui n’en serait pas un bon repère. `python run.py CUT_NPZ DOSSIER_BITSTAMP`, TRAIN 2020, réserve fermée.
