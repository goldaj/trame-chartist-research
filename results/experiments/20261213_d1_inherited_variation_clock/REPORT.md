# J+1 · Déplacer la coupe selon la variation ne suffit pas

[Protocole](PROTOCOL.md) gelé avant exécution. Le test de clôture UTC préalable et deux contrôles synthétiques passent ; exécution et rejeu concordent. 652 TRAIN, 1 096 journées exploratoires 2019–2021, 991 (90,4 %) à support commun. L'empreinte du seul préfixe de données effectivement utilisé est épinglée dans le code. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 timeout 60 python /chemin/vers/run.py`.

| Bras | BA, 1 096 jours | BA, 991 mêmes jours | Corrections / nouvelles erreurs vs TWIN |
|---|---:|---:|---:|
| TWIN | 55,103 % | 55,191 % | — |
| Coupe fixe | 54,114 % | 54,097 % | 6 / 17 |
| Position de la veille | 54,591 % | 54,626 % | 9 / 15 |
| Budget de variation hérité | 53,794 % | 53,742 % | 17 / 31 |

La frontière adaptative diffère de 12 h sur 909 des 991 fenêtres admissibles, mais fait moins bien que les deux témoins. Delta à TWIN −1,309 point, IC 95 % apparié mensuel [−2,719 ; +0,138] ; face à la coupe fixe 33 corrections et 36 nouvelles erreurs. La mobilité du découpage ne constitue pas un signal. Les deux variables utilisent uniquement les prix horaires précédents ; aucun ajustement sur la réserve et aucun score confirmatoire. Ne pas retoucher le budget sur les mêmes journées.
