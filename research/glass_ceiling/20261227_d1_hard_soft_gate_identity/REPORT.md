# Seuil directionnel d'un mélange de dialectes

[Protocole](PROTOCOL.md) gelé au commit 7b5a5204a59f90d4257fa45311632b552638c806. 891 fixtures rationnelles PASS, 80 divergences HARD/SOFT et43 égalités exactes au seuil. 12/12 BA reproduites, 16 SHA, diagnostic uniquement.

**Identité.** Pour p=(1−w)a+wb, p>.5 équivaut exactement à w(b−a)>.5−a. Si a et b ont même décision stricte à .5, la convexité garantit la même décision pour tout w. Sinon le seuil est (0,5−a)/(b−a), avec sens de comparaison dépendant du signe de b−a. La sélection HARD à w>.5 n'est pas ce seuil sauf cas particulier de marges symétriques (ou coïncidence pour w donné).

| Fenêtre | N | Experts divergent | NEW majoritaire | Bascule de majorité | HARD diff OLD | SOFT diff OLD | HARD/SOFT diff |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2020–2021 | 731 | 345 | 208 | 60 | 92 | 17 | 75 |
| 2020–2020 | 366 | 178 | 85 | 23 | 40 | 9 | 31 |
| 2021–2021 | 365 | 167 | 123 | 37 | 52 | 8 | 44 |

Sur 731 jours, 208 poids majoritaires NEW, 60 bascules, mais seulement 17 décisions SOFT différentes de OLD, contre 92 HARD. Les 75 désaccords HARD/SOFT donnent 44 réparations et31 dégradations de SOFT vs HARD ; cela n'établit pas gain vs OLD (borne précédente négative), et l'écart de SOFT vs HARD change de signe entre années. **Compter séparément changement de poids, changement d'expert et changement de direction.** Pas de poids ou seuils ajustés publiés, [agrégats](metrics.json), [code](run.py), aucune réserve ni promotion.
