# BCE : la décision et ses détails n'ont pas la même heure
[Protocole](PROTOCOL.md). La [documentation de mesure des annonces BCE](https://www.ecb.europa.eu/pub/pdf/scpwps/ecb.wp2281~3303fd281b.en.pdf#page=8) sépare communiqué (13 h 45 selon l'horaire usuel d’alors) et début de conférence (14 h 30). Ne pas assimiler cet horaire usuel à un horodatage de livraison historique.

| Date | Communiqué : horaire usuel | Conférence : annonce du jour | Annexes distinctes |
|---|---|---|---|
| 12 mars 2020 | 13 h 45, soit 12 h 45 UTC à Francfort | 14 h 30, soit 13 h 30 UTC | non qualifiées par ce contrôle |
| 30 avril 2020 | 13 h 45 | 14 h 30 | 15 h 30 annoncé pour les conditions détaillées TLTRO III et PELTRO |

[Communiqué du 12 mars](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.mp200312~8d3aec3ff2.en.html) · [communiqué du 30 avril](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.mp200430~1eaa128265.fr.html) · [annexe PELTRO datée du 30 avril](https://www.ecb.europa.eu/press/pr/date/2020/html/ecb.pr200430_1~477f400e39.ga.html). Le premier texte donne l’existence des nouvelles opérations ; les détails des sept opérations PELTRO sont dans l’annexe. L’écart nominal est **45 minutes** du communiqué usuel à la conférence, puis **60 minutes** jusqu’aux communications techniques d’avril ; les créditer intégralement à l'heure usuelle du premier texte avancerait nominalement les détails de **1 h 45**.

Pour avril, `Europe/Berlin` donne **11 h 45 / 12 h 30 / 13 h 30 UTC** si les heures sont les heures locales de Francfort ; une lecture littérale de « CET » comme UTC+1 dans le communiqué anglais les placerait une heure plus tard. Le passage saisonnier a été vérifié sur timezone, pas corroboré par un horodatage historique supplémentaire pour chaque charge utile. Conserver cette incertitude et aucun signal H+1 dans la zone non qualifiée. Une date de réunion commune n'autorise ni un rattachement à minuit ni une diffusion simultanée. Aucun prix, score ou accès à des données réservées.
