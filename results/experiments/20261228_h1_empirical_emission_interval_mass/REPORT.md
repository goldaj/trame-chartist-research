# H+1 · masses empiriques des intervalles d'émission

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/7b2f1fbde6dc2c739883ef7eff43d6b5a7fd3768/results/experiments/20261228_h1_empirical_emission_interval_mass/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json). [Correction dtype avant tout calcul](IMPLEMENTATION_NOTE.md).

14 évaluations causales et deux oracles séparés. 16 SHA, 3 124 fixtures de masses exactes simulées par énumération, 8 728 TRAIN /1 432+1 432 DEV (warm-up 33 bougies, différent des lots précédents). Calcul Fraction exact et séparation des points de rupture/intervalle ouvert. Chaque variation normalisée TRAIN est affectée à une possibilité E,Y ; les 2 864 contrôles de marginale Y passent. Aucun E vrai à l'inférence. Les sorties sont dures, pas de NLL inventée.

| Bras | Août–sept. | Nov.–déc. |
|---|---:|---:|
| LAST | 55,118 % | 56,853 % |
| EMP-DIRECT | 55,118 % | 56,853 % |
| EMP-TOP1-EXCL | 55,185 % | 57,065 % |
| EMP-EXCL-ONLY | 51,587 % | 52,630 % |
| LAG-SCALE | 55,185 % | 57,065 % |
| FIXED-SCALE | 55,392 % | 56,854 % |
| LAG-PREFIX | 54,693 % | 56,711 % |
| ORACLE-EXCL (non causal) | 59,421 % | 60,907 % |

**La distance réelle aux seuils permet d'élargir la détection, mais pas de distinguer les bonnes et les mauvaises sélections.** EMP-TOP1-EXCL identifie correctement le type E global sur 1 261/1 432 puis 1 292/1 432 (88,06/90,22 %), mais ne sélectionne que 21/14 E exclusifs, dont 10/9 de bon type. Rappel des 136/122 vrais exclusifs : 7,35/7,38 %, encore très faible. +1/+3 réponses justes, bornes −0,142/+0,069 point ; le bras LAG-SCALE donne exactement les mêmes agrégats, donc pas de gain attribué à l'échelle fraîche. FIXED-SCALE +4/0 réponses.

Quand on force le choix d'un E exclusif possible, EMP-EXCL-ONLY sélectionne 794/815 origines et trouve 117/105 événements vrais exclusifs : rappel 86,03/86,07 %, mais précision 14,74/12,88 %. Les décisions changent sur 316/362 cas, produisant 133R/183H puis 151R/211H, −50/−60 réponses. L'élargissement dépasse bien le plafond de couverture, mais crée davantage de dégradations que de réparations. Le signe exact du prochain événement ne suffit pas à séparer les corrections utiles lorsque l'événement est hypothétique. LAG-PREFIX attribue zéro masse au vrai E sur 240/243 origines, contre aucune avec préfixe vrai ; le contrôle de géométrie fonctionne.

EMP-DIRECT égale LAST sur tous les cas, comme attendu pour une distribution empirique seulement conditionnée à LAST et à échelle positive. La transformation de la distribution en alphabet ne crée pas d'information directionnelle. Oracle exclusif 59,421/60,907 % connaissant E vrai, non causal ; +62/+58 réponses. Le problème demeure la discrimination causale des situations informatives et non simplement leur couverture.

Pas de promotion ni retune. CUT/TWIN descriptifs, réserve 2022–26 fermée, aucun prix, projection individuelle, poids ni conseil de placement publié.
