# WORLD — Une part GLD, sa valeur liquidative et un fixing d'or ne sont pas trois sources indépendantes

Audit documentaire ciblé sur le prochain témoin du [panel or/taux](../20261212_d1_gold_inflation_compensation/REPORT.md), sans téléchargement d'archive mixte.

| Série | Mesure et horloge | Admissibilité |
|---|---|---|
| LBMA PM propre | Enchère à 15 h Londres, hors week-ends et fériés ; l'heure de départ de l'enchère n'est pas celle de diffusion. [LBMA](https://www.lbma.org.uk/prices-and-data/lbma-precious-metal-prices) | Historique tabulé via portail sous conditions ; pas d'aspiration de tables ni de contournement. |
| XUDLGPD Banque d'Angleterre | Historique du benchmark jusqu'à mai 2017, pas de série pour l'évaluation 2021. [Méthode](https://www.bankofengland.co.uk/statistics/details/further-details-about-gold-prices-against-us%24-data) | Éventuel témoin antérieur et sous conditions ; ne pas raccorder silencieusement. |
| GLD NAV | Évaluation comptable des avoirs par part, déduction des passifs/frais. L'[émetteur 2021](https://www.sec.gov/Archives/edgar/data/1222333/000119312521340496/d121499d10k.htm) spécifie le PM si disponible avant midi New York, sinon dernier fixing AM ou PM, voire autre base. | Ne pas compter comme confirmation indépendante de LBMA ni supposer que la date du NAV donne la date de sa composante or. |
| GLD clôture de la part | Marché NYSE Arca, avec le calendrier et les séances abrégées ; l'[émetteur sépare ces colonnes](https://www.spdrgoldshares.com/usa/gld/). | Meilleur candidat **hors crypto** à qualifier, en données de prix de marché USD, distinct de NAV et de cours de l'once ; besoin d'historique borné et droits vérifiés. |
| PAXG/USDT | Cotation tokenisée continue, avec une autre monnaie. | Garder comme témoin de proximité sans l'appeler cours physique. |

Test discriminant à préparer si historique de parts autorisé : à dates communes, mesurer la fraîcheur de GLD à son heure réelle, comparer le GLD frais à la même série retardée, au NAV (s'il est disponible et admissible) et au PAXG sans les fusionner. Exploiter les décalages de jours fériés Londres/New York comme contrôle d'âge, pas comme labels ou preuve de profit. Les publications trimestrielles SEC n'établissent pas les clôtures quotidiennes. L'archive publique de l'émetteur telle que présentée n'a pas été ouverte pour éviter de mêler la réserve ; aucun prix ou score n'est annoncé.
