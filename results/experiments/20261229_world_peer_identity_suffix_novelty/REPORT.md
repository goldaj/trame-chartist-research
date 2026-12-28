# Nouveauté du suffixe d'identité des pairs J+1

Préenregistré avant calcul ([protocole](PROTOCOL.md), commit 8ff81f34bab377178d646ddd406ef4d4412d5ad5). 16 SHA archives contrôlés ; deux sorties identiques (`cmp`). 512 fixtures, 1 536 préfixes, 168 différences de longueur finales identité/compte. 64 évaluations par convention bras/fenêtres, pas de double comptage du rejeu.

| Cible | DEV | N | LAST | COUNT | PREV | IDENTITY | COUNTWORD | JOINT | DELAY | GAP |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 365 | 51,005 % | 51,968 % | 51,289 % | 53,866 % | 50,424 % | 48,280 % | 50,292 % | 52,568 % |
| BTC | 2020–2021 | 731 | 57,362 % | 59,011 % | 54,690 % | 55,619 % | 50,072 % | 50,115 % | 53,682 % | 58,119 % |
| ETH | 2019 | 365 | 56,510 % | 53,396 % | 51,535 % | 50,242 % | 53,160 % | 50,191 % | 56,530 % | 54,090 % |
| ETH | 2020–2021 | 731 | 55,271 % | 55,506 % | 53,793 % | 55,271 % | 55,507 % | 56,778 % | 54,247 % | 53,005 % |
| XRP | 2019 | 365 | 58,100 % | 56,267 % | 57,081 % | 54,570 % | 57,044 % | 54,065 % | 49,080 % | 57,014 % |
| XRP | 2020–2021 | 731 | 56,684 % | 57,538 % | 54,203 % | 56,326 % | 54,410 % | 53,026 % | 55,681 % | 56,539 % |
| LTC | 2019 | 365 | 53,709 % | 54,332 % | 51,134 % | 47,935 % | 50,511 % | 48,619 % | 51,524 % | 53,986 % |
| LTC | 2020–2021 | 731 | 53,245 % | 51,533 % | 53,669 % | 52,168 % | 48,464 % | 49,443 % | 52,902 % | 53,601 % |

## Conclusion

- La mémoire d'identité n'est pas réductible au mot des décomptes : BTC 2019/2020–21 110/231 discordances de longueur et 221/472 contre le retard. Le témoin GAP isole la perte due à l'identité, avec une borne de +0,134 pp vs LAST 2019, mais −1,655 vs COUNT. En 2020/21 GAP 58,119 % vs COUNT 59,011 % (18R21H, borne −2,105 pp). Il bat le retard de façon descriptive (borne +1,047 pp), pas le décompte courant.
- IDENTITY BTC récent 55,619 % (75R102H vs COUNT, borne −6,363 pp), COUNTWORD 50,072 %. ETH JOINT 56,778 % vs COUNT 55,506 % mais borne −1,335 pp et vs LAST −1,367 pp. Aucun bras ajouté n'a de borne positive vs COUNT sur huit fenêtres ; ne pas agréger les quatre actifs comme échantillons indépendants.
- Longueurs identiques sous complément et permutation globale ne garantissent pas la prédiction du signe ; occurrence antérieure peut chevaucher le suffixe. Les résultats sont exploratoires. 60 % non confirmé, réserve 2022–26 fermée. Ne pas réoptimiser sur ces fenêtres.

[Code](run.py) · [Agrégats](metrics.json). Aucun prix, prévision par date ni modèle sérialisé.
