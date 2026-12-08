# D1-490 BANDPASSPORT

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/bandpassport_d1.py). Le premier franchissement de chaque côté compte : la clause ne ferme qu'après les deux. On conserve quel côté a été vu en premier même si la deuxième preuve manque. Le témoin préserve les fréquences et les ancres de la deuxième moitié, mais change l'ordre intérieur. La fixture montre délai et ordre différents pour le même ensemble de clôtures ; modifier une donnée après coupure n'affecte pas le token.

1 826 jours, 1 706 ajustés. **405** fenêtres (23,7 %) ferment effectivement ; la rotation modifie l'ordre relatif dans **67** cas, 328 tokens et 31 décisions. Précision équilibrée **53,521 %**, rotation 53,461 %, délai sans ordre 53,427 %, marges 53,453 %, TWIN **54,521 %**. Delta TWIN −1,000 point, IC95 % par mois [−2,605 ; +0,701]. Brier 0,248170 contre 0,247736 TWIN. Aucun gain établi face aux témoins ou au repère.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.bandpassport_d1 daily490/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
