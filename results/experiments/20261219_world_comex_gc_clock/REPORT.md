# Règlement de l’or COMEX : 13 h 30 New York ne prouve pas une diffusion

[Protocole](PROTOCOL.md). L’[annexe Gold du dépôt CME 17-358](https://www.cmegroup.com/market-regulation/rule-filings/2017/09/17-358_1.pdf) fixe, à partir du 23 octobre 2017, une fenêtre standard **13:29–13:30 ET** pour le mois actif GC ; la procédure utilise le VWAP des transactions si elles sont présentes. Cette fenêtre n’est pas un horodatage de publication. La [FAQ de diffusion CME](https://www.cmegroup.com/articles/faqs/access-to-cme-group-settlement-data-faq.html) distingue aussi canaux de première diffusion et site web, sans établir le moment du premier accès pour les dates retenues.

| Exemple 2021 | Fin théorique de calcul UTC | Première origine H+1 strictement après la fin | Origines du jour avant la fin qu’une jointure à minuit anticiperait |
|---|---|---|---:|
| 12 janvier | 18:30 | 19:00 | 19 |
| 13 juillet | 17:30 | 18:00 | 18 |

Rejeu : pour chaque jour, convertir 13:30 avec la zone IANA America/New_York, compter les heures UTC entières depuis minuit strictement antérieures à la fin. Réalisé avec `Intl.DateTimeFormat`. Ces dates ne sont pas un contrôle de disponibilité ni de continuité du règlement. Le résultat GC d’un contrat à terme n’est ni le benchmark de l’or physique LBMA ni le cours de la part GLD. Sans archive de premier reçu et sans confirmation des versions, ne pas admettre la série en prévision. Aucun prix, aucun score ou accès à la réserve.
