# H+1 · Les croisements canoniques ne battent pas leurs témoins

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json)

| TRAIN | Test | CUT | Matrice | Inventaire trié | Signe précédent | Borne basse matrice − CUT |
|---|---:|---:|---:|---:|---:|---:|
| long (16718 émissions) | 2020 | 56.819 % | 56.831 % | 56.793 % | 56.891 % | -0.033 pt |
| long (16718 émissions) | 2021 | 53.813 % | 53.801 % | 53.766 % | 53.757 % | -0.081 pt |
| near (5797 émissions) | 2021 | 53.813 % | 53.755 % | 53.790 % | 53.802 % | -0.132 pt |

Le contrôle d’origine et la vérification des deux BA de CUT passent. La matrice émet sur 5 798 puis 5 611 heures, mais n’a que 989 puis 1 007 polarités non nulles. En TRAIN long elle modifie effectivement 15 décisions en 2020 (8 corrections et 7 nouvelles erreurs) puis 23 en 2021 (11 corrections et 12 nouvelles erreurs). Aucune borne positive, et le témoin plus simple du dernier signe obtient un meilleur score ponctuel en 2020.

Ce résultat compare des décisions à fronts identiques : une distinction de représentation ne constitue pas un signal directionnel. Ne pas promouvoir. Rejeu : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python check.py DOSSIER_MINUTES CUT54.npz`. Aucun ordre, prix ou cas unitaire, réserve intacte.
