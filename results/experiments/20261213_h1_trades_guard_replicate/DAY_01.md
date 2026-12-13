# Réplication 1/3 : 1er novembre 2021

Trois derniers segments HTTP 206 vérifiés, archive officielle complète de 22 901 074 octets, SHA-256 conforme à celui fixé dans le [protocole](./PROTOCOL.md). Rejeu verrouillé de l’analyse du pilote (15 novembre). **1 440/1 440 minutes appariées, égalité OHLC, volume et nombre de transactions sur toutes**. 1 472 636 exécutions, dont 543 356 voisinages au même horodatage (36,90 %). Ce sont des horodatages d'exécution archivés, pas des délais de réception.

| Garde de fin d'heure | Volume masqué | Signes de flux modifiés | Bandes terminales déplacées | Premiers paquets changés |
|---:|---:|---:|---:|---:|
| 1 s | 0,0134 % | 0/24 | 2/24 | 0/24 |
| 5 s | 0,1512 % | 0/24 | 4/24 | 0/24 |
| 60 s | 2,3621 % | 0/24 | 13/24 | 4/24 |

La garde de 60 s fait aussi disparaître dix bandes observées. Sur le 15 novembre, cette garde masquait 1,66 % du volume et déplaçait déjà 10/24 bandes terminales, avec 1 changement de signe de flux et aucun premier paquet changé. La fragilité de la position terminale se répète, celle du premier paquet ou du signe de flux ne suit pas le même motif. Les 835/1 440 minutes (57,99 %) à premier volume ambigu et les 46,19 % du volume hors bande terminale **minute** sont distincts des mesures **horaires** du tableau. Aucune conclusion de prédiction : il reste les 8 et 22 novembre déjà fixés, sans aucun changement de définition ni de grille.

Le [comparateur](./check.py) relit les ZIP vérifiés, refuse les minutes non concordantes et n’exporte que les agrégats. Rien n'est ajouté au jeu d’apprentissage.
