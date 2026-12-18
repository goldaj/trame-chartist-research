# BTC 2021 : capacité maximale de l’union CPI, emploi et FOMC

**Diagnostic avec les réponses, pas une prévision.** Les trois familles ont 32 dates nominales distinctes et leurs fenêtres ne se recouvrent pas sur ces données. Mêmes origines de départ et références que le [test CPI seul](../20261218_cpi_causal_event_edit_capacity/REPORT.md), sans données macro de valeur ni réserve. Le protocole est gelé au commit `46f7b963765ce88e1c483ba2e404dc372c818fc2`.

| Cas | Origines activables | Erreurs de référence réparables | Balanced accuracy de référence → plafond |
|---|---:|---:|---:|
| H+1, 6 heures | 192 | 89 | 53,81 % → 54,83 % |
| H+1, 24 heures | 768 | 354 | 53,81 % → 57,85 % |
| J+1, 1 jour | 32 | 16 | 55,84 % → 60,24 % |

**À J+1, atteindre 60 % dans ce masque exigerait de corriger les 16 erreurs sans introduire d’erreur.** Perdre même la correction la moins pondérée réduit le plafond à 59,97 %. L’emploi apporte sept erreurs réparables, CPI six et FOMC trois. Déplacer toutes les dates d’une semaine donne 59,14 % vers le passé et 58,84 % vers le futur : deux témoins descriptifs, pas une preuve de pouvoir prédictif.

**À H+1, même l’oracle n’atteint pas 60 %.** Reporter le début du masque FOMC d’une heure donne 57,86 % à 24 heures, pratiquement identique. Les témoins ±7 jours donnent 57,88 % et 58,15 %. Avec seulement des fenêtres événementielles, une éventuelle recherche J+1 a donc une marge infime ; privilégier des signaux complémentaires hors annonce au lieu de retoucher les fenêtres. La disponibilité réelle des communiqués n’est pas établie.

Reproduction : `python run.py HOUR_BANK.npz DAY_BANK.npz` avec les banques privées de référence. Tous les résultats publics sont agrégés.
