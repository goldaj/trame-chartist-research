# VALID — premier plafond en reproduisant les seuils des algorithmes

Sur le **même sous-menu documenté** de sept bras H+1 et six J+1 (plus le repère), appliquer les seuils d'origine au lieu du seuil commun change **85 614** votes branche×heure en H+1 et **577** votes branche×jour en J+1. Ce ne sont pas des nombres de dates uniques. Aucun doublon exact ou complément à retirer dans ce sous-menu.

| Même menu et dénominateur | H+1, 43 800 origines | J+1, 1 826 origines |
|---|---:|---:|
| CUT / TWIN | 55,714 % | 54,521 % |
| Oracle par origine au seuil commun | 89,360 % | 87,414 % |
| **Oracle par origine aux seuils d'origine** | **87,914 %** | **86,575 %** |
| Vote de ces mêmes branches aux seuils d'origine | 55,657 % | 54,622 % |

Avec les seuils natifs, au moins une branche propose une correction sur **14 216 erreurs H+1** et **591 erreurs J+1**. Le reste est commun à toutes les branches du menu. Aucune prévision en dehors de ce menu n'est imputée. Ces résultats ne déclassent pas de 97,50 à 86,58 % « le même oracle » : **le grand menu initial comptait 241 branches J+1**, pas six. Les deux lignes oracle de ce tableau, en revanche, isolent l'effet des seuils sur un périmètre fixe.

Le choix peut changer à chaque origine ; aucune restriction mensuelle. L'oracle connaît encore la réponse. Le vote, qui ne la connaît pas au moment du choix, n'apporte pas de percée sur le corpus déjà exploré. Prochaine étape : élargir le registre **de conventions vérifiées**, puis évaluer un sélecteur causal libre sur la provenance et les retours déjà clos. Pas de nouveau fit, réserve, ni valeurs individuelles publiées.

Reproduction : `python valid_oracle_documented_native_pool.py ../20261214_valid_oracle_first_frozen_pool/registry.json ../20261214_valid_oracle_native_schema_inventory/verified_thresholds.json` depuis la racine des sorties gelées, avec le module `valid_oracle_manifest.py`.
