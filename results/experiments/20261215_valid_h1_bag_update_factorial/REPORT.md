# VALID H+1 — La mise à jour des fréquences par contexte a un effet propre

Mêmes deux lots de 17 520 heures et même CUT. Comparaison entre 90 jours figés à la fin de TRAIN et les 90 derniers jours clos à chaque prévision. Le décompte des amplitudes fortes reste inchangé.

| Mise à jour du décompte par contexte / de sa fréquence générale | Token exact 2018–19 | Token exact 2020–21 |
|---|---:|---:|
| Aucune | 33,73 % | 33,45 % |
| Fréquence générale seulement | 39,24 % | 33,50 % |
| Décompte par contexte seulement | 41,18 % | 35,27 % |
| Les deux | **41,35 %** | 35,14 % |

Avec une fréquence générale déjà mise à jour, apprendre aussi les associations par contexte ajoute **+2,11 et +1,64 points** (IC mensuels [+0,72 ; +3,46] et [+0,62 ; +2,51]). Le gain de perte logarithmique amplitude correspondant vaut 0,06830 et 0,02297. Mettre à jour la seule fréquence générale a un effet plus variable sur l’exactitude. Le comparateur plus fort, fréquence roulante sans contexte, réduit le bilan des deux mises à jour ensemble à **+0,63 et +1,15 point**, avec incertitude sur le premier lot.

Le gain concerne une grammaire et le **token exact**, pas le prochain sens. Sens inchangé (57,27 % et 55,31 % de précision équilibrée). Le gel des 90 derniers jours est un témoin particulier, pas la meilleure tête figée possible ; cet audit ne valide pas non plus une horloge en production. Aucun accès à la réserve. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
