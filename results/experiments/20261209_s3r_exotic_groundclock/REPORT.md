# H1-932 · GROUNDCLOCK
Un calendrier qui trouve le bon **jour** ne trouve pas forcément la bonne **heure** dans un corpus dont plusieurs éditions n’ont pas d’heure vérifiée. Transfert des deux agendas publics au token horaire de cinq blocs. [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/groundclock_h1_932.py) · [Agrégats](metrics.json).

Sur les mêmes **6 599 transitions** et **17 événements macro** :
- IPC : **8/8** des mises à jour qualifiées repérées à leur heure admissible, plus une annonce prévue (décembre) dont le contenu original est absent du corpus.
- M2 : **2/9** si le choix utilise l’heure annoncée par la Fed +1 h, **7/9** si toutes les éditions sont retardées au minuit UTC suivant. Les éditions dont l’archive indique une date sans heure sont justement admises à minuit par prudence. Le désaccord entre agendas mesure cette convention documentaire, **pas** un retard de publication constaté. Aucune variante n’a le droit d’utiliser l’indication d’heure du futur communiqué pour changer son choix.
- Avec les deux calendriers, perte moyenne **1,7742 bit/bloc** avec le premier horaire M2, **1,7715** avec minuit, contre **1,7758** sans agenda. **143 tokens complets exacts**, aucun à l’heure d’annonce : le contenu, inchangé, reste le point faible.

Prévisions de H1-928 et témoin reproduits exactement, calendriers réellement antérieurs utilisés comme seuls déterminants de l’heure, deux replays privés et agrégés identiques. Aucune prévision de direction BTC, aucun fichier individuel publié, réserve 2022–26 fermée.
