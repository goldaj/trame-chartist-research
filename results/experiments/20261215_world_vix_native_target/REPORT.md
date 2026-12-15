# WORLD · Le VIX comme cible autonome : la coupe adaptative ne dépasse pas le modèle simple

[Indice VIX, clôture Cboe diffusée via FRED](https://fred.stlouisfed.org/series/VIXCLS), prévision de la prochaine clôture observée, distincte d'un futur VIX ou d'un BTC. 253 séances 2020 et 252 en 2021 ; une et deux clôtures sans mouvement respectivement, classées non-hausses selon la cible stricte. Pas d'interpolation. La publication première de FRED n’est pas assimilée à la clôture Cboe ; la latence historique de diffusion n’est pas établie.

| Test | Logistique simple | Coupe par budget de mouvement | Grille appariée | Signe opposé au dernier jour |
| --- | ---: | ---: | ---: | ---: |
| 2020 | 56,072 % | 54,508 % | 56,915 % | 54,124 % |
| 2021 | 55,357 % | 54,554 % | 54,196 % | 52,143 % |

La coupe modifie les descripteurs sur 166/253 puis 153/252 fenêtres, mais les écarts à son témoin régulier ne se distinguent pas de zéro (IC95 [−5,040 ; +0,163] et [−2,338 ; +3,069] points). Face au modèle simple, elle répare 6 et 10 décisions et dégrade 11 et 13. Ce test n’établit aucun effet de transfert sur BTC ni résultat en conditions réelles. Historique pré-2022, aucune redistribution. Rejouer `python check.py <cache pre-2022 épinglé>` avec un fil CPU.