# D1-485 DIALECTBAND

[Protocole préalable](PROTOCOL.md), [mesures](metrics.json), [outil](../../../research/token_grammar/dialectband_d1.py). Le premier mot (« tendance » ou non) fixe la largeur de la zone neutre pour le suivant, sans changer l'échelle de normalisation sur la seconde moitié. Deux alphabets fixes et un témoin qui tourne le premier mot servent de comparaisons. La fixture préserve ses niveaux mais change leur ordre et le seuil choisi ; modifier la suite ne modifie pas la règle. Une mutation après la coupe n’affecte rien.

1 826 jours, 1 706 ajustés. **134** premières fenêtres (7,9 %) classées en tendance. Rotation change 115 choix de seuil, 101 tokens et 36 décisions. Précision équilibrée **54,317 %**, seuil bas fixe 54,216 %, haut fixe 53,648 %, rotation 54,224 %, marges 53,953 %, TWIN **54,521 %**. Delta TWIN −0,203 point, IC95 % par mois [−1,364 ; +1,010] ; écart non établi face aux témoins. Brier 0,247799 contre 0,247736 TWIN et 0,247781 seuil bas. Ni la rareté du changement d'alphabet ni ses effets numériques ne démontrent un gain directionnel.

Commande : `PYTHONPATH=$PWD/deps:$PWD OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.token_grammar.dialectband_d1 daily485/a`. Deux exécutions, agrégats et sorties privées identiques octet pour octet. Réserve fermée, aucun ordre.
