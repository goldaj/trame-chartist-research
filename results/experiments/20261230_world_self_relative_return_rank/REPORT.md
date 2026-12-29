# J+1 monde — percentile dans le propre historique des pairs

[Préenregistrement](PREREG.md) · [Code](run.py) · [Résultats agrégés](metrics.json). 30 déc. 2026. **Résultat négatif ; aucune promotion.** 712 scores/rejeux, 648/648 BA parent reproduites exactement, 64 nouvelles. 16 SHA d'archives vérifiés ; 6 561 nouvelles fixtures ternaires, 188 préfixes nouveau bras. Deux relectures strictement identiques (17,675 s / 17,128 s) SHA256 `60c3f902ac3b5809b6e60097ccb7fa3f2008c183d9d9db81c38baa9e63281ca0` du fichier JSON trié issu du script. TRAIN 2018 premier semestre, MONITOR 2019 et 2020–21 seulement, réserve fermée.

Ordre empirique dans 7/21 rendements antérieurs du même pair, avec égalités explicites et t exclu. Huit bras par fenêtre : majorité centrée relative à médiane et poids d'extrémalité des rangs sur signes bruts, rotation, retard 7. Ce n'est pas une prédiction de rendement ni une hypothèse d'indépendance des actifs. La comparaison de la majorité centrée à ROT/LAG compare des représentations différentes ; les témoins d'extrémalité sont les plus directement appariés.

