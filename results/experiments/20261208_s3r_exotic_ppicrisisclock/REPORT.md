# H1-619 PPICRISISCLOCK — PPI et production avant et pendant le choc

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/ppicrisisclock_h1.py) · [Corpus industriel 2020](../../../research/token_grammar/industrycrisis_h1.py)

Six communiqués BLS originaux vérifiés, chacun à 8 h 30 ET, et appariés par mois de référence à la production Fed, imprimée à 9 h 15 ET. **Ne pas joindre les séries sur ce mois comme date de disponibilité** : la première heure entière après une marge de 60 minutes diffère de −119 h à +145 h (G.17 moins PPI). G.17 précède le PPI pour le mois de janvier ; le PPI précède les cinq autres. Aucun même jour UTC. Éditions en heure d'hiver jusqu'en février, d'été à partir de mars.

| Mois de référence | PPI, % mensuel | Production industrielle, % mensuel | Décalage H1 G.17 − PPI |
|---|---:|---:|---:|
| 2019-12 | [0.1](https://www.bls.gov/news.release/archives/ppi_01152020.htm) | [-0.3](https://www.federalreserve.gov/releases/g17/20200117/g17.pdf#page=1) | 49 h |
| 2020-01 | [0.5](https://www.bls.gov/news.release/archives/ppi_02192020.htm) | [-0.3](https://www.federalreserve.gov/releases/g17/20200214/g17.pdf#page=1) | -119 h |
| 2020-02 | [-0.6](https://www.bls.gov/news.release/archives/ppi_03122020.htm) | [0.6](https://www.federalreserve.gov/releases/g17/20200317/g17.pdf#page=1) | 121 h |
| 2020-03 | [-0.2](https://www.bls.gov/news.release/archives/ppi_04092020.htm) | [-5.4](https://www.federalreserve.gov/releases/g17/20200415/g17.pdf#page=1) | 145 h |
| 2020-04 | [-1.3](https://www.bls.gov/news.release/archives/ppi_05132020.htm) | [-11.2](https://www.federalreserve.gov/releases/g17/20200515/g17.pdf#page=1) | 49 h |
| 2020-05 | [0.4](https://www.bls.gov/news.release/archives/ppi_06112020.htm) | [1.4](https://www.federalreserve.gov/releases/g17/20200616/g17.pdf#page=1) | 121 h |

**Trois signes opposés puis trois signes concordants.** Ce n'est pas une preuve de régime : trois mois par groupe, un même épisode. Dans le [communiqué du 19 février](https://www.bls.gov/news.release/archives/ppi_02192020.htm), le BLS publie des facteurs saisonniers recalculés, et indique +0,2 % pour décembre contre +0,1 % dans la [première édition](https://www.bls.gov/news.release/archives/ppi_01152020.htm). Le replay garde la première valeur au premier instant et ne réinjecte rien dans le passé.

Deux résultats agrégés identiques octet pour octet ; aucun calcul de score BTC, réserve fermée.
