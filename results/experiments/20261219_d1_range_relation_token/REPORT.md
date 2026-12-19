# J+1 : la relation entre deux bougies ne se transporte pas
[Protocole](PROTOCOL.md) · [Code](run.py) · [Agrégats](aggregate.json). Entraînement unique sur 721 cibles 2015–16, puis rejeu strict sur 730 dates 2017–18 et 731 dates 2020–21. Toutes les cibles correspondent au label de clôture BTC/USD gelé ; aucune date de 2022 ni modification de seuil.

| Modèle | 2017–18 | 2020–21 |
|---|---:|---:|
| persistance | 49,35 % | 42,79 % |
| base | 50,87 % | 52,41 % |
| relation | 51,01 % | 51,09 % |
| retard | 50,86 % | 52,11 % |
| TWIN | non affirmé | 56,32 % |

La relation en temps voulu gagne **0,13 point** sur les formes séparées en 2017–18 (16 réparations, 14 dommages, borne −1,05), puis perd **1,32 point** en 2020–21 (17/25, borne −2,70), et ne bat plus son retard de sept jours. Le fait de battre la persistance ne suffit pas : la persistance seule chute à 42,79 % sur 2020–21 et les autres références sont meilleures. **Aucune promotion ni nouveau réglage d'emboîtement sur ces dates.**

Considérer côte à côte un contenu fort, un signal retardé de même dimension et une période de transport évite de retenir le faible gain initial. Deux sorties identiques (variables d'environnement BLAS/OMP/MKL à un fil) ; commande `python run.py DOSSIER_2015_16 DOSSIER_2017_19 DOSSIER_2020_21 BANQUE_J1_GELÉE.npz` et six fixtures géométriques passent. Aucun score n'est une confirmation indépendante de 60 %.
