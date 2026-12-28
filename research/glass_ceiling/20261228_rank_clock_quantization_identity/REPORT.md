# Quantification préalable et horloge de rang : identité exacte

[Protocole avant calcul](https://github.com/goldaj/trame-chartist-research/blob/8e88663afe0593ccd0ab588dcbf5ded52cf5833d/research/glass_ceiling/20261228_rank_clock_quantization_identity/PROTOCOL.md). 28 scénarios, **7 498 344 vérifications mot×seuil** par énumération indépendante à longueur6 (m=2,3,4,5, avec/sans zéro) ; tous les nombres de premières fermetures concordent avec l'identité. Définition inchangée de l'horloge [nulle continue](../20261228_rank_dominance_sequential_clock/REPORT.md). Aucun prix, aucun fit.

| Niveaux de module m | Seuil20 % sans zéro | 20 % avec zéro | Seuil10 % sans zéro | 10 % avec zéro |
|---:|---:|---:|---:|---:|
| 2 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| 4 | 0,0000 | 0,0000 | 0,0000 | 0,0000 |
| 5 | 0,4800 | 0,2980 | 0,0000 | 0,0000 |
| 6 | 1,2217 | 0,8154 | 0,0482 | 0,0298 |
| 8 | 2,9712 | 2,1726 | 0,3309 | 0,2261 |
| 16 | 9,0480 | 7,6381 | 2,2688 | 1,8505 |
| 32 | 15,1285 | 13,8402 | 4,8563 | 4,3731 |
| Continu sans égalités | 24,8605 | — | 9,5424 | — |

Probabilité en % de toucher le seuil au moins une fois sur huit pas, **pas** taux de prévision. Avec quatre niveaux de module, le seuil20 % ne peut **jamais** être atteint : il exige au moins cinq modules distincts. Pour 10 %, six sont nécessaires. Même avec huit niveaux, le taux d'atteinte sous nul devient 2,9712 % (20 %) ou 0,3309 % (10 %), contre 24,8605/9,5424 en continu. Avec zéro uniforme, encore moins. Les durées moyennes, cap forcé et comptes exacts sont disponibles dans metrics.json.

## Pourquoi

Soit H_n le nombre d'histoires signes×ordres relatifs des n modules distincts pour lesquelles le premier seuil intervient à n sur modèle continu. Parmi les mots de l'alphabet discret, les préfixes à seuil doivent être sans zéro ni module répété. Chaque préfixe valide de longueur n est obtenu en choisissant un sous-ensemble de n modules différents parmi m, puis une histoire de rangs et signes. Il y a donc exactement C(m,n)H_n préfixes à première fermeture à n, et C(m,n)H_n B^(8−n) mots complets les prolongeant, avec B=2m (+1 si zéro). Diviser par B^8 et additionner sur n. Les événements de premier seuil étant disjoints, le complément force le cap. Les égalités sont interdites uniquement pour le **déclenchement**, conformément au parseur réellement testé. BigInt pour toutes masses et complétions. Les taux croissent avec m dans les scénarios vérifiés.

**Implication pour TRAME :** ne pas quantifier trop tôt les modules si le critère de frontière dépend de leurs rangs distincts. Conserver l'information d'ordre pendant le parse, quantifier le token fermé ensuite. Sinon une grammaire dynamique peut devenir une coupe fixe par construction. Ce n'est pas une conclusion sur les fréquences réelles (modules non iid, arrondis, zéros et dépendance de marché) ni sur leur performance. Reproduction `node run.js`, 7,1 s dans V8, un thread CPU. Aucun nouveau backtest, ni accès réserve.
