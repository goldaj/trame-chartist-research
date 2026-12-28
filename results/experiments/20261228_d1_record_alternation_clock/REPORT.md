# Horloge de records alternés de trajectoire J+1

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/06d192deb485a9217005bccc7cd0e694a0ef3958/results/experiments/20261228_d1_record_alternation_clock/PROTOCOL.md). 60 évaluations sur six fenêtres historiques, 32 805 fixtures de modes, 262 440 contrôles préfixe/réflexion, 485 correspondances délai/longueur exactes globales. Données Bitstamp D1 strictement 2012–21, centimes exacts et empreinte vérifiée, toutes les origines conservées. Aucune nouvelle source ou réserve ouverte.

| Fenêtre | LAST | TWO-SWITCH | ONE-SWITCH | UNIT-CLOCK | FIX4 | CLOCK-LAG |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 52.137 % | 52.614 % | 49.406 % | 48.858 % | 51.052 % |
| 2016 | 53.068 % | 54.606 % | 51.960 % | 49.615 % | 50.943 % | 48.379 % |
| 2017 | 46.597 % | 50.626 % | 49.625 % | 48.769 % | 48.826 % | 52.362 % |
| 2018 | 44.368 % | 53.691 % | 49.919 % | 53.269 % | 50.129 % | 54.704 % |
| 2019 | 51.005 % | 49.047 % | 56.904 % | 49.098 % | 53.349 % | 52.920 % |
| 2020–21 | 57.362 % | 52.167 % | 51.261 % | 54.940 % | 50.657 % | 55.094 % |

Sur 731 cibles 2020/21, la double alternance ferme 101 mots, dont 23 déclenchements de règle (y compris éventuelle coïncidence au plafond), contre 134/86 pour le changement unique, 91/2 pour horloge unitaire, 182 pour FIX4, 101 pour décalage d'une unité. Tokens distincts du changement unique sur 512 origines, de l'unitaire sur 294 et du décalage exact sur 211 ; CLOCK-LAG et TOKEN-LAG distincts sur 169. Malgré l'information de magnitude conservée jusqu'au découpage, TWO-SWITCH 52,167 % contre LAST 57,362 %, 142 réparations/165 dommages (−23 correctes), borne −8,732 points. CLOCK-LAG 55,094 % est supérieur au point brut de TWO-SWITCH. Le changement unique 56,904 % en 2019 contre LAST 51,005 % (borne locale +0,597 point) chute à 51,261 % en 2020/21. Les références locales 2015–18 sont fragiles (voir marge de suppression de l'orientation). Le test n'établit ni avantage de l'horloge ni transfert et ne reproduit pas l'ensemble de RECORDRELAY ; les dates et cibles restent appariées. [Agrégats](metrics.json), aucune promotion.
