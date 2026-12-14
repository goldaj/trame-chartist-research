# H+1 · La robustesse à une lettre manquante change les frontières, pas le verdict

Sur les **8 760 heures de 2021**, le certificat fort à une suppression ferme **2 584** fenêtres contre 5 226 nominales, 4 566 avec attente mécanique et 2 763 pour le certificat faible. Dans **2 543** heures, le fort ferme plus tard ou pas du tout face à l'attente simple ; **1 982** de ces heures restent ouvertes. Les différences touchent **1 158 erreurs CUT** (plafond oracle **67,035 %**, non prédictif).

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| CUT | 53,807 % | 0,24822047 | — |
| Nominale | 53,580 % | 0,24837516 | 65 / 85 |
| Attente mécanique | 53,649 % | 0,24833853 | 50 / 64 |
| Certificat faible | 53,751 % | 0,24825691 | 12 / 17 |
| Certificat fort | 53,818 % | 0,24823524 | 8 / 7 |

L’écart fort contre CUT est **+0,011 point**, une décision nette sur tout le lot, avec Brier un peu plus mauvais. Intervalle exploratoire par jours UTC **[−0,079 ; +0,091] point**. Ce n'est pas une amélioration établie, malgré le changement de frontière et le grand oracle. Sensibilité structurelle distincte d'un diagnostic de flux : aucune lettre authentifiée n'a été remplacée ou imputée.

Pente ajustée seulement sur 8 758 origines 2020, connaissance des onze closes au moment de la décision, aucun ajustement sur 2021 ni prix publié par date, réserve intacte. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
