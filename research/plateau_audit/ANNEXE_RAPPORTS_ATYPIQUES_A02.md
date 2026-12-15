# Complément A02 · Huit notes de calendrier de carnet hors REPORT.md

Même gel `9a36794b858a3a8cb605e88c2f3aa98447f4b132`. Deux calendriers disjoints préfixés, deux journées (2020 et 2021) par note et 40 fenêtres appariées par note, sans aucune cible BTC. Les notes établissent la présence et les conventions d’entrée, pas la performance de prévision. 
 
| Note | Réception, couverture et robustesse | Témoins appariés |
|---|---|---|
| [Janvier, première grille](../../results/experiments/20261211_h1_quote_calendar_expansion_pilot/JANUARY.md) | 39/40 signes robustes au temps absent, 90,80 % couverture minimale ; 191 vs 1 294 messages médians par fenêtre en 2020/21. | 5 min vs 3 h : 8/40, tous en 2020 ; durée vs messages 3. |
| [Avril, première grille](../../results/experiments/20261211_h1_quote_calendar_expansion_pilot/APRIL.md) | 40/40 robustes, couverture minimale 98,61 %. P99 réception moins marché 2,45 s vs 0,325 s entre avril 2020/21. | Fraîcheur : 24/40 ; pondération : 3/40 toutes en 2020. |
| [Juillet, première grille](../../results/experiments/20261211_h1_quote_calendar_expansion_pilot/JULY.md) | 40/40 robustes malgré couverture minimale 92,84 %. Deux relectures concordantes. | Fraîcheur 16/40 ; pondération 4/40. |
| [Octobre, première grille](../../results/experiments/20261211_h1_quote_calendar_expansion_pilot/OCTOBER.md) | 40/40 robustes et couverture fraîche min. 99,44 %, mais 14 minutes sans mise à jour le 1er oct. 2021 sur la journée entière. Pas d’imputation. | Fraîcheur 14/40 ; pondération 1/40. Terminaison : 8 dates, 160 fenêtres avant seuil, 80 max MONITOR. |
| [Février, seconde grille](../../results/experiments/20261211_h1_quote_distinct_dates_second_calendar/FEBRUARY.md) | 40/40 robustes, couverture fraîche min. 97,35 % ; hors du pilote initial. | Fraîcheur 16/40 ; pondération 4/40. |
| [Mai, seconde grille](../../results/experiments/20261211_h1_quote_distinct_dates_second_calendar/MAY.md) | 40/40 robustes, couverture min. 98,95 % ; réception p99 2,62 s vs 0,324 s selon l’année, garde inchangée. | Fraîcheur 23/40 ; pondération 2/40. |
| [Août, seconde grille](../../results/experiments/20261211_h1_quote_distinct_dates_second_calendar/AUGUST.md) | 40/40 robustes, couverture min. 99,81 % ; aucun recul d'horloge de réception, p99 2,394 s vs 0,321 s. | Fraîcheur 16/40 ; pondération 2/40. |
| [Décembre, seconde grille](../../results/experiments/20261211_h1_quote_distinct_dates_second_calendar/DECEMBER.md) | 40/40 robustes, couverture min. 100 % à expiration 30 s. Reprise d’un même fichier 2020 après délai ; deux sorties identiques. | Fraîcheur 17/40 ; pondération 3/40 ; seconde grille 8/8 dates qualifiées. |

**Lecture transversale.** Le témoin à trois heures contredit le signe frais **62/160** puis **72/160** fois, sans revendication d’indépendance intra-journée. La durée et le comptage de messages diffèrent **11/160** dans chaque grille. La conformité d’un signe sur une fenêtre d’entrée n’est pas sa précision ou sa valeur marginale à l’origine suivante. Le nombre d’expériences temporelles distinctes reste **16 dates** au total, avec dépendance possible entre dates par mode de sélection préfixé. La suite exige calendrier d’évaluation verrouillé et benchmark synchronisé ; ne pas agréger ces contrôles comme du score.

Complément précédent : [deux rapports imbriqués et une note de méthode](ANNEXE_RAPPORTS_ATYPIQUES_A01.md). Quatre et quatre notes lues entièrement, **hors dénominateur** des 4 163 REPORT.md.
