# WORLD · Le taux réel adjugé et la courbe réelle ne sont pas interchangeables

[Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](METRICS.json). Trois résultats d'origine sur le **même TIPS 9128285W6**, échéance 15/01/2029 : [janvier](https://treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190117_3.pdf), [mars](https://treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190321_3.pdf), [mai](https://treasurydirect.gov/instit/annceresult/press/preanre/2019/R_20190523_3.pdf). Même titre, mais **126 jours de maturité restante perdus** de la première adjudication à la troisième. Le 10 ans de la [courbe](https://fred.stlouisfed.org/data/DFII10) conserve une maturité constante.

| Adjudication | Résultat moins courbe de la veille | Résultat moins courbe du jour |
|---|---:|---:|
| 17 janvier | +0,9 pb | −4,1 pb |
| 21 mars | −0,2 pb | −0,2 pb |
| 23 mai | −3,3 pb | −1,3 pb |

En janvier, le signe s’inverse si la courbe du jour remplace celle de la veille. Les [avis de janvier](https://treasurydirect.gov/instit/annceresult/press/preanre/2019/A_20190110_1.pdf), [mars](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/A_20190314_2.pdf) et [mai](https://www.treasurydirect.gov/instit/annceresult/press/preanre/2019/A_20190516_3.pdf) placent la fin des offres compétitives à 13 h New York : 18 h UTC en janvier, 17 h ensuite. **Ce n'est pas l’heure de diffusion du résultat.** La courbe journalière du jour n'est pas une cote disponible avant cette clôture. Sans cotation pré-enchère du même titre, l’une et l’autre différences ne sont pas une mesure de surprise.

Piste événementielle distincte, à qualifier au niveau de la date pour J+1 avant tout fit. Pas de score, ni d’utilisation à H+1 ni de réserve. Rejouer l'arithmétique avec `node check.js`.
