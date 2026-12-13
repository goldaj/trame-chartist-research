# VALID · Le contenu NFCI, pas le réajustement, cause la baisse de BA

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Mesures](metrics.json)

| Étape appariée | Δ BA H+1 (26 280 h) | Sens changés | Δ BA J+1 (1 096 j) | Sens changés |
|---|---:|---:|---:|---:|
| Âge → tête réajustée, contenu neutralisé | −0,011 pt | 7 | 0,000 pt | 0 |
| Contenu neutralisé → vrai contenu à tête fixe | **−0,670 pt** | 2 439 | **−0,763 pt** | 253 |
| Âge → tête complète | −0,682 pt | 2 436 | −0,763 pt | 253 |

Le contenu au moment de prévoir explique **98,3 % de la perte de BA H+1 et 100 % J+1**. Le biais n’a pas le même sens. H+1 : injecter les champs répare **1 085 baisses** mais abîme **1 317 hausses** ; J+1 : il répare **123 hausses** mais abîme **114 baisses** (et détériore plus de baisses qu’il n’en répare, d'où une BA en recul malgré 130 réparations/123 dommages au brut). Les autres cellules par classe figurent dans les agrégats. Cinq heures basculent deux fois, ce qui explique que les nombres de changements ne s’additionnent pas.

À J+1 **99,1 %** de la hausse de Brier causée par les champs se joue là où **le sens ne change pas** : la dégradation des probabilités ne se réduit pas aux erreurs de classement. H+1 : environ 47 % se joue à sens identique. Les deux horizons partagent les mêmes épisodes macro, et la neutralisation remplace les variables par leur moyenne TRAIN : le diagnostic ne mesure pas toutes les transformations possibles du NFCI ni un effet économique causal. Ne pas traiter l’inversion de biais comme une règle découverte ; arrêter cette formulation et examiner une nouvelle hypothèse sur un protocole séparé.

Rejeu : `OPENBLAS_NUM_THREADS=1 python run.py H1 ARCHIVE_CUT EXPORT_ALFRED` (ou `D1 ARCHIVE_TWIN`). Agrégats des pilotes reproduits à 1e-8 près, deux relectures concordantes, repli exact hors support, aucune réserve. Aucun prix, poids ou résultat par cas publié.
