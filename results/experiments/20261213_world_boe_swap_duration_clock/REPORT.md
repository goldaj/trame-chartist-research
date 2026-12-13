# WORLD — Calendrier de swaps : 7 et 84 jours ne sont pas des constantes

Suite à la [qualification H.4.1](../20261213_world_h41_swap_maturity_vintage/REPORT.md), vérification d'un témoin de vieillissement à partir du calendrier publié par la Banque d’Angleterre. Dans l'avis du 16 mars, sur 11 opérations prévues de chaque famille, **2/11** « 7 jours » et **1/11** « 84 jours » ont une durée effective planifiée différente. Ces chiffres décrivent le calendrier publié, pas des adjudications constatées.

| Opération prévue | Famille | Règlement | Échéance | Durée selon les dates |
|---|---:|---|---|---:|
| 13 mai 2020 | 7 j | 14 mai | 22 mai | 8 j |
| 20 mai 2020 | 7 j | 22 mai | 28 mai | 6 j |
| 20 mai 2020 | 84 j | 22 mai | 13 août | 83 j |

Sur les deux opérations du 20 mai le règlement indiqué est deux jours calendaires après l’opération. Reconstituer l'échéance par `règlement + durée nominale` y décale le remboursement d'un jour. Pour l'âge relatif, garder le calendrier versionné, dates prévues et exécutées séparées ; comparer au témoin à durée nominale plutôt que l'utiliser comme source. Une opération non proposée, une adjudication à zéro et un résultat non disponible sont trois états différents.

**Horloge des montants.** L'avis annonce le début à 08h15 et les résultats vers 10h à Londres, éventuellement plus tard. Ce dernier horaire est une borne d'annonce prévue, pas un horodatage de réception ; la Fed de New York publie pour sa part les résultats de ses swaps sur une base hebdomadaire et inclut des essais opérationnels. Les adjudications locales et le stock consolidé Fed ont des périmètres différents : ne pas les additionner ni antidater les montants de la Fed. Après un changement annoncé de fréquence de la facilité (quotidien à trois fois par semaine puis hebdomadaire), comparer les montants avec un témoin d'opportunités, et non uniquement à l'âge du dernier versement.

Sources : [avis et tableaux du 16 mars](https://www.bankofengland.co.uk/markets/market-notices/2020/enhancements-to-the-provision-of-us-dollar-repo-operations-march-2020), [avis de juillet](https://www.bankofengland.co.uk/markets/market-notices/2020/changes-to-the-provision-of-us-dollar-repo-operations-from-july-2020), [avis de septembre](https://www.bankofengland.co.uk/markets/market-notices/2020/changes-to-the-provision-of-us-dollar-repo-operations-from-september-2020), [horloge et périmètre Fed NY](https://www.newyorkfed.org/markets/desk-operations/central-bank-liquidity-swap-operations). Aucun fit ni score.
