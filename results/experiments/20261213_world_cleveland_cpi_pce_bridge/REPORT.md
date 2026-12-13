# Cleveland : distinguer le relais CPI→PCE de l'exposition au pétrole

Le [modèle documenté par Knotek et Zaman, §3.1](https://www.clevelandfed.org/-/media/project/clevelandfedtenant/clevelandfedsite/publications/working-papers/2024/wp2406.pdf#page=8) sélectionne sa règle selon les données disponibles. Pour un mois déjà publié en CPI mais pas en PCE, le CPI du même mois entre dans l'estimation PCE ; hors de cette fenêtre, la composante sous-jacente utilise plutôt des moyennes glissantes et les révisions disponibles. La récurrence peut transmettre une mise à jour aux mois futurs. Entre les publications CPI/PCE, les variations des estimations globales peuvent venir du Brent et de l'essence, pas d'une nouvelle annonce d'inflation. Voir [FAQ de Cleveland](https://www.clevelandfed.org/indicators-and-data/inflation-nowcasting).

## Deux fenêtres documentées

| Mois cible | CPI disponible, embargo officiel | Fin de relais, PCE officiel | Durée |
|---|---|---|---:|
| Avril 2020 | [BLS 12 mai 12:30 UTC](https://www.bls.gov/news.release/archives/cpi_05122020.htm) | [BEA 29 mai 12:30 UTC](https://www.bea.gov/news/2020/personal-income-and-outlays-april-2020) | 17 jours |
| Mai 2020 | [BLS 10 juin 12:30 UTC](https://www.bls.gov/news.release/archives/cpi_06102020.htm) | [BEA 26 juin 12:30 UTC](https://www.bea.gov/news/2020/personal-income-and-outlays-may-2020) | 16 jours |

Le régime est connu à l'embargo, mais le nowcast n'est pas forcément simultané : la FAQ annonce une actualisation aujourd'hui vers 10 h New York les jours ouvrés, sans fournir pour ces quatre jours l'heure réellement reçue. Le calcul historique sur données en temps réel décrit dans l'article ne prouve pas qu'une valeur précise a alors été publiée. L'estimation est de court terme, distincte du TIPS 10 ans et de l'anticipation d'inflation à dix ans.

**Test suivant uniquement si de vrais millésimes sont qualifiés :** même cible et même horizon, comparer disponibilité/âge, puis Brent **spot** et essence connus à l'origine, puis mise à jour du nowcast sur le même mois (sans roulement de cible). Évaluer séparément les jours de publication officielle et les jours où seule l'énergie évolue. Si l'apport disparaît contre le témoin énergie apparié, ne pas compter le signal comme source indépendante du token monde. Aucun score, aucun millésime historique de nowcast récupéré et aucune réserve BTC consultée.
