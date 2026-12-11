# WORLD — réplication Permian verrouillée sur les douze annonces de 2019

Les 12 annonces de 2019 sont distinctes du pilote. Le modèle garde le TRAIN corrigé (22 annonces H+1 et 21 quotidiennes), les mêmes hyperparamètres et la même horloge. Les 48 anciennes lignes du panneau ont été contrôlées à l'identique, la disponibilité corrigée étant appliquée par le modèle, pas réécrite dans les originaux.

- **H+1 :** CUT **82,857 %**, signe courant **75,714 %**, comme le calendrier et moins bien que CUT (une nouvelle erreur). Le retard tombe à **65,714 %**. Ces valeurs élevées viennent d'un groupe de douze dates, pas du score horaire sur 43 800 origines.
- **J+1 :** TWIN, calendrier et signe courant **58,333 %** ; les décisions du calendrier et du signe courant sont identiques. Le signe retardé **66,667 %** répare trois décisions et en dégrade deux face à TWIN. Aucun élément ne permet d’attribuer cet écart d’une décision à la publication, d’autant que le mois précédent était déjà connu.

Pas de gain de la nouvelle information par rapport au calendrier. Le contrôle conseillé ensuite oppose la valeur retardée à elle-même à heure et jour de semaine égaux hors publication. Deux rejeux identiques, réserve fermée, aucune décision par cas publiée. [Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Code](../../../research/trame_parallel/world_dpr_permian_2019_replay.py).
