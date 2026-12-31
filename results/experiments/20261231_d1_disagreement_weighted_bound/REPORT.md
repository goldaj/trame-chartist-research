# J+1 — La preuve conservatrice du désaccord ne déclenche pas la correction récente

[Protocole avant calcul](PROTOCOL.md), commit `c05b3f438482ff60cb002dc71116940a3890b068` · [Code](check.js) · [Agrégats](metrics.json).

48 évaluations (12/12 parités LAST/COUNT8, 36 nouveaux scores). 116 contrôles de préfixe, 48 troncatures et mutations de réponse courante, deux exécutions V8 identiques. Paramètres gelés. Pas d'accès à la réserve ni de modèle promu.

| Fenêtre | LAST | COUNT8 | CAL-PICK | SIDE32 | GLOBAL32 | SHRINK32 | BOUND32 | BOUND32-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 | 55,274 | 52,162 | 53,427 | 52,715 | 53,926 | 45,286 | 45,286 |
| 2016 | 46,932 | 54,954 | 54,954 | 51,438 | 51,108 | 51,502 | 46,676 | 47,234 |
| 2017 | 53,403 | 49,180 | 49,180 | 52,039 | 48,289 | 53,114 | 52,620 | 53,188 |
| 2018 | 55,632 | 51,347 | 51,347 | 54,510 | 53,645 | 53,208 | 55,632 | 55,632 |
| 2019 | 48,995 | 50,239 | 51,797 | 55,109 | 51,220 | 54,610 | 50,240 | 49,692 |
| 2020–21 | 57,362 | 52,992 | 55,685 | 55,364 | 56,712 | 55,465 | 57,362 | 57,362 |

**2/36** comparaisons ont une borne de gain positive face aux deux témoins (SIDE32 et SHRINK32, 2019 uniquement). SIDE32 55,109 % vs LAST 48,995 % et COUNT8 50,239 %, bornes +0,628 et +0,270 pp ; SHRINK32 54,610 %, bornes +0,292 et +0,294. Le meilleur score de toutes les lignes reste LAST récent 57,362 %, aucune atteinte de 60 %.

En 2020–21, GLOBAL32 56,712 %, 30 réparations /34 dommages, borne vs LAST −2,332 pp. SIDE32 55,364 %, SHRINK32 55,465 %. La borne conservatrice ne déclenche aucune bascule en 2018 ni en 2020–21 : elle reproduit LAST, comme le retard. L'absence de dégâts ne constitue pas un gain. En 2015 elle change 49 décisions, 26R/23D, gain non établi.

**Interprétation :** le rétrécissement au vote global ne résout pas la qualité de correction ; le filtre conservateur réduit trop la couverture, reproduisant souvent le repère. La marge de type Hoeffding est ici un filtre descriptif, non une certitude séquentielle. Les deux gains 2019 ne se transportent pas. Ne pas retoucher les seuils sur ce lot. Les références CUT/TWIN globales ne sont pas appariées.

Rejeu : `node check.js BTC_D1_PRE2022.csv`. Empreinte, fenêtres et limites dans le code ; résultats agrégés seuls.
