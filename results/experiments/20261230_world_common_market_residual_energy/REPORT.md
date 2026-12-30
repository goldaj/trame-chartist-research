# J+1 — retirer le facteur marché médian n'ajoute pas de capacité exploitable

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json), révision préalable `a2233deb840d7c1d99629fce8d611e2ee7dfe741`. 112/112 BA parents reproduites, 80 nouveaux scores (192 au total), 16 SHA, 6 561 fixtures résidu/facteur en plus des 1 314 parents, 188 préfixes des codes, deux replays identiques 4,874/4,838 s ; SHA256 JSON produit `2f8522a752f0a9a1b4ab1cdcac1c435539fddbac9fd172ef832aa83b9227aa20`. 148 dates TRAIN, 2019 et 2020–21, réserve fermée. Aucun prix ou résultat individuel diffusé.

| Actif / période | LAST | Q natif | RES-Q | RES-L | RES-HALF | FACTOR-Q | RES-COUNT | RES-FACTOR | RES-LAG7 | H-LAG7 | RES-REV | H-REV |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC 2019 | 51,005 % | 47,880 % | 51,005 % | 49,743 % | 52,016 % | 51,757 % | 49,076 % | 49,145 % | 51,388 % | 50,125 % | 51,319 % | 51,303 % |
| BTC 2020–21 | 57,362 % | 49,793 % | 57,362 % | 54,748 % | 54,071 % | 53,724 % | 56,118 % | 54,074 % | 53,694 % | 56,234 % | 55,135 % | 56,262 % |
| ETH 2019 | 56,510 % | 51,807 % | 53,818 % | 56,833 % | 55,784 % | 54,774 % | 52,659 % | 54,765 % | 54,942 % | 49,524 % | 56,510 % | 45,970 % |
| ETH 2020–21 | 55,271 % | 51,666 % | 52,546 % | 51,141 % | 53,794 % | 52,013 % | 53,614 % | 53,103 % | 51,887 % | 52,206 % | 55,271 % | 49,121 % |
| XRP 2019 | 58,100 % | 58,092 % | 50,558 % | 53,982 % | 57,270 % | 55,845 % | 53,454 % | 58,100 % | 56,968 % | 54,811 % | 58,100 % | 53,808 % |
| XRP 2020–21 | 56,684 % | 53,352 % | 49,312 % | 51,405 % | 56,461 % | 54,922 % | 48,736 % | 56,684 % | 55,730 % | 56,389 % | 56,684 % | 49,872 % |
| LTC 2019 | 53,709 % | 49,159 % | 53,498 % | 50,863 % | 52,477 % | 50,173 % | 49,422 % | 53,341 % | 52,898 % | 51,967 % | 53,709 % | 52,192 % |
| LTC 2020–21 | 53,245 % | 49,077 % | 52,735 % | 51,572 % | 52,142 % | 49,786 % | 52,681 % | 52,434 % | 49,943 % | 53,698 % | 53,245 % | 51,749 % |

BTC récent : RES-Q modifie 498/731 codes face à Q natif, avec couverture 731/731. Il améliore le témoin natif faible de 7,569 pp (borne +4,159), mais donne **exactement LAST 57,362 %** (zéro R/D), comme en 2019. Son oracle libre et à support est lui aussi exactement LAST sur la période récente. RES-L 54,748 % ; RES-COUNT56,118 %, RES-HALF54,071 %. Les dix plafonds à support de ces nouvelles lectures sont tous exactement 57,362 % sur BTC 2020–21 : aucune décision fixe par cellule soutenue ne peut l'améliorer, même avec réponses connues. Il ne s'agit pas d'une borne générale sur toute grammaire dynamique. (Q natif 49,793 % ; l'avantage du résidu contre ce témoin n'est donc pas un gain prédictif.)

Sur XRP 2019, RES-COUNT porte l'oracle libre à **61,350 %**, mais le plafond avec soutien TRAIN ≥5/classe tombe à **59,563 %**, 229/365 origines soutenues. La prédiction réelle est 53,454 %, 53 R/67 D contre LAST58,100 %, b−7,854 pp. RES-HALF a aussi un oracle libre 60,754 %, plafonné sous support à LAST58,100 %. LTC2019 RES-FACTOR livre 60,998 % libre et 53,904 % supporté. Les contrôles par inversion ou retard ont également des plafonds libres proches ou dépassant 60 ; ils ne prouvent aucun apprentissage.

**0/80** bornes positives LAST, **0/80** scores ≥60 %. Dix bras donnent exactement LAST ; le plafond supporté maximal toutes familles et fenêtres reste 59,563 %. Le plus grand score point est 58,100 % (XRP, alias LAST). Aucun filtre ni réajustement sélectionné. Les médianes de pairs retirent une composante commune, mais l'architecture fixe à huit jours et seuils 1/3–2/3 ne produit pas de gain décisionnel. Poursuivre des sources nouvelles et des mécanismes qui ajoutent réellement de l'information, sans rebinning de ce lot.
