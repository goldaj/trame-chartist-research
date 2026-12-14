# H+1 : le nombre d’exécutions ne renforce pas le signal des mèches

| TRAIN → lot | Cas | CUT | Mèche × rang nombre | Mèche × rang volume | Nombre tourné de 6 h | Mèche moyenne |
|---|---:|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 8 760 | 56,819 % | 56,687 % | 56,684 % | 56,774 % | 56,856 % |
| 2017–19 → 2021 | 8 759 | 53,813 % | 53,256 % | 53,504 % | 53,720 % | 53,719 % |
| 2020 → 2021 | 8 759 | 53,813 % | 53,713 % | 53,765 % | 53,484 % | 53,347 % |

En 2021, TRAIN long, associer la mèche au nombre d'exécutions plutôt qu’au volume ajoute davantage d'erreurs : **93 réparations pour 142 dégâts**, contre **94/121**. Déplacer les mêmes rangs dans la fenêtre fait même moins de dégâts (53/61). La rotation n'est pas une permutation exhaustive. Aucune borne basse appariée (mois, 4 096 tirages) n’est positive ; les scores incluent les origines sans données Kraken complètes avec repli CUT. Conclusion limitée à cette grammaire des mèches, sans preuve sur d’autres usages de l’activité. Réserve fermée.

Rejouer `python check.py <archive Kraken XBT/USD H1 pré-2022> <sorties gelées CUT>`. Les deux empreintes et le contrôle de clôture UTC sont dans le code.