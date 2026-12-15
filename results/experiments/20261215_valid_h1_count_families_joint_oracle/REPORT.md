# VALID H+1 — Taille d’exécution et rythme : le plafond monte, pas les preuves de signal

| Oracle qui connaît déjà chaque réponse | 1er semestre 2021 | 2e semestre 2021 |
|---|---:|---:|
| Témoins seuls | 60,25 % | 61,16 % |
| Témoins + taille moyenne + rythme | 60,55 % | 62,16 % |
| Apport des deux candidats, en points | 0,30 | 1,00 |
| 95e percentile du hasard apparié | 0,48 | 1,09 |

Les deux candidats couvrent une partie des mêmes erreurs : **149** réparations communes puis **90**. Après les témoins, il reste respectivement **13** et **44** réparations propres à leur union (taille seulement 13/37, rythme seulement 0/6, les deux 0/1). Les comparaisons conservent le même nombre de désaccords, leur recouvrement, la période, le côté de CUT et sa marge. **927** et **199** des 1 000 témoins égalent ou dépassent les apports observés. Pas de raison de privilégier ces deux experts sur la foi de leur plafond.

Rejeu des parents et bascules vérifiés, horloges et cohortes inchangées. Ce chiffre n'est possible qu'avec les réponses et ne mesure aucune prévision nouvelle. Résultats agrégés, réserve fermée. Rejeu sous verrou VALID et un fil : `PYTHONPATH=. python check.py base.py dossier_BTCUSDT taille.py rythme.py`, blobs des deux parents vérifiés. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
