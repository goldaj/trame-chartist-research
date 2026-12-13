# D1 — Retirer l’heure décisive ne donne pas de gain directionnel

Sur 1 826 jours 2017–21, la direction du jour précédent résiste à **toute suppression d'une heure** dans 1 105 cas (60,51 %), à la seule suppression de l'heure médiane de même sens dans 1 653 (90,53 %). La première règle repère une différence objective de concentration, sans anticiper le prochain jour.

| Bras | Précision équilibrée | Brier | Corrections / dégradations vs TWIN |
|---|---:|---:|---:|
| TWIN | **54,521 %** | 0,247736 | — |
| Marges continues | 54,317 % | 0,247740 | 11 / 15 |
| Certificat médian | 54,504 % | **0,247592** | 48 / 47 |
| Certificat pire heure | 53,656 % | 0,247639 | 59 / 75 |

Le certificat « toute heure » perd 0,661 point sur les marges, IC mensuel apparié [−1,778 ; +0,482], et 0,848 point sur le témoin médian [−2,215 ; +0,448]. Il provoque des dégradations nettes dans les deux classes. Pas de preuve qu’un signe robuste à la suppression d’une heure donne une meilleure direction le lendemain. Les marges contiennent déjà l'information nécessaire pour reconstruire le certificat ; l’essai teste la mise en forme, pas une source nouvelle. Ne pas retoucher les rangs après ce résultat.

[Protocole](PROTOCOL.md) · garde UTC, suppression exhaustive et mutation future contrôlées ; deux réexécutions exactes, TWIN bit à bit. Rejouer depuis la racine des données après le garde UTC : `PYTHONPATH=$PWD OPENBLAS_NUM_THREADS=1 python run.py`. Aucune réserve ni sortie individuelle.