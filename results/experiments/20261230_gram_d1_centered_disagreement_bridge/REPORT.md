# Pont centré des désaccords prix/volume — grammaire J+1

**Résultat exploratoire, non promu.** [Préenregistrement](https://github.com/goldaj/trame-chartist-research/commit/50bab27d503ca78e22e4207e52e03bd2d42b4d0f) · [Code](run.js) · [Agrégats](results.json). 216/216 BA parent exactement reproduites, 36 nouveaux scores, 252 scores/rejeux ; deux exécutions identiques 26.818 s / 26.667 s, FNV64 du JSON `48adfcdedc2acc07`. 6 561 nouvelles fixtures, 4 750 / 4 502 / 4 366 distinctions des codes HEIGHT/AREA/DWELL face à la rotation conjointe, 116 préfixes causaux.

| Bras | 2015 | 2016 | 2017 | 2018 | 2019 | 2020–21 | Borne Δ LAST récente pp | Borne Δ COUNT8 récente pp | Borne Δ rotation récente pp | Plafond soutenu récent % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LAST | 44,059 | 46,932 | 53,403 | 55,632 | 48,995 | 57,362 | — | — | — | — |
| COUNT8 | 55,274 | 54,954 | 49,180 | 51,347 | 50,239 | 52,992 | — | — | — | — |
| BRIDGE-HEIGHT | 49,524 | 54,286 | 49,240 | 51,784 | 52,449 | 54,940 | -6,278 | -1,266 | 4,870 | 59,712 |
| BRIDGE-HEIGHT-ROT | 50,389 | 52,015 | 48,977 | 47,199 | 53,065 | 47,014 | -15,245 | -10,034 | -10,948 | 57,362 |
| BRIDGE-AREA | 48,742 | 55,357 | 47,750 | 51,373 | 46,966 | 54,634 | -6,677 | -1,439 | 3,395 | 59,032 |
| BRIDGE-AREA-ROT | 45,141 | 52,903 | 53,894 | 51,152 | 51,902 | 47,630 | -14,350 | -9,354 | -10,494 | 57,362 |
| BRIDGE-DWELL | 44,341 | 55,540 | 50,654 | 50,919 | 47,265 | 56,804 | -4,248 | 0,639 | 5,301 | 60,965 |
| BRIDGE-DWELL-ROT | 43,677 | 52,546 | 53,111 | 53,760 | 53,466 | 47,817 | -13,739 | -8,923 | -12,440 | 58,854 |

**Un indice d'ordre, pas un prédicteur validé.** Les trois bras réels 2020–21 dépassent nettement leur rotation conjointe conservant les couples, bornes +4,870/+3,395/+5,301 pp. La rotation dégrade cependant le score : les bras réels restent tous sous LAST (57,362 %). DWELL 56,804 % contre COUNT8 52,992 % (+3,811 pp, borne +0,639) et contre rotation 47,817 % (+8,987 pp, borne +5,301). Face à LAST, −0,558 pp, borne −4,248, malgré 159 réparations et 149 dégradations ; classe 0 42R/116D, classe 1 117R/33D. 666/731 dates sur soutien TRAIN et CAL, plafond rétrospectif 60,965 % (libre 61,122 %), borne absolue réelle 54,283 %. Ce plafond indique une capacité de la représentation, pas la connaissance causale du sens de la future correction. DWELL en 2019 47,265 % sous rotation 53,466 %, alors qu'en 2016 55,540 % ne dépasse pas COUNT8 à borne positive. Le seul gain vs COUNT8 sur l'ensemble est récent ; 10/36 bornes positives LAST, aucune simultanément vs COUNT8 ; 0 BA≥60 %, 2 plafonds soutenus ≥60 % (HEIGHT2016 60,760 et DWELL récent 60,965), zéro alias de décisions LAST. Pas de retune après observation.

Le témoin est une rotation du mot apparié, préservant ses effectifs et sa somme finale ; ce n'est pas une permutation exhaustive. Aucun accès à la réserve 2022–26, aucune donnée individuelle ou recommandation financière. Reproduire `node run.js <CSV borné 2012–21>` ; le script contrôle FNV et calendrier, aucun prix recopié.
