# Partage des comptes : la masse 4 à 12 ne change aucune direction figée

[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [Lot parent](../../../results/experiments/20261228_world_d1_trajectory_dialect_pooling/REPORT.md)

PEERMASS divise les comptes des trois actifs de référence par trois avant lissage de masse 4. Multiplier numérateur et dénominateur par trois équivaut à PEERALL avec masse 12. Pour l'alphabet de k cellules, comptes entiers a0,a1 et totaux N0,N1, la comparaison stricte s'écrit

`D(M)=k(a1*N0−a0*N1)+M[k(a1−a0)+N0−N1]`.

La décision est hausse ssi D(M)>0. L'expression affine en M implique que si les deux extrémités ont la même décision, toute masse réelle entre elles a aussi cette décision. La condition suffisante 12|k(a1−a0)+N0−N1|<k couvre seulement 1503 cellules ; elle est non nécessaire. Les 10 273 autres sont vérifiées par comparaison exacte des deux extrémités.

**0 bascule sur 11 776 états, aucune égalité aux extrémités**, 16 tables (2 quotients × quatre cibles × deux TRAIN). Ainsi les deux variantes PEERALL et PEERMASS sont exactement le même expert directionnel pour ces tables figées, y compris les états absents de TRAIN ou DEV. Toute masse effective de 4 à 12 donne les mêmes décisions ; les probabilités peuvent changer, et un modèle réappris peut se comporter autrement. Cette identité ne s'étend pas sans contrôle aux autres masses ou alphabets : 864 bascules sont obtenues parmi 32 400 fixtures de comptes synthétiques.

4 096 mots et 28 672 contrôles du quotient, 32 400 fixtures de comptes, 11 776 comparaisons réelles de cellules TRAIN. Deux sorties identiques. Les 16 empreintes archives natives historiques sont vérifiées. Aucune nouvelle prévision, fit, score marché, collecte, réserve ni promotion. Code utilise les six arguments de répertoires du lot parent.
