# H1-520 SWITCHBUDGET
Combien de bonnes bascules une sélection de grammaire pourrait-elle trouver, même avec la réponse ? [Protocole](PROTOCOL.md) gelé avant audit (`50a06d6`). Les 13 bras principaux consécutifs H1-507 à 519 ont les mêmes 43 800 origines, labels, seuil et référence CUT. Aucune suite binaire dupliquée. Pas d'entraînement et pas de sélection par score ; toutes les sources sont les prédictions historiques causales déjà archivées. Le veto ci-dessous voit la réponse : **ce n'est pas un prédicteur**.

| Au moins n avis contre CUT | Bascules possibles | Corrections en basculant toutes | Dégradations | Score si toutes | Plafond avec veto parfait |
|---|---:|---:|---:|---:|---:|
| 1 | 3 964 | 1 912 | 2 052 | 55,374 % | 60,070 % |
| 2 | 2 475 | 1 197 | 1 278 | 55,521 % | 58,445 % |
| 3 | 1 780 | 847 | 933 | 55,514 % | 57,648 % |
| 7 (majorité) | 447 | 214 | 233 | 55,671 % | 56,203 % |
| 13 (unanimité) | 2 | 2 | 0 | 55,719 % | 55,719 % |

CUT 55,714 %. La majorité fait −0,044 point (IC mensuel 95 % [−0,131 ; +0,045]). Sur les 3 964 heures de désaccord (9,05 % de la cohorte), il faudrait au moins **1 881** des 1 912 corrections possibles dans l'ordre de poids de classe le plus favorable (98,38 %), et aucune dégradation dans ce calcul, pour atteindre 60 %. Sans restriction aux désaccords, la borne inférieure théorique est 1 825. Demander l'accord d'une deuxième grammaire fait déjà descendre le plafond sous 60 %. Cette limite porte sur ce lot de treize bras, pas sur tout l'atlas ni sur un routeur futur. Le levier est d'élargir la variété des désaccords utiles, pas seulement de voter plus strict.

[Code](../../../research/token_grammar/switchbudget_h1.py), [métriques, classe et empreintes](metrics.json). Fixtures : déduplication et borne sous pondérations différentes. Deux exécutions CPU, agrégats identiques ; aucun label ni prévision par origine publié. Réserve fermée.
```bash
PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.switchbudget_h1 exotic520/a
```
