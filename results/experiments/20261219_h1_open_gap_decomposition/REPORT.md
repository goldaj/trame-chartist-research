# BTC à H+1 : le saut à l’ouverture ne bat pas son retard de 24 h
[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats et empreintes d'entrée](aggregate.json).

Régression logistique figée sur 2 131 cas de janvier à mars 2018 ; 2 183 heures de même cible en avril–juin 2018, dont 1 073 hausses. Les étiquettes Bitstamp interclôture correspondent à la banque gelée à toutes les dates retenues. Pas de score CUT sur ces dates : la banque sert à vérifier l'étiquette, sans prétendre qu'un CUT causal était disponible. Le témoin est réentraîné sur les données antérieures. Le premier point à cheval sur le 1er avril a été exclu.

| Données | Balanced accuracy |
|---|---:|
| Rendement total, étendue et volume | 52,892 % |
| + décomposition par le saut à l’ouverture | 53,125 % |
| + même saut, retard de 24 h | 53,124 % |

Le saut actuel corrige 19 décisions et en dégrade 14 (33 différences contre le témoin simple, borne inférieure du delta −0,224 point). Contre le retard : 79 corrections et 79 dégradations, borne −0,993 point. L'écart de +0,233 point sur le témoin simple ne distingue donc pas l'information à l'instant courant. **Pas de réplication ni de promotion selon le protocole.** Cohorte historique déjà explorée et heure de réception du fournisseur non observée ; réserve non ouverte.

Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py DOSSIER_DES_SIX_JSON BANQUE_H1_GELÉE.npz`. Deux sorties identiques. Empreintes de la copie locale :
```
Python 3.12.16
2.3.5 1.8.0
61f7c09b277a76f8254d792176245634a12b0b2915a93b502331d6f592bf42c7  run.py
4ffa8a93a931b528c1012ded4aac23a438ebc0dea813e0ee2cafce40ea29de3e  result.json
```
