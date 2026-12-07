# TRAME · L’emplacement des frontières change-t-il la prévision du Bitcoin ?

**À H+1, les couloirs géométriques gagnent 0,83 point de précision équilibrée par rapport au témoin qui applique la même séquence de cassures avec 31 heures de retard.** Cela représente 361 directions correctement prévues de plus sur 43 800 heures. Les couloirs atteignent 54,70 %, derrière les 55,71 % de la référence CUT. À J+1, la référence quotidienne reste également en tête, à 54,52 %. Les objectifs de 60 % à H+1 et de 70 % à J+1 restent ouverts.

## Cinq façons de lire les mêmes bougies

- **Couloirs géométriques.** Tant qu’au moins une droite partant de la clôture d’ancrage peut passer près de toutes les clôtures successives, le motif continue. Une clôture incompatible révèle la cassure. Deux tolérances suivent simultanément les petits et les grands mouvements. Un ensemble de 48 arbres symétriques utilise notamment la pente, la durée et le côté de la cassure.
- **Phrases de surprise.** Chaque mouvement devient « baisse », « calme » ou « hausse ». Un codeur estime la probabilité de la lettre suivante à partir des lettres passées. Une suite inattendue remplit vite le budget de 8,5 bits et termine la phrase. Une suite prévisible peut durer jusqu’à 32 bougies. Le décodeur compte les hausses observées après des contextes comparables.
- **Trois horloges.** Le temps écoulé, le volume relatif et l’amplitude relative avancent chacun à leur rythme. L’épisode se ferme lorsque deux des trois compteurs atteignent leur seuil. Une régression à noyau gaussien approximé relie le déroulement des épisodes à la direction suivante.
- **Fils de prix.** Chaque bande de prix de 0,8 % possède une mémoire. Si le cours quitte A vers le haut, traverse B et revient dans A, il reprend le fil A. Il peut alors baisser depuis B tout en revenant plus haut que lors de sa dernière visite en A. Un graphe de 405 états partage l’information entre situations voisines.
- **Régimes appris.** Un modèle de Markov caché apprend trois régimes sur six symboles de prix. En prévision, il évalue le régime avec les seules observations déjà arrivées. Un changement du régime le plus probable ouvre un épisode. Une régression logistique exploite les régimes et leurs épisodes.

## Ce qui change quand on déplace les coupures

Les tableaux donnent la **précision équilibrée (BA)**, moyenne du taux de détection des hausses et de celui des non-hausses. La dernière colonne donne la proportion brute de directions correctes. Chaque ligne garde son décodeur. Le témoin fixe découpe toutes les six bougies, avec une seconde échelle de 18 pour les couloirs. Pour les fils, il parcourt quatre mémoires à tour de rôle, six bougies par passage. Le témoin retardé reprend la séquence réelle des coupures ou des affectations observées 31 bougies plus tôt, avec les informations de la bougie actuelle.

### H+1 · 43 800 heures

| Grammaire ou modèle | BA adaptative | BA fixe | BA retardée | Directions correctes, modèle principal |
|---|---:|---:|---:|---:|
| Couloirs | 54,70 % | 54,24 % | 53,87 % | 54,66 % |
| Phrases de surprise | 54,42 % | 54,52 % | 54,37 % | 54,29 % |
| Trois horloges | 54,33 % | 54,24 % | 54,08 % | 54,38 % |
| Fils de prix | 54,42 % | 54,17 % | 54,21 % | 54,35 % |
| Régimes appris | 53,80 % | 53,64 % | 53,55 % | 53,72 % |
| Moyenne des cinq | 54,94 % | — | — | 54,86 % |
| Moitié moyenne, moitié CUT | 55,35 % | — | — | 55,33 % |
| Référence CUT | **55,71 %** | — | — | **55,72 %** |

Les couloirs corrigent 5 244 erreurs du témoin retardé et introduisent 4 883 erreurs. L’intervalle apparié à 95 % du gain de BA va de **+0,36 à +1,29 point**. La borne unilatérale après correction des dix comparaisons de retard reste à **+0,22 point**. L’avantage apparaît en 2017, 2018, 2019 et 2021. Face à la cadence fixe, le gain des couloirs atteint +0,46 point et s’observe les cinq années, mais la borne corrigée descend à −0,12 point. Face à CUT, les couloirs perdent 1,01 point sur la période et devancent CUT uniquement en 2017.

### J+1 · 1 826 jours

