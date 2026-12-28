# Régimes cachés et émissions — J+1
Protocole ad0709d707877469b6dc9bd2159c060eb880972f. 544 comparaisons forward exhaustives, normalisation et mutations futures vérifiées ; 42 ajustements six fenêtres. Deux états cachés, 30 étapes Baum–Welch sur TRAIN, aucune sélection parmi les initialisations. Paramètres gelés en DEV. Le filtre reçoit chaque vraie émission après sa prédiction, jamais avant ; les paramètres ne sont pas réestimés en DEV. La médiane d'amplitude est apprise uniquement dans TRAIN.
 
| DEV | LAST | IID | OBS-JOINT | HMM-SIGN-A | HMM-SIGN-B | HMM-JOINT-A | HMM-JOINT-B |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 50.000 % | 46.547 % | 47.978 % | 44.059 % | 44.971 % | 45.154 % |
| 2016 | 53.068 % | 50.000 % | 45.632 % | 53.086 % | 46.932 % | 49.762 % | 50.714 % |
| 2017 | 46.597 % | 50.000 % | 48.547 % | 56.799 % | 53.403 % | 54.057 % | 54.518 % |
| 2018 | 55.632 % | 50.000 % | 54.309 % | 46.056 % | 44.368 % | 48.033 % | 48.581 % |
| 2019 | 51.005 % | 50.000 % | 51.250 % | 52.284 % | 48.995 % | 49.923 % | 49.641 % |
| 2020 | 57.362 % | 50.000 % | 53.961 % | 47.216 % | 42.638 % | 50.906 % | 50.480 % |

**Conclusion.** HMM-SIGN-A 56,799 % en 2017 vs LAST46,597 %, +55 prévisions nettes, borne+3,796 pp, mais 47,216 % en 2020/21 vs LAST57,362 %, −71 nettes et borne−15,649 pp. SIGN-B inverse exactement toutes les décisions de LAST en 2016, 2017, 2018, 2019 et 2020/21 ; en 2015 il les reproduit. Cette fragilité d'orientation existe malgré une vraisemblance TRAIN correcte et une procédure causale. En 2020/21 JOINT-A/B51/50 % environ (50,906/50,480), et NLL0,693084/0,693088, moins bons que LAST0,690980. Le modèle observé signe×amplitude fait 53,961 %. Les vraisemblances d'émission des deux alphabets n'ont pas la même unité d'information (2 vs 4 symboles), ne pas les comparer comme preuve de direction. Les HMM testés sont deux initialisations de deux états, pas une réfutation des modèles cachés en général. Pas de transfert, pas de 60 % confirmé, aucun retuning.
 
Agrégats par classe, loss TRAIN d'émission agrégée, NLL directionnelle dans metrics.json. Aucun état individuel, poids ou seuil numérique de marché publié. Reproduire `node run.js <préfixe CSV lignes 1–3654>` ; SHA source et FNV épinglés. Recherche historique personnelle non commerciale, aucune donnée brute, décision individuelle, ni poids publiés. TWIN gelé non apparié, réserve fermée.
