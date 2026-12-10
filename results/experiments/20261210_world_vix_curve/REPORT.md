# WORLD · Le VIX seul ne remplace pas sa courbe à terme
Deux séries bornées et épinglées : [VIXCLS, 30 jours](https://fred.stlouisfed.org/series/VIXCLS) et [VXVCLS, trois mois](https://fred.stlouisfed.org/series/VXVCLS), Cboe via FRED, clôtures quotidiennes. 2 517 valeurs appariées, 1 257 dates d'apprentissage et 1 259 de test après amorçage. Sur le test 2017–21, 123 séances ont un VIX 30 jours supérieur au trois mois.

| Témoin pour reconnaître cette inversion | Précision équilibrée |
|---|---:|
| Fréquence TRAIN / trois plages du VIX seul | 50,00 % |
| Plage du VIX et signe de sa variation | 63,31 % |
| Seuil fixe VIX >24 | 75,37 % |
| Dernier état de courbe observé | 86,48 % |

Malgré sa persistance, la comparaison court/long ne se réduit pas aux catégories du VIX seul : le dernier état manque notamment 30 inversions. Ne pas traiter la courbe comme deux observations indépendantes ni extrapoler à la direction du BTC. Pour le prochain pilote, distinguer surtout changement de signe et état persistant, limiter l'âge admissible, et dériver des disponibilités conservatrices pour les deux séries (les CSV FRED ne donnent pas l'heure historique de chaque édition). [Méthode Cboe](https://cdn.cboe.com/resources/vix/VIX_Methodology.pdf). La comparaison actuelle porte sur des dates de clôture, pas sur une intégration prospective garantie.

Exports FRED bornés par `cosd=2012-01-01&coed=2021-12-31`, empreintes dans le JSON, cours non republiés. Rejouer : `python research/trame_parallel/world_vix_curve.py DOSSIER_DES_DEUX_CSV`. Deux répétitions identiques.
