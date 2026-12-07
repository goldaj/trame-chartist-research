# D1-321 REPOSPAN — le calendrier SOFR contient deux jours sans quantiles numériques

[Protocole](../../../research/s3r_d1/PROTOCOL_321_REPOSPAN.md) · [Code](../../../research/token_grammar/repospan_d1.py) · [Mesures](metrics.json)

L'[export officiel](https://markets.newyorkfed.org/api/rates/secured/sofr/search.json?startDate=2018-04-02&endDate=2021-12-29) répond 200, **937 lignes** sous le plafond. Les 31 mai 2019 et 5 août 2021 contiennent des champs p1/p25/p75/p99 non numériques. La règle stricte rejette la série complète à cette étape ; ni rapprochement déclaré avec le pilote, ni quartiles ou fréquences calculés sur la longue série. Ne pas traiter ces valeurs comme zéros ni déplacer la date d'entrée du taux.

Un appel, diagnostics de schéma et deux relectures identiques. Une qualification suivante doit documenter ces marqueurs et isoler des absences explicites avant tout test, en gardant la politique de révision et les dates ouvrables séparées. Aucun BTC, aucun fit, réserve fermée.
