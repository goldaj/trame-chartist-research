# BTC H+1 : dater les extrêmes dans le mot OHLC

Fit sur 2019, suivi 2020/2021 (8 760 / 8 759 origines communes). Chaque heure est reconstruite par groupes de minutes complets. Le dernier bloc utilisé se clôt une heure avant la clôture cible. Fixtures : deux chemins au même OHLC ont des dates distinctes ; une bougie ultérieure ne change pas le token et une barre manquante l'invalide.

| Bras | 2020 BA | 2021 BA |
|---|---:|---:|
| CUT local | 56,819 % | 53,813 % |
| OHLC | 56,559 % | 53,857 % |
| OHLC + dates | 56,864 % | 53,687 % |
| OHLC + amplitudes par moitié | 56,578 % | 53,771 % |
| OHLC + dates tournées | 56,555 % | 53,949 % |

Dates exactes : 116 réparations / 112 dégâts puis 117 / 128 ; différence contre CUT, IC95 par mois [−0,282 ; +0,373] puis [−0,540 ; +0,341] points. La meilleure description du chemin ne donne pas une meilleure prévision horaire répliquée. Pas de promotion ; réserve 2022–2026 fermée.