| Grammaire ou modèle | BA adaptative | BA fixe | BA retardée | Directions correctes, modèle principal |
|---|---:|---:|---:|---:|
| Couloirs | 50,00 % | 53,37 % | 52,98 % | 49,84 % |
| Phrases de surprise | 51,95 % | 50,73 % | 51,85 % | 51,70 % |
| Trois horloges | 52,39 % | 50,12 % | 53,79 % | 52,14 % |
| Fils de prix | 50,84 % | 49,56 % | 51,46 % | 51,04 % |
| Régimes appris | 51,18 % | 51,23 % | 51,24 % | 51,42 % |
| Moyenne des cinq | 53,24 % | — | — | 53,07 % |
| Moitié moyenne, moitié référence | 52,66 % | — | — | 52,46 % |
| Référence additive de FIRSTPASS/TWIN | **54,52 %** | — | — | **54,22 %** |

À J+1, les trois horloges arrivent en tête des cinq grammaires adaptatives. Elles gagnent 2,27 points face à la cadence fixe et perdent 1,40 point face au calendrier retardé. Aucune famille quotidienne ne présente de gain positif après correction face à son témoin fixe ou retardé. La moyenne des cinq atteint 53,24 %, en retrait de 1,28 point sur la référence.

## Portée du résultat

Les bougies proviennent de Bitstamp BTC/USD. La cible vaut 1 si la clôture suivante dépasse strictement la clôture disponible au moment de la prévision. Une égalité compte comme non-hausse. Une prévision annonce une hausse lorsque sa probabilité dépasse la fréquence de hausse de son échantillon d’entraînement. Les nouvelles grammaires lisent les bougies à l’heure ou à la journée selon la cible. Les références historiques peuvent exploiter le trajet à l’intérieur de la bougie. Tous les modèles répondent sur les mêmes dates. Les métriques détaillées incluent le score de Brier, les deux rappels, les scores annuels et les essais à décodeur commun. [Métriques H+1](metrics_h1.json) · [Métriques J+1](metrics_d1.json)

La validation couvre cinq années successives de 2017 à 2021. Chaque apprentissage utilise l’historique antérieur, avec un embargo de 20 heures ou de 20 jours. Les intervalles proviennent de 20 000 tirages appariés par mois civil. Le protocole compte 24 comparaisons principales et une famille distincte de dix comparaisons avec retard. La dépendance entre mois et la réutilisation de 2017–2021 dans les campagnes TRAME limitent la généralisation. Le décalage conserve les intervalles intérieurs mais change les bords de l’échantillon. Les anciennes coupures peuvent elles-mêmes contenir de l’information. [Protocole](../../../research/boundary_grammars/PROTOCOL.md)

L’apprentissage et les scores de cette campagne s’arrêtent en 2021. Un contrôle d’intégrité distinct a lu le fichier horaire complet pour dénombrer, année par année, les clôtures inchangées et les volumes nuls. Les observations de 2022–2026 ont été exclues de tout ajustement ou calcul de performance.

## Reproduction

> Le protocole a été enregistré au commit `90adb7c6`. Les deux exécutions sur la source `f99e274d76ffc36e867448bafcf2ebfab8d21e4a` ont donné des sorties identiques octet pour octet. La suite exécutée pour cette campagne comprend 21 tests hors ligne. Un recalcul indépendant des scores globaux et annuels à partir des 28 séries de prévisions par horizon reproduit la BA et la justesse brute. Les archives NPZ de prévisions individuelles sont conservées localement.

Depuis un checkout propre de la source indiquée, placer dans `BTC_DATA` les fichiers Bitstamp du manifeste, dont les minutes nécessaires à CUT et la série horaire. Les archives de référence et les résultats de reproduction sont écrits hors du dépôt. [Manifeste Bitstamp](../../../research/data/reference/bitstamp_source_manifest.json) · [Programme de l’expérience](../../../research/boundary_grammars/run.py)

```bash
export BTC_DATA=/chemin/vers/archives-bitstamp
export BTC_WORK="$(mktemp -d)"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m research.s3r_exotic.cut --data "$BTC_DATA" --out "$BTC_WORK/exotic54"
python -m research.s3r_d1.firstpass --data "$BTC_DATA" --out "$BTC_WORK/daily38"
python -m research.boundary_grammars.run --data "$BTC_DATA" --archives "$BTC_WORK" --out "$BTC_WORK/run_a"
python -m research.boundary_grammars.run --data "$BTC_DATA" --archives "$BTC_WORK" --out "$BTC_WORK/run_b"
diff -qr "$BTC_WORK/run_a" "$BTC_WORK/run_b"
```
