# GBP/USD · Le petit gain journalier ne suffit pas à valider le transfert

[Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json). Bid M1 sur GBP/USD, entraînement 2020 et test 2021, chaîne inchangée depuis [XAU/USD](../20261214_world_xauusd_native_first/REPORT.md). L’ancre 16 h NY est conventionnelle ; ni fixing, ni prix exécutable. Aucune valeur UKMPD injectée.

| Cible (TRAIN / test) | Rendements seuls | + Retour strict | + Premier retour |
|---|---:|---:|---:|
| Heure suivante (4 089 / 1 989) | **48,861 %** | 48,557 % | 48,558 % |
| Séance suivante (221 / 237) | 49,402 % | **51,549 %** | 50,235 % |

À la séance, **+2,147 points** pour le strict, 24 réparations / 19 dommages, borne mensuelle basse **−2,747 points** et Brier légèrement dégradé (0,252324 vs 0,251707). Le point de départ est en dessous du repère constant à 50 %. L’heure ne gagne rien, et le nombre de fenêtres horaires strictes baisse de **51,36 %** du TRAIN au MONITOR, bien au-delà de la petite baisse du nombre de minutes. Ce dernier contraste ne démontre ni dérive du marché ni dégradation du fournisseur comme cause économique ; il décrit le support de la grammaire.

Prochaine validation : réplication avant 2020 sans changer horloge, fenêtres ou seuil, puis contrôle de période à taille égale. Ce n’est ni un test BTC ni une preuve de prévision reproductible. `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python check.py DOSSIER_DES_DEUX_ZIP`. Aucune réserve ni prix individuel.
