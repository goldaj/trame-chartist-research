# H1 — L’imbrication exacte préserve la forme, sans bénéfice directionnel démontré

| Décodage (8 760 heures par année) | 2020 direction | 2021 direction |
|---|---:|---:|
| CUT local | **56,830 %** | 53,807 % |
| Signes et solde, sans âge | 56,398 % | 53,958 % |
| Fusion exacte de l’âge LIFO | 56,328 % | 53,861 % |
| Fusion simplifiée, coupure centrale | 56,333 % | **54,078 %** |
| Fusion simplifiée, coupure choisie après quatre alternances | 56,432 % | 53,725 % |

La fusion exacte reproduit les survivants et le score du traitement non découpé, que la coupure soit fixe ou dynamique. La fusion simplifiée centrale perd une identité sur **2 659 / 2 660** heures selon l'année, et change le token d'âge sur **2 212 / 2 203**. La dynamique perd une identité sur **2 601 / 2 530**, et change le token sur **1 719 / 1 667**. L'avantage ponctuel du découpage fixe en 2021 (+0,271 point contre CUT) n’est pas reproduit en 2020 ; son intervalle par mois inclut zéro et le Brier est plus mauvais les deux années. Aucune évidence que préserver ou perdre ces identités aide la direction.

Toutes les fenêtres finissent avant l’origine et toutes les mises à jour utilisent une vérité déjà clôturée. Même fréquence et même apprentissage, réserve fermée. [Protocole](PROTOCOL.md) · [Code](check.py) · [Résultats](results.json) · [Preuve de composition](../20261216_gram_lifo_composition_crossings/REPORT.md).
