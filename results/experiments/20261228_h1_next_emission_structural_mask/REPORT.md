# H+1 · masque exact des couples émission-direction

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/9ce0dc2a095b0b369e173e84c738aad7e64db06f/results/experiments/20261228_h1_next_emission_structural_mask/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

26 évaluations (16 relectures + 10 nouvelles) ; 16/16 parités exactes BA, exactitude brute et NLL des bras antérieurs. 729 fixtures de marginalisation, 1 562 masques synthétiques comparés au balayage entier, 16 SHA, 8 740 TRAIN et 1 444+1 444 DEV. Masque exact contient chaque couple futur vrai dans TRAIN et DEV, comme contrôle après construction à t. Il ne voit jamais celui-ci lors de la prévision. Témoin retardé volontairement faux : il exclut le couple réel sur 286 puis 290 origines, mais aucune direction n'est interdite globalement ni aucune origine omise. Les deux masques diffèrent 838 puis 889 fois. Le masque courant n'autorise qu'un côté pour au moins un E sur 801 puis 822 origines.

| Bras | Août–sept. | Nov.–déc. | Borne vs LAST 1 / 2 (pp) |
|---|---:|---:|---:|
| LAST | 55,058 % | 56,932 % | 0,000 / 0,000 |
| AGE-DIRECT | 55,058 % | 56,932 % | 0,000 / 0,000 |
| MODE-AGE-DIRECT | 53,794 % | 56,574 % | -2,099 / -1,071 |
| LAG-DIRECT | 54,798 % | 56,467 % | -0,926 / -1,009 |
| MIX-LAST | 55,058 % | 56,932 % | 0,000 / 0,000 |
| MIX-AGE | 55,058 % | 56,932 % | 0,000 / 0,000 |
| MIX-MODE-AGE | 54,147 % | 56,264 % | -1,774 / -1,613 |
| MIX-LAG | 54,147 % | 56,264 % | -1,774 / -1,613 |
| EVENT-MASK | 53,628 % | 56,064 % | -2,366 / -1,895 |
| JOINT-MASK | 52,732 % | 56,142 % | -3,555 / -2,005 |
| CONDITIONAL-MASK | 52,331 % | 56,244 % | -4,226 / -2,371 |
| STALE-JOINT | 53,898 % | 56,089 % | -2,332 / -2,217 |
| UNIFORM-MASK | 49,353 % | 51,416 % | -8,035 / -8,514 |

**Conclusion.** Contraindre les événements possibles améliore la cohérence structurelle mais pas le score. JOINT-MASK −33/−11 réponses justes face à LAST, bornes −3,555/−2,005 ; −2,512/−1,112 points de borne face à MIX-MODE-AGE. CONDITIONAL-MASK −39/−10 réponses justes, bornes −4,226/−2,371. Le retard structurel fait mieux en août–septembre, et est à peu près équivalent en novembre–décembre. UNIFORM-MASK confirme que compter le nombre de couples autorisés ne crée pas une probabilité exploitable. Le 60,681 % du précédent oracle ne se convertit pas en prévision même avec la géométrie exacte de la transition. Il manque la distribution réelle des variations futures conditionnelle au préfixe, pas une liste des possibilités.

Pas de promotion ni retune. CUT 55,308 % sur dates distinctes non apparié, réserve 2022–26 intacte. Aucune valeur de prix, prévision individuelle ni recommandation de placement publiée.
