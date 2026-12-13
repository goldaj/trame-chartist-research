# VALID — la familiarité ne choisit pas mieux les bascules à budget égal

[Protocole avant calcul](PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json) · [D1-812 original](../20261209_s3r_d1_familiaritygate/REPORT.md)

**1 826 jours**, reproduction exacte à l'arrondi du filtre principal : **1 255** dates acceptées et **199** décisions changées. Les 32 témoins sélectionnent chacun exactement 199 désaccords Ridge/TWIN, avec les mêmes quotas par année, masque de clôtures et sens de la décision TWIN (**25 strates actives**), sans accéder aux résultats du marché pour choisir les dates.

| Approche | Précision équilibrée |
|---|---:|
| TWIN | 54,521 % |
| Ridge sans filtre | 52,324 % |
| Familiarité réelle Q80 | 52,841 % |
| Témoins appariés min / médiane / max | 51,960 / 53,007 / 53,833 % |

**19/32** témoins dépassent la familiarité réelle, **3** l'égalent. Le rayon permet de réduire les dommages en modulant le nombre d'interventions, mais aucune preuve qu'il choisisse les bons désaccords à budget identique. Ce témoin utilise des quotas rétrospectifs sur la fenêtre et n'est pas une stratégie déployable ; la distribution n'est pas une p-value. Aucun réglage de rayon, résultats par date privés, deux répliques des tirages exactes, réserve fermée.