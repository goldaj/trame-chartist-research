# D1 : le grand pool historique a des réparations, mais la preuve repose sur leur provenance

[Protocole](PROTOCOL.md) · [Code historique](../../../research/token_grammar/grammarrout_d1.py) · [Rapport historique et agrégats](../20261207_s3r_d1_grammarrout/REPORT.md). D1-335 couvre **40 décisions de modèles distinctes sur 334 cycles**. 71 archives absentes et 223 sans les champs requis, non assimilées à des échecs. Le routeur sélectionne effectivement dix candidats distincts ; 380 jours hors TWIN dont **52** changent la direction (13,68 %). Les 128 routes vers le cycle 251 représentent 33,68 % des routes hors TWIN, pas des corrections certifiées. Sur 1 826 jours : 23 réparations, 29 dégradations ; le plafond du pool (81,66 %) est rétrospectif.

### Ce que les assertions prouvent, et ce qui reste à prouver

- Le chargeur contrôle l’alignement exact de `t/y/prior/base`, finitude, bornes, empreinte du fichier et déduplication des décisions binaires de `cross`. Cela prouve l'appariement des sorties, pas l’endroit où son entraînement s’arrête. Il ne demande pas `fit_max_target`, `feature_max_known_at`, publication/gel du modèle, ni identité de pli par origine.
- Le routeur n’utilise pour son propre ajustement que des cibles avant l'embargo de 20 jours du mois et un second embargo interne. Avec le lecteur de prix qui utilise les clôtures UTC, l'état demande 72 h de rendements déjà clos. Ni l’embargo ni le hash du fichier ne garantissent que **chaque candidat** a été estimé à partir de ses seuls passés. La déduplication sur un historique complet est une opération d’inventaire rétrospectif, pas une preuve de disponibilité du pool à chaque date. Aucune fuite spécifique établie par cet audit.
- Triple dénominateur à conserver : 40 candidats alignés, 380 jours routés, 52 directions changées. La couverture d’un routeur ne mesure pas sa capacité utile.

### Prochain test causal

1. Un pool réduit d’abord, avec, pour chaque origine, identifiant de recette, hash de l’encodeur, dernière feature connue, dernière clôture cible utilisée pour l’ajustement, identifiant de pli et probabilité. Voir aussi les cas refusés : preuve de provenance incomplète → pas de candidature, sans conclure qu’elle est mauvaise.
2. Produire des sorties hors apprentissage dans TRAIN par fenêtres chronologiques imbriquées ; interdire que les mêmes labels servent au candidat et à l’apprentissage du choix pour une origine. Rejouer avant/après masquage du futur (bits/decision des origines déjà émises identiques). S'il n’existe pas assez de dates antérieures, conserver TWIN et documenter la couverture.
3. Avant de fitter, comparer à vote frugal et placebo même signe/marge, même nombre de bascules. Donner les erreurs nouvellement accessibles et la qualité du tri, pas le seul plafond. Geler choix et règles avant une confirmation indépendante autorisée ; aucune utilisation de 2022–26.

Diagnostic statique et agrégats seulement ; aucun nouveau score ni accessibilité de fichiers individuels supposée.
