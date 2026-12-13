# GRAM : mesurer quelle partie du token est mieux prédite

[Protocole](PROTOCOL.md) · [Code](check.py), `python check.py`, assertions de normalisation et des 24 renomages communs des classes passées. Motivation : [JOINTLETTER](../20261207_s3r_exotic_jointletter/REPORT.md) prédit mieux la lettre sur BTC, mais moins bien la direction ; son rapport ne décompose pas l’amélioration. Ici les modèles sont construits sur **seize cas artificiels**, pas sur le marché.

| Modèle | Perte du signe, bits | Perte auxiliaire sachant le signe, bits | Perte de la lettre, bits | Lettre exacte | Signe via somme des classes |
|---|---:|---:|---:|---:|---:|
| A (signe mieux prédit) | 0,7370 | 1,0000 | 1,7370 | 0 % | 100 % |
| B (auxiliaire mieux prédit) | 1,0291 | 0,0740 | 1,1031 | 100 % | 0 % |

La perte totale est une somme exacte, puisque la probabilité du vrai token est le produit P(signe) × P(auxiliaire | signe). B gagne sur la lettre en perdant sur le signe. A montre aussi pourquoi **la classe individuelle la plus probable n’indique pas forcément la direction la plus probable** : deux classes du bon côté ont chacune 0,30, une classe du mauvais côté 0,32 ; la masse totale est pourtant 0,60 contre 0,40. Les pourcentages extrêmes sont par construction. En évaluation TRAME, conserver le seuil directionnel fixé avant le test (0,5 ici seulement), agréger toutes les masses du signe et publier les trois pertes avant de promouvoir un token plus riche. Ne pas élargir les classes sur un lot de confirmation. Aucun ajustement, signal ou score BTC.
