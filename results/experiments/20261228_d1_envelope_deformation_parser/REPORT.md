# Grammaire de translation/déformation de l'enveloppe J+1

[Protocole préalable](https://github.com/goldaj/trame-chartist-research/blob/8eeb4df3d23248f86ae6746b064f84401ca99f63/results/experiments/20261228_d1_envelope_deformation_parser/PROTOCOL.md). 15 625 suites synthétiques, 93 750 préfixes, 36 couples de bougies pour l'invariance affine et réflexion ; cap, neutralité et non-flush vérifiés. 54 ajustements/rejeux, neuf bras sur six fenêtres historiques. Chaque segment fixe sa règle avec sa première lettre, en distinguant translation commune haut/bas, expansion, contraction et égalité. 

| Fenêtre | LAST | NET | JOINT | FIXED | LAGLOW | COUNT | Fermetures DYN/FIXED/LAGLOW |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 44,059 % | 49,823 % | 46,783 % | 49,824 % | 50,789 % | 48,012 % | 73/91/73 |
| 2016 | 53,068 % | 53,956 % | 51,630 % | 52,949 % | 53,242 % | 53,196 % | 75/92/70 |
| 2017 | 46,597 % | 53,020 % | 52,052 % | 50,224 % | 51,115 % | 52,743 % | 72/91/78 |
| 2018 | 55,632 % | 51,996 % | 47,626 % | 54,151 % | 51,843 % | 51,616 % | 76/91/78 |
| 2019 | 51,005 % | 52,596 % | 50,272 % | 52,285 % | 48,179 % | 50,805 % | 84/91/76 |
| 2020–21 | 57,362 % | 49,748 % | 49,539 % | 46,824 % | 50,994 % | 53,630 % | 156/183/165 |

2020/21 : 156 fermetures contre FIXED183 et LAGLOW165, durée DYN moyenne4,654. 662/731 tokens JOINT vs FIXED différents. JOINT49,539 % contre LAST57,362 %, 401 modifications de décisions, 49 bonnes réponses nettes perdues. COUNT53,630 %, 26 nettes perdues, borne−7,980 points vs LAST. Le gain local NET en 2017 (53,020 contre46,597 %, borne +1,964 point) ne se transporte pas. Les bougies haut/bas ne prouvent aucun ordre intrabougie ou mécanisme de flux. Pas d'attribution unique : les témoins changent durée et/ou champs. 

Aucun 60 % confirmé ni promotion, réserve fermée, TWIN non apparié. [Code](run.js) · [Métriques](metrics.json), `node run.js <CSV tronqué lignes1–3654>`, sans prix ni prédictions par origine.
