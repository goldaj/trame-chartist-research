# VALID · Le flux d'une autre place ne trouve pas les bonnes bascules H+1

Le [menu CENSOR à trois branches](../20261215_valid_h1_censor_menu_exact/REPORT.md) a été gelé séparément. Sur **8 759 heures** en 2021, 3 416 désaccords ont les deux bougies externes valides. En ne basculant que dans des configurations favorables en 2020, **le signe du flux agressif de Binance corrige 177 erreurs et en crée 202**. La précision équilibrée baisse de 0,268 point par rapport à CUT (IC95 % par semaines −0,678 à +0,118). Le Brier se dégrade légèrement.

| Bras sur mêmes origines | Précision équilibrée |
|---|---:|
| CUT | **53,81 %** |
| Table de désaccords, sans prix ni flux externe | 53,50 % |
| Table enrichie par le flux | 53,55 % |
| Flux retardé d'une heure de plus | 53,50 % |
| Prix de la même bougie externe | 53,16 % |

Le flux fait un peu mieux que les trois autres tables, mais ne bat pas CUT. Le **plafond rétrospectif de 72,51 %** montre que les variantes peuvent corriger davantage d'erreurs si un autre arbitre identifie les bonnes heures ; ce n'est pas le score d'un modèle. Le flux provient d'une venue distincte mais reste celui de BTC : ce n'est pas un facteur de marché indépendant au sens statistique.

Archivage d'origine Binance spot BTC/USDT, [format officiel](https://github.com/binance/binance-public-data#spot), SHA officiels vérifiés, sept lignes invalides exclues. Une heure de garde appliquée strictement et aucun comblement des trous. La mutation des cibles 2021 ne change aucune décision. Aucun accès à la réserve ni export par heure. Rejeu `python check.py <archives Binance> <CUT> <CENSOR>`. [Protocole](PROTOCOL.md) · [Métriques](metrics.json).