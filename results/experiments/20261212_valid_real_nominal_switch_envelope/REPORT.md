# VALID — Les variantes de niveau ne proposent pas assez de corrections

[Protocole](PROTOCOL.md) de5febb. Mettre ce `check.py` à côté du module `nominal_check.py` (script du panel H1 ou D1 renommé) et de ses dépendances, puis rejouer les deux horizons séparément. Les empreintes et le repère sont reproduits. Une réparation unique est un cas où le repère se trompe et où au moins un bras peut donner l'autre sens. L'oracle choisit avec la vérité, sans rien prédire.

| Horizon / support | Référence | Bascules (uniques) / réparations (uniques), niveaux | Oracle niveaux | Oracle niveaux + âge et retard |
|---|---:|---:|---:|---:|
| H+1 commun, 17 088 h | 53,714 % | 252 / 110 | 54,379 % | 54,807 % |
| H+1 complet, 43 800 h | 55,714 % | 252 / 110 | 55,970 % | 56,136 % |
| J+1 commun, 712 j | 56,094 % | 48 / 18 | 58,621 % | 64,309 % |
| J+1 complet, 1 826 j | 54,521 % | 48 / 18 | 55,504 % | 57,724 % |

Réparables niveaux par vraie classe non-hausse / hausse : H+1 91 / 19, J+1 8 / 10. Témoins inclus H+1 182 réparables sur 434 bascules, J+1 59 sur 151. Le 64,309 % apparié exige le futur, inclut calendrier/retard et ne se maintient pas sur l'historique complet. À H+1 les niveaux n'offrent que +0,256 pp même parfaitement choisis sur toutes les origines ; à J+1 +0,983. Il ne suffit donc pas d'améliorer le sélecteur entre ces sorties. Cette borne ne porte que sur six variantes testées, pas sur l'information brute des taux, d'autres encodages ou une source indépendante. Réserve fermée.
