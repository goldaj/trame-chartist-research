# H1 — distinguer la pause préserve la syntaxe, pas le score

Sur **8 757 heures** 2021, à embargo t−1h, comparer à **CUT 53,814 %** sur ces mêmes heures (55,714 % sur la référence globale). Le signe est celui des deux dernières variations du motif, sans ajustement.

| Règle avec repli CUT | Précision sur le lot | Réparations / dommages |
|---|---:|---:|
| Plateau actif, masque propre (175 heures) | 53,710 % | 45 / 54 |
| Pause traitée comme plateau, masque propre (420 heures) | 53,699 % | 108 / 118 |
| Plateau actif, masque commun (168 heures) | 53,687 % | 42 / 53 |
| Pause traitée comme plateau, masque commun | 53,664 % | 42 / 55 |

À mêmes heures, écart typé moins témoin **+0,023 point**, IC95 par jour [0 ; +0,058], mais aucun des deux ne bat CUT. Les 252 événements « naïf seulement » font **66 réparations contre 63 dommages**, effet incertain (+0,035 point ; IC [−0,194 ; +0,271]) : une frontière artificielle n'est pas nécessairement le signe d'une erreur de prévision, elle indique une différence de représentation. Même si toutes les erreurs de l'union des 427 heures étaient parfaitement reconnues, plafond global **56,176 %**. Aucune raison de retoucher cette polarité sur les mêmes cas.

Reproduction : `python h1_typed_neutral_common_and_native.py` depuis la racine des sorties gelées, CSV 2021 et CUT avec empreintes vérifiées. Données individuelles non publiées, aucune réserve.
