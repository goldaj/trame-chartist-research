# H1-434 · SESSIONDICT : ancre stable, pas de progrès directionnel

Le dictionnaire de phrases nouvelles est identique au fil de la session : une heure ajoutée ne modifie ni les seuils calculés avant le début ni les émissions déjà fermées. À minuit, on termine la lecture du jour qui vient de se clore ; à la première heure du jour suivant, on commence son dictionnaire vide. Contrairement à la fenêtre roulante qui recalcule son découpage à chaque heure, ce mécanisme définit de vraies émissions stables à l’intérieur d’une session.

| Bras (43 800 origines) | Direction équilibrée | Brier ↓ |
|---|---:|---:|
| CUT | 55,714 % | 0,245642 |
| Marges et âge seuls | 55,741 % | 0,245620 |
| Ancre minuit, blocs de 3 | 55,717 % | 0,245620 |
| LZ78 roulant sur 24 h | 55,710 % | 0,245599 |
| LZ78 ancré à 12 h UTC | 55,656 % | 0,245601 |
| LZ78 ancré à minuit | 55,704 % | 0,245620 |

Le vrai découpage produit **7,14 phrases** en moyenne sur un préfixe de **12,5 heures** et garde un suffixe ouvert dans 21 019 des 43 056 origines ajustables. Il change 457 décisions contre CUT ; écart **−0,011 point**, IC [−0,119 ; +0,096] point. Ni le point favorable des marges ni la légère différence avec midi ne justifient un nouveau réglage d’ancre. Le test compare la direction, pas le prochain token ni le coût de transmission.

[Code](../../../research/token_grammar/sessiondict_h1.py), [protocole](PROTOCOL.md), [agrégats](metrics.json). Fixtures : passage de session, préfixes immuables et contrôle futur ; deux répliques identiques octet pour octet. Réserve fermée.