# Identité du pair minoritaire · J+1

[Protocole avant résultats](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). 16 masques, 16 états légaux K+identité, bijection exacte ; 16 SHA, 330/695 TRAIN et 365/731 DEV, 8/8 BA COUNT reproduites. La masse des facteurs est normalisée à 2,23e−16 près. UNIFORM reproduit COUNT à 1e−14 près, aucune décision changée. Toutes les factorisations gardent exactes les décisions COUNT aux contextes unanimes. Deux replays identiques SHA256 de la sortie triée `d571f4ad042eaae576966b44e8a03db479c50385a57a3332d47a90e81dd58847`. 72 évaluations.

| Cible | DEV | LAST | COUNT | MASK | POOL | BREADTH | OWN | FULL | ROTATE | Borne FULL−COUNT (pp) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019 | 51,005 | 51,968 | 51,420 | 51,968 | 51,253 | 51,587 | 50,655 | 50,589 | -2,968 |
| BTC | 2020–21 | 57,362 | 59,011 | 57,193 | 57,632 | 57,111 | 57,576 | 57,193 | 57,647 | -3,290 |
| ETH | 2019 | 56,510 | 53,396 | 53,689 | 53,493 | 53,493 | 53,532 | 53,346 | 53,875 | -2,752 |
| ETH | 2020–21 | 55,271 | 55,506 | 53,158 | 55,327 | 54,276 | 54,732 | 53,158 | 54,664 | -4,061 |
| XRP | 2019 | 58,100 | 56,689 | 57,119 | 57,677 | 57,632 | 57,564 | 56,712 | 57,270 | -2,598 |
| XRP | 2020–21 | 56,684 | 57,029 | 56,366 | 56,388 | 56,388 | 56,366 | 56,366 | 54,118 | -1,568 |
| LTC | 2019 | 53,709 | 54,332 | 55,488 | 55,203 | 55,203 | 55,488 | 55,203 | 53,919 | -0,858 |
| LTC | 2020–21 | 53,245 | 51,533 | 52,570 | 53,090 | 52,403 | 52,128 | 52,570 | 53,199 | -0,467 |

**Conclusion : l'identité minoritaire complète le code, mais ne permet pas de confirmer une meilleure direction.** BTC 2020/21 : 200/731 contextes mixtes, 136 identités modifiées par ROTATE. FULL 57,193 % contre COUNT 59,011 %, 19R/28H, borne −3,290 pp. FULL et MASK exactement mêmes décisions sur les quatre cibles récentes (mais NLL distincte ; BTC 0,69934 vs 0,70196, toutes deux au-dessus de COUNT 0,68893). En 2019, seules 7/7/7/3 décisions distinguent FULL de MASK pour BTC/ETH/XRP/LTC. Le lissage légal préserve mieux la calibration de FULL que le masque nominal sur certains cas sans améliorer la direction. Le contexte minoritaire est donc réel, mais ni FULL, ni les regroupements POOL/BREADTH/OWN ne montrent une borne positive contre COUNT. LTC POOL atteint 53,090 % contre COUNT 51,533 %, 51R/41H, borne −0,148 pp, tandis que ROTATE atteint 53,199 %. Pas de gain robuste, ne pas retuner. Aucun changement de la règle de prévision précédente.

Rejouer `python run.py <six dossiers Bitstamp épinglés BTC 2018/19, BTC 2020/21, ETH 2018/19, ETH 2020/21, XRP, LTC>`. Aucun prix, poids ou résultat individuel. Réserve fermée.
