# Transfert J+1 de l'horloge de dominance de rang

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/e4fd2c6e3f09949584b56b3ebe5fd49becf4370d/results/experiments/20261228_d1_rank_dominance_sequential_clock/PROTOCOL.md). 54 évaluations, 10 657 fixtures et 231 192 contrôles préfixes, exactement même budget synthétique que H+1. Paramètres et règles identiques (seuils 20/10 %, min4, cap8, ≥2 mouvements de chaque signe, zéros/égalités à 1e−12 sans p valide). Dernier mot fermé, fragment en cours, pas de réécriture.

| DEV | LAST | FIX8 | ROLL8 | AGE20 | AGE10 | DYN20 | DYN10 | JOINT20 | LAG20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 48,625 | 48,526 | 50,077 | 45,554 | 48,210 | 49,174 | 47,898 | 49,229 |
| 2016 | 53,068 | 50,321 | 47,372 | 51,951 | 48,168 | 47,427 | 48,416 | 53,196 | 47,427 |
| 2017 | 46,597 | 49,455 | 47,739 | 47,612 | 50,592 | 45,189 | 46,553 | 48,412 | 48,582 |
| 2018 | 44,368 | 57,018 | 50,215 | 51,557 | 53,565 | 50,984 | 48,623 | 51,083 | 49,661 |
| 2019 | 51,005 | 50,440 | 50,179 | 49,642 | 50,242 | 51,641 | 50,394 | 51,836 | 52,173 |
| 2020–21 | 57,362 | 50,841 | 53,065 | 48,812 | 49,101 | 50,727 | 54,110 | 49,962 | 52,210 |

BA en %. 2020/21 : 96/93/91 fermetures (DYN20/10/FIX8), 18/10 atteintes de seuil (incluant cap), 3/3/5 fermetures sans p valide. DYN20 diffère de FIX8 sur 280/731 tokens, ROLL8 265, LAG20 54. DYN10 54,110 contre FIX8 50,841, mais LAST 57,362, 102 réparations/107 dégradations (−5 nettes), borne -6,030 pp. DYN20 50,727 (−29 nettes contre LAST), JOINT20 49,962 (−55). Contrairement à H+1 les décisions changent, mais aucun gain robuste.

2018 : FIX8 57,018 % contre LAST 44,368 %, borne descriptive +7,973 pp. Or ce LAST est fragilisé par amorce t18 (à t10, LAST55,632 %). FIX8 ne transporte pas vers2020/21, la coupe dynamique ne dépasse pas le témoin fixe en2018. Ne pas sélectionner sur année isolée. Les bornes concernent des périodes exploratoires réutilisées.

Reproduction : `node run.js <CSV borné lignes 1–3654>` ; 9,8s V8 monothread. FNV1a64 8bc16902c74ab2e0, Git SHA a8f2da91cb00fce75117ba5bf000384f240abd56, source Bitstamp 2012–2021 seulement. TWIN gelé non apparié. Aucun seuil choisi selon résultats, pas de prix/poids par cas ni données nouvelles ; aucun accès réserve.
