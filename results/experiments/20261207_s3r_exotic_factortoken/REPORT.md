# H1-412 FACTORTOKEN — première mise en œuvre du guide TRAME

[Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/factortoken_h1.py) · [Agrégats](metrics.json) · [Guide](../../../research/token_grammar/GUIDE_BONNE_GRAMMAIRE_20261207.md)

Un symbole à trois états et cinq attributs séparés par fragment, sans identifiant combinatoire. Les fermetures restent figées, l'origine reçoit seulement l'âge du dernier fragment ouvert. Les tests de préfixe et de trou passent. La syntaxe relie les quatre fragments clos entre eux ; le témoin conserve les mêmes attributs aux mêmes positions et change seulement les liaisons.

| Découpage | Attributs seuls | Liaisons réelles | Liaisons témoin |
|---|---:|---:|---:|
| Fixe | 55,664 % | 55,686 % | 55,634 % |
| Adaptatif | **55,735 %** | 55,684 % | 55,710 % |

CUT **55,714 %**, 43 800 origines, 43 056 ajustées. Avec liaisons adaptatives : −0,030 point vs CUT (IC95 mensuel [−0,149 ; +0,080]), 459 réparations et 473 dégradations ; −0,026 point face aux liaisons témoin (IC [−0,096 ; +0,041]). Le meilleur score brut est adaptatif **sans** liaison (+0,020 point vs CUT; aucune preuve d'un nouveau repère). La perte logarithmique est de 0,987348 bit/origine pour les liens adaptatifs et 0,987349 pour CUT ; plus basse avec le fixe sans liaison (0,987208). Aucun avantage établi pour cette syntaxe.

La couverture moyenne des quatre fragments diffère (10,61 h contre 12 h fixes), donc leur contraste ne sépare pas durée représentée et choix des frontières. La distribution adaptative sur 43 800 origines : 23 779 derniers fragments de 2 h, 11 472 de 3 h, 8 549 de 4 h. Le pilote ne prétend pas mesurer le coût de sérialisation des données d'entrée, seulement la perte de prévision. Il ne prédit pas son propre prochain token.

Bitstamp 2017–21, embargo de 20 h, 720 TRAIN minimum, 2 000 rééchantillonnages mensuels (seed 20261207), deux exécutions identiques, réserve fermée. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/factortoken_h1.py exotic412/a`.
