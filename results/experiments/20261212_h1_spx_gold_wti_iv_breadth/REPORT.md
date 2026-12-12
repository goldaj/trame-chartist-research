# H+1 : la majorité de volatilité implicite ne relève pas CUT

[Protocole avant score](PROTOCOL.md) · [Code](check.py) · [Qualification Cboe](../20261212_world_spx_gold_wti_iv_breadth/REPORT.md). Bloc VIX (S&P 500), GVZ (ETF or GLD), OVX (ETF USO/WTI, pas Brent). **387 dates** d'ajustement et **585 dates** de suivi, soit **14 036 origines** appariées. La cible a été vérifiée sur les clôtures Bitstamp. Le bloc disparaît après 24 h à défaut de nouvelle publication.

| Bras | Précision équilibrée | Brier | Corrigées / ajoutées |
|---|---:|---:|---:|
| CUT | **55,947 %** | 0,245097 | – |
| Calibration seule | 55,747 % | 0,245185 | 384 / 393 |
| VIX seul | 55,527 % | 0,245163 | 437 / 483 |
| Majorité fraîche | 55,720 % | 0,245176 | 471 / 490 |
| Majorité retardée | 55,813 % | 0,245090 | 382 / 384 |

IC apparié mensuel de la majorité fraîche contre CUT **[−0,594 ; +0,161] point** ; contre VIX seul **[−0,046 ; +0,432]**. L'ajout d'autres marchés ne bat ni CUT ni son propre témoin retardé sur ce lot. Ce test n'exclut pas d'autres fonctions de la volatilité, et ne justifie aucun sous-groupe. Aucune réserve utilisée, données source et sorties par cas gardées hors de la publication.

Rejeu : `PYTHONPATH=. python results/experiments/20261212_h1_spx_gold_wti_iv_breadth/check.py PRÉFIXE_CBOE`.