| Actif | Fenêtre | Bras | BA % | Borne abs % | b LAST | b COUNT | b BODY | b VOL | b ROT | b LAG7 |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BTC | 2019–2020 | OWN7-CENTER-COUNT | 52,318 | 47,660 | -1,987 | -3,804 | -3,553 | -1,010 | -1,179 | -1,394 |
| BTC | 2019–2020 | OWN7-EXTREME-RANK | 49,591 | 46,481 | -3,969 | -5,042 | -5,481 | -2,453 | -2,400 | -3,047 |
| BTC | 2019–2020 | OWN7-ROT | 49,325 | 46,390 | -5,436 | -4,840 | -6,408 | -2,720 | 0,000 | -2,989 |
| BTC | 2019–2020 | OWN7-LAG7 | 50,389 | 47,151 | -4,052 | -4,061 | -5,193 | -1,451 | -0,893 | 0,000 |
| BTC | 2019–2020 | OWN21-CENTER-COUNT | 49,675 | 45,647 | -4,200 | -5,796 | -5,567 | -2,883 | -5,187 | -3,740 |
| BTC | 2019–2020 | OWN21-EXTREME-RANK | 48,245 | 44,990 | -6,785 | -6,026 | -7,740 | -3,226 | -5,842 | -5,591 |
| BTC | 2019–2020 | OWN21-ROT | 50,705 | 46,740 | -4,304 | -3,950 | -5,534 | -1,925 | 0,000 | -3,921 |
| BTC | 2019–2020 | OWN21-LAG7 | 50,905 | 46,548 | -3,478 | -3,489 | -4,783 | -0,734 | -3,900 | 0,000 |
| BTC | 2020–2022 | OWN7-CENTER-COUNT | 58,149 | 54,562 | -1,203 | -1,906 | -3,313 | -2,444 | -2,526 | -2,902 |
| BTC | 2020–2022 | OWN7-EXTREME-RANK | 58,122 | 55,089 | -0,861 | -0,890 | -2,647 | -1,095 | -1,580 | -1,813 |
| BTC | 2020–2022 | OWN7-ROT | 57,923 | 55,499 | -1,615 | -1,227 | -3,002 | -1,451 | 0,000 | -2,363 |
| BTC | 2020–2022 | OWN7-LAG7 | 58,422 | 55,550 | -1,174 | -0,471 | -2,492 | -0,847 | -1,454 | 0,000 |
| BTC | 2020–2022 | OWN21-CENTER-COUNT | 55,683 | 51,818 | -3,988 | -4,396 | -5,688 | -4,422 | -3,206 | -3,649 |
| BTC | 2020–2022 | OWN21-EXTREME-RANK | 55,744 | 52,828 | -4,379 | -3,666 | -5,724 | -3,462 | -2,566 | -3,307 |
| BTC | 2020–2022 | OWN21-ROT | 56,072 | 53,391 | -4,118 | -3,613 | -5,209 | -3,610 | 0,000 | -2,632 |
| BTC | 2020–2022 | OWN21-LAG7 | 56,645 | 54,161 | -3,312 | -2,492 | -4,486 | -2,973 | -1,434 | 0,000 |
| ETH | 2019–2020 | OWN7-CENTER-COUNT | 55,883 | 51,992 | -3,579 | -0,534 | -3,612 | -2,468 | -2,619 | -3,805 |
| ETH | 2019–2020 | OWN7-EXTREME-RANK | 54,736 | 51,299 | -4,887 | -0,603 | -4,392 | -2,677 | -1,923 | -3,857 |
| ETH | 2019–2020 | OWN7-ROT | 54,374 | 51,325 | -6,059 | -1,443 | -5,008 | -3,116 | 0,000 | -4,121 |
| ETH | 2019–2020 | OWN7-LAG7 | 56,020 | 52,675 | -4,099 | 1,003 | -2,357 | -1,721 | -1,063 | 0,000 |
| ETH | 2019–2020 | OWN21-CENTER-COUNT | 53,367 | 49,364 | -6,129 | -1,346 | -6,838 | -4,887 | -3,468 | -5,249 |
| ETH | 2019–2020 | OWN21-EXTREME-RANK | 57,725 | 54,015 | -1,988 | 2,458 | -1,488 | 0,262 | 1,274 | -0,722 |
| ETH | 2019–2020 | OWN21-ROT | 53,199 | 49,347 | -7,911 | -2,459 | -6,928 | -4,921 | 0,000 | -5,173 |
| ETH | 2019–2020 | OWN21-LAG7 | 55,393 | 52,086 | -4,660 | 0,335 | -3,869 | -1,699 | -0,715 | 0,000 |
| ETH | 2020–2022 | OWN7-CENTER-COUNT | 56,902 | 53,989 | -0,515 | -2,513 | -2,739 | -2,804 | -0,756 | -1,728 |
| ETH | 2020–2022 | OWN7-EXTREME-RANK | 57,110 | 54,266 | -0,385 | -1,923 | -2,092 | -2,498 | -0,250 | -1,100 |
| ETH | 2020–2022 | OWN7-ROT | 55,755 | 53,336 | -1,624 | -3,158 | -3,527 | -4,052 | 0,000 | -2,552 |
| ETH | 2020–2022 | OWN7-LAG7 | 56,183 | 53,275 | -2,047 | -3,103 | -3,165 | -3,604 | -1,888 | 0,000 |
| ETH | 2020–2022 | OWN21-CENTER-COUNT | 55,767 | 53,245 | -1,596 | -3,147 | -3,644 | -3,973 | -2,589 | -1,547 |
| ETH | 2020–2022 | OWN21-EXTREME-RANK | 57,441 | 54,914 | -0,176 | -2,234 | -2,037 | -2,764 | -0,613 | 0,365 |
| ETH | 2020–2022 | OWN21-ROT | 56,141 | 53,370 | -1,854 | -3,033 | -3,438 | -3,815 | 0,000 | -1,042 |
| ETH | 2020–2022 | OWN21-LAG7 | 55,133 | 52,313 | -2,474 | -3,925 | -4,429 | -4,839 | -3,136 | 0,000 |
| XRP | 2019–2020 | OWN7-CENTER-COUNT | 57,036 | 53,216 | -3,920 | -3,134 | -2,764 | -5,584 | -2,143 | -3,185 |
| XRP | 2019–2020 | OWN7-EXTREME-RANK | 57,655 | 54,383 | -4,186 | -1,663 | -1,328 | -4,487 | -0,653 | -2,726 |
| XRP | 2019–2020 | OWN7-ROT | 55,475 | 50,814 | -6,522 | -3,373 | -3,290 | -6,814 | 0,000 | -5,777 |
| XRP | 2019–2020 | OWN7-LAG7 | 57,511 | 53,996 | -3,142 | -1,632 | -1,457 | -4,238 | -1,345 | 0,000 |
| XRP | 2019–2020 | OWN21-CENTER-COUNT | 59,811 | 55,683 | -0,765 | 0,397 | 0,315 | -3,526 | -1,016 | -1,105 |
| XRP | 2019–2020 | OWN21-EXTREME-RANK | 59,268 | 54,749 | -3,564 | -1,574 | -1,216 | -3,567 | -1,813 | -2,033 |
| XRP | 2019–2020 | OWN21-ROT | 57,172 | 52,339 | -4,563 | -2,205 | -1,772 | -4,468 | 0,000 | -2,744 |
| XRP | 2019–2020 | OWN21-LAG7 | 57,104 | 52,640 | -4,872 | -2,134 | -1,856 | -4,376 | -2,881 | 0,000 |
| XRP | 2020–2022 | OWN7-CENTER-COUNT | 55,722 | 52,547 | -3,003 | -2,973 | -1,592 | -2,832 | -2,340 | -4,474 |
| XRP | 2020–2022 | OWN7-EXTREME-RANK | 55,342 | 52,476 | -4,516 | -2,778 | -1,442 | -2,402 | -1,523 | -4,251 |
| XRP | 2020–2022 | OWN7-ROT | 55,345 | 52,631 | -3,954 | -2,229 | -0,871 | -2,233 | 0,000 | -4,233 |
| XRP | 2020–2022 | OWN7-LAG7 | 57,439 | 54,482 | -1,678 | -0,230 | 0,883 | -0,346 | 0,241 | 0,000 |
| XRP | 2020–2022 | OWN21-CENTER-COUNT | 54,969 | 51,893 | -4,657 | -3,894 | -2,320 | -3,765 | -2,157 | -2,419 |
| XRP | 2020–2022 | OWN21-EXTREME-RANK | 55,200 | 52,468 | -4,086 | -2,196 | -1,202 | -2,579 | -1,094 | -1,102 |
| XRP | 2020–2022 | OWN21-ROT | 54,300 | 51,601 | -4,778 | -3,318 | -1,791 | -3,356 | 0,000 | -2,398 |
| XRP | 2020–2022 | OWN21-LAG7 | 54,497 | 51,421 | -4,910 | -3,524 | -2,274 | -3,573 | -2,235 | 0,000 |
| LTC | 2019–2020 | OWN7-CENTER-COUNT | 53,739 | 50,073 | -2,493 | -3,588 | -2,715 | -3,955 | -3,300 | -3,061 |
| LTC | 2019–2020 | OWN7-EXTREME-RANK | 52,267 | 48,879 | -4,281 | -5,456 | -3,595 | -5,432 | -4,291 | -4,670 |
| LTC | 2019–2020 | OWN7-ROT | 54,197 | 51,633 | -2,029 | -2,692 | -2,577 | -2,443 | 0,000 | -2,947 |
| LTC | 2019–2020 | OWN7-LAG7 | 54,489 | 50,811 | -1,586 | -2,617 | -1,694 | -3,136 | -2,401 | 0,000 |
| LTC | 2019–2020 | OWN21-CENTER-COUNT | 53,596 | 50,196 | -3,368 | -3,864 | -3,096 | -3,328 | -3,468 | -4,453 |
| LTC | 2019–2020 | OWN21-EXTREME-RANK | 54,775 | 51,518 | -1,794 | -2,962 | -1,028 | -2,967 | -2,438 | -3,981 |
| LTC | 2019–2020 | OWN21-ROT | 54,520 | 51,502 | -2,436 | -2,286 | -2,009 | -2,287 | 0,000 | -2,753 |
| LTC | 2019–2020 | OWN21-LAG7 | 55,571 | 52,357 | -1,164 | -0,961 | -1,390 | -0,877 | -0,715 | 0,000 |
| LTC | 2020–2022 | OWN7-CENTER-COUNT | 54,189 | 51,429 | -1,071 | 0,065 | -1,363 | 0,022 | 1,010 | -0,313 |
| LTC | 2020–2022 | OWN7-EXTREME-RANK | 52,150 | 49,127 | -3,308 | -1,292 | -2,994 | -1,523 | -0,490 | -2,010 |
| LTC | 2020–2022 | OWN7-ROT | 50,793 | 47,595 | -4,618 | -2,215 | -4,240 | -2,566 | 0,000 | -3,193 |
| LTC | 2020–2022 | OWN7-LAG7 | 51,928 | 49,055 | -3,513 | -1,276 | -2,923 | -1,618 | -1,103 | 0,000 |
| LTC | 2020–2022 | OWN21-CENTER-COUNT | 51,678 | 48,735 | -3,740 | -2,171 | -4,113 | -2,215 | -4,571 | -2,880 |
| LTC | 2020–2022 | OWN21-EXTREME-RANK | 53,110 | 50,344 | -2,365 | -0,595 | -1,775 | -0,660 | -2,602 | -1,105 |
| LTC | 2020–2022 | OWN21-ROT | 53,665 | 51,105 | -1,771 | 0,280 | -1,184 | 0,083 | 0,000 | -0,251 |
| LTC | 2020–2022 | OWN21-LAG7 | 52,196 | 49,208 | -2,956 | -1,012 | -2,588 | -1,119 | -3,151 | 0,000 |

