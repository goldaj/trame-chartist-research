# GRAM · Après un trou, une mesure intermédiaire aide à retrouver l’état d’une grammaire

Un automate garde son état à l’intérieur de deux barrières et ne bascule qu’en atteignant l’une d’elles. Après une lacune, un point revenu à l’intérieur n’indique pas de quel côté s’est produite la dernière bascule.

| Traitement de 8 712 chemins fictifs à pas bornés | États émis | États faux parmi ceux émis |
|---|---:|---:|
| Reporter l’état d’avant le trou | 8 712 | 2 380 |
| Corriger uniquement si le dernier point atteint une barrière | 8 712 | 754 |
| Certifier uniquement avec les deux niveaux encadrant le trou | 5 280 (60,61 %) | 0 |
| Ajouter un véritable point observé au milieu du trou | 7 436 (85,35 %) | 0 |

Exemple : l’état est bas et le niveau part de −1 pour finir à +1 après quatre pas. Il peut être resté sous la barrière (+2) ou l’avoir atteinte avant de revenir. Si le milieu est **réellement observé à 0**, le chemin borné ne peut plus atteindre +2 puis revenir à +1 dans les deux derniers pas : l’état bas est certifié. Aucun ancien certificat n’est invalidé, et les 8 712 changements de suffixe ne retouchent pas les états précédents.

Application à un découpage adaptatif : propager les états possibles plutôt que recoller les morceaux arbitrairement. Une borne stricte sur les pas est indispensable à ces chiffres ; sans cette borne, une mesure intérieure ne prouve pas qu’il n’y a pas eu de franchissement entre deux points. Aucun cours, aucun backtest et aucune réserve.

[Protocole](PROTOCOL.md) · [Code](check.js) (`node check.js`) · [Comptes](results.json).
