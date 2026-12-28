# J+1 · factorisation par prochaine émission de grammaire

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/c041c56daae9e3f5d0e3b049f3704bca65c4e621/results/experiments/20261228_d1_next_grammar_emission_factorization/PROTOCOL.md) · [Code](run.js) · [Agrégats](metrics.json).

48 évaluations causales et six oracles diagnostiques séparés, six fenêtres chronologiques avant la réserve, FNV et grille quotidienne vérifiés, 729 fixtures de marginalisation. Même règle médiane/corde et contexte qu'à 1 h, mais pas de transport des paramètres. Les événements E futurs ne servent qu'à l'entraînement et à l'oracle non causal.

| DEV | Jours | LAST | MODE-AGE direct | MIX-MODE-AGE | Oracle E non causal | Borne oracle vs LAST (pp) | Top1 E causal |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 365 | 44,059 | 50,239 | 44,009 | 46,535 | +0,341 | 88,219 |
| 2016 | 366 | 53,068 | 50,275 | 48,956 | 59,286 | +3,951 | 84,699 |
| 2017 | 365 | 46,597 | 53,095 | 49,609 | 53,939 | +4,484 | 86,301 |
| 2018 | 365 | 44,368 | 52,343 | 50,688 | 59,189 | +10,143 | 86,849 |
| 2019 | 365 | 51,005 | 53,148 | 48,778 | 56,789 | +2,576 | 84,932 |
| 2020–21 | 731 | 57,362 | 51,598 | 56,412 | 59,596 | +0,516 | 84,952 |

**Observation importante :** connaître le vrai prochain événement améliore l'oracle dans les six fenêtres, avec une borne descriptive positive face à LAST à chaque fois. Contrairement à la cible auxiliaire gap/corps, la structure d'émission recèle une information conditionnelle sur le signe futur. En 2020–21, l'oracle fait 59,596 % contre 57,362 %, +17 réponses justes, borne +0,516. Cette valeur n'est ni une prévision ni une borne supérieure universelle, car E dépend déjà de la nouvelle clôture. Un gain contre LAST n'est pas nécessairement un gain contre tous les témoins ou contre TWIN.

Les scores causaux ne suivent pas : sur 2020–21, MIX-MODE-AGE **56,412 %** contre 57,362 %, 60 réparations vs 66 dégradations, −6 réponses, borne −3,015. L'estimation du type E a pourtant 84,952 % de top1 contre 80,711 % à la fréquence dominante, NLL 0,39970 contre 0,62782. AGE seul égale top1. En 2017, MODE-AGE direct 53,095 % (+31 réponses, borne +1,573), en 2018 52,343 % (+29, borne +3,536) face à LAST localement faible ; le témoin LAG-DIRECT est compétitif et le score récent n'est pas transporté. Aucun modèle n'atteint 60 % en causal.

Les 48 essais ne constituent pas 48 grammaires indépendantes. Ne pas retoucher les seuils sur ces dates. CUT/TWIN descriptifs non appariés, réserve fermée, aucun prix, poids, prévision individuelle ni conseil de placement publié. Rechercher une information réelle sur la transition plutôt que confondre précision de l'événement et décision future.
