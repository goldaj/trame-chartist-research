# VALID — Les minutes actives n’ont pas d’apport unique robuste après contrôle du calendrier
Chacun des témoins choisit les mêmes 144 minutes du jour présent, mais d’après le masque d’activité d’il y a sept ou vingt-huit jours. Le nombre de minutes et l’heure de chaque index sont conservés sans consulter les volumes du jour dans le témoin. Les bras sont comparés sur les mêmes journées.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | **56,652 %** | **55,698 %** |
| Minutes les plus actives du jour | 56,540 % | 50,949 % |
| Masque d’il y a 7 jours | 56,303 % | 53,010 % |
| Masque d’il y a 28 jours | 54,216 % | 52,086 % |

Les minutes vraiment actives seules permettent **7 et 4 corrections uniques** sur 16 et 14 désaccords, soit un apport rétrospectif de +2,001 et +1,110 points si l’on connaît les réponses. Les calendriers placebo appariés dépassent ou égalent cet apport dans **46,9 % et 96,8 %** des tirages. Le modèle réel n’en tire pas de gain ; il n’y a pas lieu de lui attribuer un signal spécifique aux minutes de grand volume sur ces lots.

Précontrôle UTC, empreintes et mutation vérifiés ; 680 jours initiaux après appariement. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json) · [Parent J+1](../20261216_d1_active_minute_sign_vote/REPORT.md). Réserve fermée.
