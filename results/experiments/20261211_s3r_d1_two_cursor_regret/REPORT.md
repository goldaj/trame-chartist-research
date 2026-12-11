# D1-1106 · Regret du routage à deux curseurs

Transposition exacte de H1-1206 aux journées UTC entièrement closes. Le coût glouton est comparé au coût minimal du seul préfixe observé ; le premier regret après accord à coût positif ferme le token.

- **53,360 % contre 54,521 % pour TWIN** sur 1 826 jours ; −1,161 point, IC mensuel 95 % [−2,315 ; +0,024]. Brier 0,247681 contre 0,247736. 588 clôtures, 118 décisions modifiées.
- Durée seule 53,487 %, sans garde 53,741 %, départage opposé 54,021 %, ordre inverse 53,004 %. En mode local, le score brut atteint **54,843 %** pour 45 décisions modifiées, identique en score sans le champ regret ; durée locale 54,750 %, histogramme local 54,682 %. Ce résultat secondaire ne valide ni le seuil ni l’apport du regret ; contrôler les différences appariées avant tout suivi.
- Aucune nouvelle grammaire : même règle que H1. Trois contrôles UTC, double rejeu CPU exact. Bitstamp pré-2022, réserve 2022–26 fermée. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/two_cursor_regret_d1_1106.py) · [Mesures](metrics.json).
