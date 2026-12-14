# H+1 — Le volume relatif à son créneau n’améliore pas le test

**51,041 %** pour le contraste temporel par volume normalisé, contre **51,066 %** pour le brut, **51,316 %** en utilisant une horloge volontairement décalée de 12 h, et **53,808 %** pour CUT sur les mêmes 8 758 heures. En retirant tôt/tard, 50,243 %. Gain vs CUT −2,768 points, IC95 descriptif par semaines [−4,209 ; −1,365], avec 1 813 corrections et 2 038 dommages. Aucun bras ne gagne en Brier contre CUT.

Normalisation apprise sur 8 782 origines de 2016, uniquement à partir des 12 volumes des fenêtres observées ; aucune médiane nulle. Pas de changement des caractéristiques passées en altérant les volumes des dix dernières fenêtres. Les cibles et l’horloge UTC correspondent exactement sur l’intersection 2021. Il s’agit d’un modèle autonome à un champ, pas d’un correcteur ajouté à CUT. Le témoin à horloge fausse n’est pas à promouvoir ; il montre que le prétest n’isole pas un avantage de la vraie horloge.

Le premier lancement ne pouvait pas aligner les timestamps (longueur du tuple au lieu du nombre d’heures) ; correction d’implémentation avant tout ajustement de ce lancement, protocole inchangé. Gel `2fade530ef8abf966a95a6c5f261fcadc4a09b3b`. Rejeu `OPENBLAS_NUM_THREADS=1 python run.py BITSTAMP_2016.gz BITSTAMP_2021.gz CUT_GELÉ.npz` (NumPy, scikit-learn). Pas de réserve ni données individuelles publiées.
