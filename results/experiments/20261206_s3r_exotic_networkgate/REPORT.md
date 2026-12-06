# H1-152 · NETWORKGATE

**Le contexte du réseau Bitcoin ne justifie pas de relâcher la prévision H1 dans ce test.** Mélanger CUT avec son équivalent censuré de cinq minutes les jours à frais élevés et à nombre de blocs faible donne **55,51 % contre 55,71 %** pour CUT (−0,203 point, IC mensuel apparié 95 % [−0,358 ; −0,047]). Aucun des cinq plis annuels ne gagne face à CUT ; le Brier brut est également moins bon.

| Variante | Sur 43 800 origines | Heures actives | Décisions modifiées |
|---|---:|---:|---:|
| CUT seul | 55,714 % | 0 | 0 |
| Condition réseau | 55,512 % | 12 026 | 982 |
| Même condition réseau retardée de 7 jours | 55,544 % | 12 048 | 979 |
| Condition volume/variations de marché | 55,637 % | 4 272 | 333 |
| Mélange systématique | 55,273 % | 43 800 | 3 631 |

La condition réseau s'active sur 502 dates UTC. Le témoin décalé est presque aussi souvent actif ; le témoin marché est beaucoup moins fréquent. Battre le mélange systématique en score brut n'établit pas l'utilité du réseau pour sélectionner les cas. Aucun nouveau téléchargement : [capture Coin Metrics D1-76](../20261206_s3r_d1_blockclock/REPORT.md), avec 72 h de retard minimum sur les agrégats. Les dates appariées, même nombreuses en H1, ne sont pas des observations réseau indépendantes ; rééchantillonnage par mois. La capture actuelle ne garantit pas la disponibilité historique point-en-temps.

[Protocole avant analyse](../../../research/s3r_exotic/PROTOCOL_152_NETWORKGATE.md) · [Code](../../../research/s3r_exotic/networkgate.py) · [Agrégats](metrics.json). Fixtures causalité, égalité neutre et trous passées, vérification des deux prévisions d'origine et replay exact. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.networkgate --out exotic152`. Réserves intactes et pas de résultat individuel publié.
