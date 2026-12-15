# D1 — le vote 8/12 ne se transfère pas aux origines 2017–2019

Même règle que le pilote 2020/21, aucun seuil ajusté. Sur **1 095 origines**, dont 1 093 fenêtres qualifiées, le vote fait **52,25 % contre 53,18 %** pour TWIN (41 corrections, 51 préjudices). Différence −0,93 point, IC95 % par mois **[−2,67 ; +0,77]** ; Brier 0,24936 contre 0,24863 (plus mauvais). La rotation fait 51,33 % et le contraste des sommes 51,10 % : battre ces contrôles ne suffit pas à battre TWIN.

| Origines | Vote | TWIN | Écart |
|---|---:|---:|---:|
| 2017 | 53,08 % | 55,28 % | −2,20 pt |
| 2018 | 50,95 % | 50,10 % | +0,85 pt |
| 2019 | 51,32 % | 52,22 % | −0,90 pt |

Le témoin redistribuant les bascules à fréquence égale par mois et signe TWIN fait au moins aussi bien que le vote dans **63,71 %** des cas combinés (73,57 % avec ouvré/week-end). Aucun des trois résultats annuels de ce diagnostic ne s’approche du 3,42 % conditionnel de 2021. La sélection des dates en 2021 est donc un effet local non reproduit sur les origines antérieures testées. Ne pas retoucher 8/12, ne pas promouvoir comme correcteur. Les scores TWIN ici décrivent ce lot historique, pas le score global de référence. Noter que la dernière cible suit naturellement son origine de fin 2019 jusqu’au 1ᵉʳ janvier 2020, sans chevaucher les origines 2020/21 du pilote. Réserve fermée.

[Protocole](PROTOCOL.md), [chiffres](metrics.json), [lecteur H1](../20261215_h1_cross_venue_close_shape/check.py), [règle D1](../20261215_d1_paired_halfday_dominance/check.py), [témoin conditionnel](../20261215_valid_d1_duel_activation_null/check.py). Rejeu : `python check.py <cache> <sorties TWIN> <check.py H1> <check.py D1> <check.py VALID>`. Garde calendrier passée, aucune donnée individuelle publiée.
