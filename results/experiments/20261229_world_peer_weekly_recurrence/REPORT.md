# Récurrence des pairs sur quatre semaines — J+1

[Protocole](PROTOCOL.md) gelé au commit af37bfe2488bef7530c757001035169d79415cd5. 16 SHA, 507 fixtures, 184 préfixes avec permutation des identités, deux replays byte-identiques ; dates communes, 148 TRAIN et 184 inutilisées par actif, 365/731 DEV. i≥32 retire 12 anciennes origines TRAIN face aux lots i≥20 ; tous les bras actuels exactement appariés. 96 évaluations. BTC, ETH, XRP, LTC Bitstamp USD, 2018–21 seulement.

| Actif | Cibles | LAST | COUNT8 | PEER | OWN7 | PEER6 | PEER7 | PEER8 | REL7 | REL phase 6 | JOINT7 | OWN28 | PEER28 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 45,337 | 51,651 | 47,300 | 48,512 | 48,463 | 50,192 | 51,005 | 51,567 | 48,627 | 48,594 | 50,639 |
| BTC | 2020–21 | 57,362 | 52,943 | 57,365 | 51,733 | 52,505 | 52,625 | 46,826 | 57,362 | 56,054 | 50,878 | 54,399 | 51,552 |
| ETH | 2019 | 56,510 | 51,904 | 52,652 | 54,081 | 48,671 | 50,534 | 54,147 | 52,736 | 55,716 | 48,936 | 47,672 | 48,682 |
| ETH | 2020–21 | 55,271 | 51,169 | 57,356 | 49,467 | 49,857 | 49,648 | 54,431 | 51,737 | 55,078 | 48,585 | 47,784 | 47,465 |
| XRP | 2019 | 58,100 | 53,899 | 56,267 | 55,158 | 47,391 | 51,667 | 49,706 | 59,276 | 58,311 | 50,769 | 54,367 | 55,324 |
| XRP | 2020–21 | 56,684 | 51,982 | 55,998 | 54,315 | 49,299 | 55,852 | 49,549 | 56,721 | 56,436 | 49,641 | 51,569 | 51,661 |
| LTC | 2019 | 53,709 | 54,032 | 54,557 | 47,928 | 54,940 | 49,459 | 48,941 | 53,709 | 50,428 | 48,716 | 53,438 | 49,474 |
| LTC | 2020–21 | 53,245 | 55,104 | 51,372 | 50,361 | 54,395 | 47,843 | 50,555 | 53,245 | 51,616 | 50,354 | 50,448 | 51,215 |

- BTC PEER7 52,625 % récent, inférieur à LAST 57,362 % (134 réparations/168 dégradations ; borne −9,037 pp). Le code diffère de PEER6/8 sur 672/650 des 731 jours. REL7 exactement LAST pour les deux fenêtres, comme LTC. Pas de preuve d'intérêt pratique de cette périodicité pour BTC.
- XRP REL7 2019 : 59,276 % vs LAST 58,100, 4 réparations/0 dégradation. Six bornes positives (+0,329 vs LAST, +2,620 vs COUNT8, +0,032 vs PEER, +1,092 vs OWN7, +7,201 vs PEER6, +4,986 vs PEER8). Très peu de décisions changées, multiplicité des 96 évaluations non corrigée. Récent 56,721 vs LAST56,684 (7 réparations/6 dégradations) ; la borne descend à −0,862 vsLAST et −1,459 vsPEER. Non transporté et n'atteint pas 60 % même nominalement.
- ETH PEER courant 57,356 % récent contre LAST55,271 mais borne−0,102 ; les retards de quatre semaines ne dépassent pas ce témoin. LTC PEER7 récent 47,843 %. Les actifs partagent un marché corrélé, pas de réplication indépendante.
- REL7 mesure un contraste de phase, pas une nouvelle donnée externe. La clôture de la veille ou plus ancienne est utilisée pour la phase de la cible. Ni disponibilité macro historique ni paiement/ordre testés.

Reproduction : `python run.py <BTC2018-19> <BTC2020-21> <ETH2018-19> <ETH2020-21> <XRP> <LTC>`. Le code vérifie les empreintes des archives natives, écarte trois lignes LTC en dehors de leur année sans utiliser la réserve. Aucun prix brut, poids ni décisions par origine publiés. Aucun gain transporté. Réserve fermée, pas de conclusion de rentabilité.
