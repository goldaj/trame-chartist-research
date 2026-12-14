# H+1 : la phase UTC améliore légèrement les probabilités, pas la direction

| TRAIN → lot | Cas | CUT | Heure × ouvré/week-end | Même table retardée de 6 h | Correction constante |
|---|---:|---:|---:|---:|---:|
| 2017–19 → 2020 | 8 760 | 56,819 % | 56,721 % | 56,780 % | 56,802 % |
| 2017–19 → 2021 | 8 759 | 53,813 % | 53,809 % | 53,695 % | 53,712 % |
| 2020 → 2021 | 8 759 | 53,813 % | 53,773 % | 53,590 % | 53,624 % |

Avec TRAIN long, le score Brier passe de 0,244248 à 0,244227 en 2020 et de 0,248218 à 0,248190 en 2021. Toutefois, la phase corrige 41 erreurs et en crée 41 sur le dernier lot (35 dégâts pour 27 corrections en 2020). La borne appariée mensuelle est négative dans les trois comparaisons directionnelles. Le léger écart de Brier n’est pas validé et ce test ne sépare pas un effet de l’activité d’un simple effet d’horloge. Aucune réserve ni modification CUT. Rejouer `python check.py <sorties gelées CUT>` (SHA inclus, 4 096 tirages mensuels seed 42).