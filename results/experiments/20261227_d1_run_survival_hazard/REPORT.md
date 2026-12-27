# Hazard de terminaison des mots de signe J+1

**Verdict : aucune amélioration robuste.** Un run en cours est représenté par son âge (jusqu'à 8+) et son risque d'inversion à la prochaine observation, estimé uniquement sur transitions passées. Le premier run du fichier est censuré à gauche et exclu du contexte précédent ; toutes les règles exigent deux runs antérieurs fermés. Aucun run futur ni durée finale connue à l'origine. 
| Fenêtre | LAST | HAZARD | INC | DEC | PREV | PLACEBO |
|---|---:|---:|---:|---:|---:|---:|
| 2015 | 44.059 % | 45.584 % | 44.873 % | 45.450 % | 46.319 % | 48.709 % |
| 2016 | 53.068 % | 50.897 % | 49.515 % | 50.440 % | 49.451 % | 50.192 % |
| 2017 | 46.597 % | 46.766 % | 46.597 % | 44.911 % | 46.921 % | 47.397 % |
| 2018 | 55.632 % | 49.596 % | 44.389 % | 49.856 % | 46.246 % | 48.274 % |
| 2019 | 51.005 % | 49.330 % | 48.317 % | 52.769 % | 51.722 % | 49.127 % |
| 2020–21 | 57.362 % | 56.001 % | 57.362 % | 56.635 % | 48.086 % | 53.645 % |

**Conclusion.** En 2020/21, la contrainte de risque croissant INC reproduit exactement LAST 57,362 %, 0 changement. HAZARD 56,001 %, DEC 56,635 %, PREV 48,086 %, PLACEBO 53,645 %. Les informations sur le précédent mot n'améliorent pas la cible et le témoin du mot antérieur est parfois supérieur. En 2015 INC 44,873 % vs LAST44,059 %, +0,814 pp, borne descriptive +0,262 mais 5 changements seulement et témoin très faible. Aucune autre borne positive contre LAST sur les six fenêtres pour les variantes étudiées ; les gains descriptifs de DEC en 2019 et des modèles en 2017 sont non confirmés. La représentation "temps avant fin de mot" se réduit facilement au signe précédent ; la structure de survie et la monotonie n'apportent pas mécaniquement une meilleure décision. Pas de preuve d'une dynamique de durée universelle. Ne pas retuner les classes d'âge ou imposer le sens de monotonie après MONITOR. 

Protocole avant fit `00c74c95c065336d2e254d28a69687e18ec60cb1`. Deux sorties identiques V8 3,41 s, contrôles FNV, grille, split, préfixes des runs, conservation du nombre de transitions et monotonie PAVA PASS. Six fenêtres × 6 règles = 36 bras/replays dépendants. Les agrégats donnent changements, réparations, dégradations et masse d'oracle hypothétique sans publication de cas. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. TWIN historique non apparié, aucun 60% confirmé, aucune réserve ni promotion, ni conseil financier.