- BTC récent : OWN7-EXTREME-RANK 58,122 % contre LAST 57,362 %, 31R classe0/31D classe1, aucune autre bascule, borne LAST −0,861, COUNT −0,890, ROT −1,580, LAG −1,813 points. Le retard nominal fait mieux (58,422 %), le rang à 21 jours 55,744 %. BTC 2019 OWN7-EXTREME-RANK 49,591 % vs LAST 51,005 %. La meilleure BA réelle récente CENTER-COUNT7 (58,149 %) n'est pas robuste : −1,203 points de borne LAST. Huit vecteurs distincts par fenêtre, 135/160 et 178/158 différences de code BTC récent vs rotation/retard 7 et 21 jours.
- ETH 2020–21 rang21 57,441 %, b LAST −0,176, COUNT −2,234, BODY −2,037, VOL −2,764. XRP 2019 CENTER-COUNT21 59,811 %, borne absolue 55,683 %, LAST −0,765 ; récent 54,969 %, pas de transport. LTC récent CENTER-COUNT7 54,189 % et b COUNT +0,065 mais LAST −1,071.
- **0/64** bornes positives LAST ; 0/64 LAST+COUNT ; aucune BA nominale ni borne absolue ≥60 %. Les différences de rang à échelle native des pairs ne constituent pas une sélection des voix qui corrigent la cible. Aucun réglage d'après MONITOR, aucune donnée individuelle publiée.
