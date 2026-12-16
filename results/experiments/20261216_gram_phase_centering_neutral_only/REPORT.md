# GRAM — Le centrage ne change que des signes bruts neutres

Si D est un entier non nul, |ND|≥N. Avec K<N marques de volume et un contraste E des bords dans {−1,0,+1}, |KE|<N : **ND−KE garde le signe de D**. Si D=0, le signe centré vaut −E lorsque K>0, sinon zéro. Au cas limite K=N, une valeur non nulle peut devenir nulle, mais ne s’inverse jamais.

- **66 960 cas algébriques** à cardinal strict : 992 changements, **tous à partir d’un signe neutre**. Le contrôle K=N contient 62 passages d’un signe affirmé à zéro, et aucune inversion.
- **9 472 paires** de chaînes de huit marques avec au plus deux volumes forts, sur **75 776 phases** : 15 616 changements, dont 1 952 en phase zéro. Aucune inversion de signes affirmés.
- Un alphabet de cinq états (« précède », « suit », « neutre », « neutre avec marque d’amplitude au bord gauche ou droit ») accompagné du bit de présence d’au moins un volume fort permet de retrouver les deux lectures. Il sépare le véritable ordre de l'information de bord au lieu d'appeler une coïncidence « avance ».

Cela explique le mécanisme des recodages, pas leur valeur de prévision. Dans la [variante D1](../20261216_d1_precedence_edge_centering/REPORT.md), la requalification d'une neutralité change aussi les compartiments du compteur d’apprentissage, donc peut modifier plusieurs décisions futures. Aucun accès aux données de marché dans cette fixture. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json).
