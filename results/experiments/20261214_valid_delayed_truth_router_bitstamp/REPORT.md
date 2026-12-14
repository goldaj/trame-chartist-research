# VALID : changer d’expert après les retours connus, et non avant

Deux experts figés sur 349 jours de 2018 ; les retours admissibles commencent en 2019. Sur 730/730 jours couverts en 2020–21, TWIN fait 56.403 %. La clôture de la cible plus un jour doit être strictement passée avant de donner du crédit à une réponse. Le choix reste possible à chaque nouvelle origine, sans cycle forcé ; la fenêtre règne sur la mémoire, pas sur la fréquence de bascule.

| Bras | Bascule vers natif | 2020 | 2021 | 2020–21 | Borne gain vs TWIN |
|---|---:|---:|---:|---:|---:|
| guard3 | 32 | 53.921 % | 49.940 % | 51.986 % | -7.08 |
| guard5 | 29 | 54.717 % | 51.027 % | 52.915 % | -6.28 |
| guard12 | 26 | 55.513 % | 51.027 % | 53.317 % | -5.90 |
| guard_all | 0 | 55.513 % | 50.012 % | 52.939 % | -6.05 |
| leaky_at_close | 33 | 56.399 % | 52.126 % | 54.296 % | -4.97 |
| oracle | 35 | 59.967 % | 54.899 % | 57.561 % | -1.72 |
| crossed | 0 | 55.513 % | 50.012 % | 52.939 % | -6.05 |

**Exclure les deux témoins rétrospectifs :** malgré le nom technique `leaky_at_close`, le contrôle volontairement fautif injecte même le verdict courant dès l'origine de la prévision. Il ne représente pas une stratégie viable. `oracle` connaît la réponse et ne mesure qu’un plafond du menu. Les quatre règles `guard` seules utilisent des retours déjà clos. Aucun choix de règle après lecture 2021, aucune ouverture de réserve. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Agrégats](metrics.json).
