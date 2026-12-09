# H1-864 · TRIANGLEECHO

Le token s’ouvre quand la différence entre le dernier prix ETH/USDT direct et la combinaison ETH/BTC × BTC/USDT dépasse 1 point de base, puis ferme quand elle revient près de zéro. **3 505 fermetures sur 7 952 heures** de 2021 à support commun. Le candidat obtient **53,608 %**, contre **53,722 % pour CUT** sur ces mêmes heures (−0,113 point, IC 95 % par blocs mois [−0,264 ; +0,063], 57 choix modifiés). Avec CUT intact ailleurs, **55,694 % contre 55,714 %**. Aucun gain établi.

| Même support | Fermetures | Direction équilibrée |
|---|---:|---:|
| Retour dans la bande étroite | 3 505 | 53,608 % |
| Saut direct de signe | 3 048 | 53,671 % |
| Jambe ETH/BTC retardée d'une heure | 164 | 53,684 % |
| Punctuation à l'ouverture | 7 169 | 53,721 % |
| CUT | — | 53,722 % |

2020 : 8 662 heures TRAIN, 3 755 fermetures candidates. Sources : archives Binance spot, 11 mois ETHUSDT ajoutés en 2021 (463 997 octets pour les ZIP, toutes empreintes vérifiées), juillet non obtenu lors de ce passage et non imputé. Sept lignes rejetées par instrument sur le périmètre, avant jointure. L’écart compare des derniers prix pouvant provenir de transactions non simultanées : aucune mesure de profit d'arbitrage ni de prix exécutable. Cible inchangée, BTC/USD Bitstamp.

[Protocole préalable](PROTOCOL.md) · [Agrégats et empreintes](metrics.json) · [Code](../../../research/token_grammar/triangleecho_h1_864.py). Deux sorties identiques (agrégats et prédictions privées). Sources vérifiées sous crossvenue02, ethphase_sources, exotic798/source et triangle864_sources ; ne charger aucune source hors 2020–21. Réserve 2022–26 fermée.
```sh
PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/triangleecho_h1_864.py local_triangleecho
```
