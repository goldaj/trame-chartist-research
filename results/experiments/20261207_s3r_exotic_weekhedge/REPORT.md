# H1-397 WEEKHEDGE — pondération selon les erreurs récentes

[Protocole](../../../research/s3r_exotic/PROTOCOL_397_WEEKHEDGE.md) · [Code](../../../research/token_grammar/weekhedge_h1.py) · [Mesures](metrics.json)

| Bras | Précision équilibrée |
|---|---:|
| CUT | 55,714 % |
| Perte récente, sept familles | 55,675 % |
| Mêmes probabilités à parts égales | 55,675 % |
| Pertes vieillies de sept jours | 55,682 % |

Sur 43 800 origines, pondération récente −0,039 point face à CUT (IC95 mensuel [−0,095 ; +0,017]) et écart nul face à l'uniforme au score agrégé, pas des décisions toutes identiques par construction. 209 décisions changées face à CUT. Brier 0,245610 contre 0,245642 ; pas de gain directionnel. Même fenêtre commune pour tous les bras, résultats et retards connus au plus tard au cutoff. Deux relectures CPU exactes, réserve fermée. Ne pas rechoisir température ou fenêtre sur ce résultat.
