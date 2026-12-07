# H1-260 TRUSTCLOCK — créations GBTC et date de disponibilité

[Protocole](../../../research/s3r_exotic/PROTOCOL_260_TRUSTCLOCK.md) · [Fixture JS reproductible](../../../research/s3r_exotic/trustclock_h1_260.cjs) · [Données de la fixture avec sources](sources.json)

Qualification de trois déclarations originales du CIK 0001588489. La mesure est le nombre de parts créées rapporté aux parts immédiatement avant création (final − créé). Les deuxième et troisième stocks précédents reconstitués correspondent exactement aux stocks déclarés dans le document précédent de cet échantillon.

| Période du 8-K | Acceptation EDGAR en UTC | Créations / stock précédent | Premier minuit UTC avec délai conventionnel de 24 h |
|---|---|---:|---|
| [2021-01-15](https://www.sec.gov/Archives/edgar/data/1588489/000156459021001769/gbtc-8k_20210115.htm) | [2021-01-21 21:00:37](https://www.sec.gov/Archives/edgar/data/1588489/000156459021001769/0001564590-21-001769-index.htm) | 5,80 % | 2021-01-23 00:00 |
| [2021-01-27](https://www.sec.gov/Archives/edgar/data/1588489/000156459021003597/gbtc-8k_20210127.htm) | [2021-02-01 21:37:59](https://www.sec.gov/Archives/edgar/data/1588489/000156459021003597/0001564590-21-003597-index.htm) | 1,21 % | 2021-02-03 00:00 |
| [2021-02-18](https://www.sec.gov/Archives/edgar/data/1588489/000156459021007545/gbtc-8k_20210218.htm) | [2021-02-23 21:00:23](https://www.sec.gov/Archives/edgar/data/1588489/000156459021007545/0001564590-21-007545-index.htm) | 1,14 % | 2021-02-25 00:00 |

L'acceptation a lieu cinq à six jours après la date de période, qui n'est pas une date de disponibilité. La [SEC distingue publication et acceptation](https://www.sec.gov/about/webmaster-frequently-asked-questions) : le décalage n'est pas garanti. Le délai de 24 h est une convention conservatrice de test et pas une preuve de l'instant historique de diffusion. Mesure : création de parts via apport de BTC par l'intermédiaire autorisé, pas quantité d'achats spot (voir [politique comptable dans le 10-Q GBTC](https://www.sec.gov/Archives/edgar/data/1588489/000156459021041930/gbtc-10q_20210630.htm)).

Aucune direction BTC testée, trois lignes insuffisantes pour une séparation chronologique. La liste JSON des dépôts n'était pas accessible via la recherche Web lors du contrôle ; ne pas assimiler ces trois exemples au total. Suite : inventorier les Item 3.02 originaux et leurs amendements, tester les dates avec preuve de version, puis, si la couverture est suffisante, confronter le volume proportionnel à un témoin présence seule, un volume permuté et un délai d'un jour en plus, sans ouvrir de réserves. Les pages officielles ont été lues, les chiffres et timestamps recopiés dans la fixture puis contrôlés et rejoués deux fois avec sortie identique.
