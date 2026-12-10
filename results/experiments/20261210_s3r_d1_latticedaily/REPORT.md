# J+1 · LATTICEGATE : résultat prometteur, gain non établi
Le premier préfixe dont les aires n'ont plus de diviseur commun ferme sur **1 448 des 1 826 dates** ; sur 496 d'entre elles il précède une aire unitaire ou ferme sans elle. Le score primaire est **55,657 %** contre **54,521 % TWIN**, soit +1,136 point, avec un IC apparié [−0,248 ; +2,392] points et 142 décisions modifiées. Brier 0,247358 contre 0,247736 (plus bas = meilleur).

| Tête ou frontière | Précision équilibrée |
|---|---:|
| LATTICEGATE Ridge, entraînement long | 55,657 % |
| LATTICEGATE Ridge, entraînement court | 55,479 % |
| LATTICEGATE, deux prototypes de classe | 54,911 % |
| Aire unitaire, Ridge long | 55,377 % |
| LATTICEGATE sur les 1 162 fermetures communes, Ridge long | 55,191 % |
| Grille fixe, Ridge long | 54,004 % |

L'écart ne vient pas d'une amélioration visible contre l'aire unitaire quand on force le même support ; le changement d'origines corrigées mérite un audit séparé. La tête par prototypes donne un Brier plus bas (0,247274) mais moins de décisions correctes au seuil. Exploratoire uniquement, pas de confirmation indépendante ni objectif atteint.

Protocole préenregistré avant fit, source Bitstamp épinglée, deux rejouages identiques, réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/latticedaily_d1_869.py /tmp/latticedaily869`.

**Erratum ultérieur :** [l’audit D1-870 a identifié une convention d’horloge différente de celle annoncée](../20261210_s3r_d1_latticexv/REPORT.md#erratum-dhorloge). Le score est conservé pour le découpage réellement utilisé ; il ne valide pas l’horloge annoncée.

**Rejeu à l’heure UTC correcte :** [D1-871](../20261210_s3r_d1_latticeutc/REPORT.md), 53,208 % avec paramètres inchangés.
