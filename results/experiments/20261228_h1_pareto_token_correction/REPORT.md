# Correction Pareto H+1 : la règle reste sur LAST

[Protocole préalable](PROTOCOL.md), `5019eac71af4f8fc4e87d5581b245853b2a6bd01`. 4 335 TRAIN initial, 4 416 CAL, deux TEST de 1 455 heures, deux menus d'experts. Méthode pré-déclarée : par état symétrique de déséquilibre du mot, ne changer que lorsqu'un gain BA ou RAW ou Pareto est observé en CAL et qu'au moins douze désaccords existent. Pareto par classe : corrections nettes non négatives dans chacune, positives pour au moins une. 

**Aucune des cellules ne passe, même les deux critères plus permissifs.** WORD a 1 185 désaccords CAL et DIFFUSE 711, mais les masques BA/RAW/PARETO sont tous vides. Les six routeurs restent donc exactement LAST, 0 sélection et 0 changement dans les quatre combinaisons menu/fenêtre. Ce résultat porte sur les cinq états, les deux alternatives et le support déclarés, pas sur tout routeur possible.

| Menu / TEST | LAST BA | WORD BA | DIFFUSE BA | Route six bras | WORD delta accuracy | DIFFUSE delta accuracy |
|---|---:|---:|---:|---:|---:|---:|
| FIXED 2019AugSep | 54,903 % | 54,051 % | 54,761 % | 54,903 % | -0,962 pp | -0,137 pp |
| FIXED 2019NovDec | 57,119 % | 51,698 % | 54,276 % | 57,119 % | -5,430 pp | -2,818 pp |
| REFIT 2019AugSep | 54,903 % | 54,117 % | 54,876 % | 54,903 % | -0,893 pp | 0,000 pp |
| REFIT 2019NovDec | 57,119 % | 53,724 % | 54,571 % | 57,119 % | -3,436 pp | -2,543 pp |

REFIT DIFFUSE août/sept fait aussi exactement le même nombre de bonnes réponses que LAST, malgré 166 choix changés ; BA −0,027 point. Novembre/décembre, aucun candidat direct ne gagne sur LAST. Les règles plus prudentes empêchent une dégradation mais ne créent pas un signal. Ne pas annoncer une validation des deux classes à partir d'une règle qui ne s'active jamais. Il faut une observation qui améliore les corrections avant de chercher à rendre le routeur plus complexe.

[Code](run.py), [agrégats](metrics.json), deux sorties strictement identiques SHA-256 `071d61b5ecdd1eebcf32d29302d7794b43e80eb015fe5da50d6e31aee7ce2cf1`. 36 évaluations. Sources horaires natives 16 empreintes, CUT gelé non apparié, réserve fermée, aucun prix, poids, prévision individuelle ni ordre publié. Pas de promotion.
