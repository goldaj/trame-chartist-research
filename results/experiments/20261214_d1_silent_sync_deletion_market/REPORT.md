# J+1 · Exiger un état commun après suppression fait moins bien que TWIN

Sur les **365 jours 2021**, le certificat fort ferme **99** fenêtres et le faible **112**, contre **214** nominales et **197** après attente simple. Le fort diffère du délai sur **129** jours : 98 absences et 31 fermetures tardives. Les écarts couvrent **54 erreurs TWIN**, assez pour un oracle à 70,474 %, mais celui-ci connaît la cible et ne mesure aucune capacité prédictive.

| Variante | Équilibrée | Brier | Réparées / ajoutées |
|---|---:|---:|---:|
| TWIN | 55,698 % | 0,249911 | — |
| Nominal | 54,909 % | 0,249678 | 20 / 23 |
| Attente mécanique | 54,347 % | 0,249553 | 17 / 22 |
| Certificat faible | 54,601 % | 0,250357 | 11 / 15 |
| Certificat fort | 54,066 % | 0,250603 | 10 / 16 |

Le fort est sous TWIN de **1,631 point**, avec un intervalle descriptif **[−4,651 ; +1,667] points** sur mois UTC. Il ne bat ni la référence ni l'attente simple ; le faible n'est pas retenu non plus. Le résultat ne généralise pas à une archive réellement coupée : le pilote garde l'horloge et simule l'omission dans des fenêtres complètes. H+1 n'avait gagné qu'une décision nette et sans confirmation.

Bande et pente issues des mêmes 364 cibles TRAIN 2020, causalité UTC vérifiée, paramètres inchangés. Aucun accès à la réserve ni export de données par cas. [Protocole](PROTOCOL.md) · [Code](replay.py) · [Mesures](metrics.json).
