# H+1 : doubler l’entraînement améliore le point, pas la certitude
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes](aggregate.json). Sur **2 194 heures communes du T3 2018** (1 124 hausses), labels natifs vérifiés individuellement contre la banque gelée, sans prévoir avec des bougies ouvertes.

| Entraînement du même témoin par quantiles | Effectif | BA |
|---|---:|---:|
| Fin T1 2018 | 2 100 | 53,299 % |
| Fin T2 2018 | 2 100 | 53,038 % |
| T1 et T2 combinés | 4 200 | 54,097 % |

Le combiné corrige 83 décisions et en dégrade 68 par rapport à T1 (point +0,80 ; borne inférieure 95 % −0,29 point) et corrige 214 décisions pour 191 dégradations contre T2 (point +1,06 ; borne −0,32 point). Les deux différences sont non confirmées. La taille et la composition des périodes restent confondues ; aucun score CUT revendiqué pour ce lot de 2018. La référence 2020/21 n'est pas remplacée et la réserve reste fermée.

Rejouer avec `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py DOSSIER_S1 DOSSIER_T3 BANQUE_H1_GELÉE.npz` : deux sorties identiques. Les premiers labels du trimestre nécessitant un passé hors période et les clôtures exactement à la frontière suivante ne sont pas analysés.
