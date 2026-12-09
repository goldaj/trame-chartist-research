# D1-772 · BONDNOTCH

Sur **1 481 changements** de courbe des taux US 2016–2021, 289 (19,5 %) présentent trois déformations successives de signes alternés après retrait du niveau et de la pente. **Aucune** ne passe le test prévu où les trois écarts dépassent 2 points de base. Si les niveaux sont arrondis au centième de point de pourcentage, cette borne conservatrice demande que chaque signe résiste à tout arrondi admissible, y compris dans les deux points d’ancrage. Ce n’est pas une preuve que les 289 mots soient tous du bruit ; cette variante ne permet simplement pas de l’exclure. Inverser les maturités centrales avant retrait de la pente ne change aucune absence de mot robuste.

Les six snapshots XML correspondent à leurs empreintes. Le test s’arrête au 3 décembre 2021 avant le changement d'interpolation décrit par le [Trésor américain](https://home.treasury.gov/policy-issues/financing-the-government/interest-rate-statistics/treasury-yield-curve-methodology). Les XML finaux ne prouvent pas la première édition observée. Ne pas aligner sur l'heure des cotations d'entrée ni ouvrir un backtest de cette variante à support robuste nul. Un mot plus simple ou calculé à partir d'une source indépendante serait une autre hypothèse, à geler séparément.

[Protocole préalable](PROTOCOL.md) · [Agrégats](metrics.json) · [Code](../../../research/token_grammar/bondnotch_d1_772.py). Deux relectures identiques. Aucun prix ou label BTC chargé, aucun score de direction, aucun ajout au registre des grammaires testées. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD python research/token_grammar/bondnotch_d1_772.py treasury_sources local_bondnotch.json
```
