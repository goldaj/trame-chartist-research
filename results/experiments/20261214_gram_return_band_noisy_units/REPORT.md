# GRAM · Convertir l’unité ne change rien ; le bruit de mesure, oui

Sur 20 000 marches continues TEST (4 298 retours), chaque triplet et prédiction est identique après conversion exacte d’unité, soit **0/20 000** changements pour chacune des règles. C’est le contrôle attendu : le test précédent changeait le phénomène effectivement étiqueté, pas simplement son unité.

| Règle | Précision équilibrée, propre | Avec bruit | Triplets modifiés | Rappel bruité |
|---|---:|---:|---:|---:|
| Signe | 62,85 % | 63,11 % | 12,86 % | 43,16 % |
| Bande | 73,47 % | 71,16 % | 24,08 % | 64,01 % |
| Alternance | 74,03 % | 71,64 % | 18,77 % | 59,63 % |

Les deux bandes résistent partiellement au bruit, mais le signe simple n’occupe que **8/27** chaînes dans la marche continue. Ce n’est donc pas une preuve d’avantage à capacité effective égale. La suite utile est un véritable contrôle ternaire (tertiles WARM ou seuils de largeurs comparables), puis une cible future séparée. Aucun chiffre n’est une prédiction BTC. `node run.js`.
