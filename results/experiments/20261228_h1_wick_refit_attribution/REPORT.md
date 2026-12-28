# H+1 — attribution de la mèche réciproque

[Protocole préenregistré](PROTOCOL.md), commit ce2dde9117a08d6198f20c53edffe8d629ff580f. Transport du contrôle J+1, 16 empreintes SHA-256 conformes, prix exacts à 10⁻⁸. 8 740 origines TRAIN 2018, deux fenêtres DEV séparées de 1 444 heures. 525 fixtures, dont 65 distinctions arithmétique/multiplicative ; 27 codes possibles. LAST reproduit les deux scores antérieurs. 18 codes différents en TRAIN, seulement 4 puis 2 en DEV. Les 16 contrôles tête gelée respectent la borne des changements d'émission.

| Bras | Août–sept. BA % | Borne vs LAST pp | Nov.–déc. BA % | Borne vs LAST pp |
|---|---:|---:|---:|---:|
| LAST | 55.058 | 0.000 | 56.932 | 0.000 |
| WICK | 55.119 | -0.143 | 56.862 | -0.210 |
| JOINT | 55.193 | -0.468 | 56.973 | -0.614 |
| MIRROR-WICK | 55.119 | -0.143 | 56.657 | -0.487 |
| MIRROR-JOINT | 54.882 | -0.811 | 57.080 | -0.560 |
| LOG-WICK | 55.053 | -0.158 | 56.862 | -0.210 |
| LOG-JOINT | 55.126 | -0.508 | 56.973 | -0.614 |
| MIRROR-LOG-WICK | 55.053 | -0.158 | 56.862 | -0.210 |
| MIRROR-LOG-JOINT | 54.887 | -0.797 | 57.285 | -0.346 |
| WICK→LOG | 55.053 | -0.158 | 56.862 | -0.210 |
| LOG-WICK→ABS | 55.119 | -0.143 | 56.862 | -0.210 |
| JOINT→LOG | 55.126 | -0.508 | 56.973 | -0.614 |
| LOG-JOINT→ABS | 55.193 | -0.468 | 56.973 | -0.614 |
| MIRROR-WICK→LOG | 55.053 | -0.158 | 56.657 | -0.487 |
| MIRROR-LOG-WICK→ABS | 55.053 | -0.158 | 56.862 | -0.210 |
| MIRROR-JOINT→LOG | 54.887 | -0.797 | 57.080 | -0.560 |
| MIRROR-LOG-JOINT→ABS | 54.815 | -0.869 | 57.285 | -0.346 |

**Attribution.** Dans la seconde fenêtre, MIRROR-JOINT→LOG conserve exactement les décisions MIRROR-JOINT, alors que le refit MIRROR-LOG-JOINT change 3 décisions et fait 57.285 %. Les trois changements ne proviennent donc pas directement de l'émission à l'origine. Sur la première fenêtre, JOINT→LOG et MIRROR-JOINT→LOG changent 1 et 2 décisions respectivement, sans gain robuste contre LAST. Toutes les bornes comparatives sont négatives hors stricts témoins. Le mécanisme de sensibilité au refit observé à J+1 existe aussi à H+1, mais il est beaucoup moins prononcé ici. Ne pas choisir le bras sur ces DEV répétés. Aucun 60 % confirmé, aucune réserve ouverte, aucun poids ou prix diffusé.

34 évaluations (17 bras × 2 fenêtres). Reproduction : Python/NumPy, fournir les quatre répertoires natifs déjà disponibles à `run.py` dans l'ordre TRAIN janvier-juin, juillet-septembre, octobre-décembre puis les quatre mois DEV ; les hashes sont contrôlés, pas de téléchargement automatique. [Agrégats](metrics.json).
