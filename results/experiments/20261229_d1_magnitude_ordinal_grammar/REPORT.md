# Grammaire de magnitude relative et d'extrêmes ordinaux (J+1)

**Non promue.** 60 évaluations (10 bras × 6 périodes), deux replays identiques et contrôle de préfixe réussi. 3632 origines admissibles. Les rangs de rendement absolu relatif sont comparés exactement par multiplication croisée d'entiers. Les témoins LAST/COUNT8 restent sur le même support et le même TRAIN que les expériences précédentes ; la réserve 2022–26 est fermée.

| Période | LAST | COUNT8 | ABS-RANK | DOMINANT | BALANCE | TOP-TWO-SIGN | WEIGHTED | RUN-RANK | ABS-RANK-LAG | DOMINANT-LAG |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 2015–2015 | 44.059% | 55.274% | 47.497% | 50.224% | 54.514% | 51.268% | 44.274% | 45.450% | 44.059% | 49.360% |
| 2016–2016 | 46.932% | 54.954% | 47.005% | 44.588% | 47.811% | 53.819% | 51.923% | 45.687% | 48.205% | 50.586% |
| 2017–2017 | 46.597% | 49.180% | 49.422% | 46.429% | 47.890% | 50.517% | 54.434% | 47.346% | 50.606% | 54.923% |
| 2018–2018 | 55.632% | 51.347% | 55.632% | 49.707% | 53.954% | 53.460% | 45.454% | 50.393% | 56.195% | 51.194% |
| 2019–2019 | 48.995% | 50.239% | 48.427% | 52.371% | 49.228% | 53.563% | 49.609% | 47.434% | 44.355% | 49.228% |
| 2020–2021 | 57.362% | 52.992% | 56.175% | 55.274% | 53.151% | 50.967% | 46.202% | 52.811% | 52.379% | 51.276% |

2017 : DOMINANT-LAG obtient 54,923 % contre LAST 46,597 % (130 réparations, 92 dommages, borne +2,969 pp) et COUNT8 49,180 % (borne +0,549 pp). C'est le seul nouveau bras/période avec borne positive contre les deux témoins. Mais 2018 donne 51,194 % contre LAST 55,632 %, borne −10,145 pp ; 2020–21 51,276 % contre 57,362 %, 171 réparations, 205 dommages, borne −10,483 pp. Le résultat de 2017 ne se transporte donc pas. Sur le bloc récent, ABS-RANK obtient 56,175 % et une borne positive contre COUNT8 (+0,166 pp) mais négative contre LAST (−3,496 pp). L'information de magnitude ne remplace pas l'orientation de base. WEIGHTED chute à 46,202 %, 238 réparations pour 312 dommages. L'effet de pondération récence est largement dépendant de l'époque.

Le lissage garde la taille nominale fixée avant test, même si certaines cases sont impossibles (RUN-RANK 12 nominales pour 8 codées, TOP-TWO-SIGN 12 nominales pour 8 codées). Cette précision permet un contrôle ultérieur de la masse a priori sans modifier rétroactivement les résultats. BALANCE utilise des rendements normalisés flottants, non un classement rationnel exact. Seules les comparaisons de rang et d'extrêmes sont entières. [Préenregistrement](PREREGISTRATION.md) · [Code](run.js) · [Métriques](metrics.json). Aucun signal indépendant validé, aucune donnée brute republiée.
