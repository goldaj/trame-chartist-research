# D1-546 MASKEDRHYMES — rimes à deux lectures, ni prix ni mot seul

[Protocole](PROTOCOL.md) · [Mesures](metrics.json) · [Outil](../../../research/token_grammar/maskedrhymes_d1.py)

La double lecture encode le signe du corps et de l'asymétrie de mèche des quatre blocs. À chaque distance, la rotation garde le nombre de rimes de mèche mais casse leur association aux rimes de corps. Deux des six champs de liaison sont redondants avec les marges et les autres champs : corps seul + double rime = rime de corps. Cette identité est vérifiée dans les deux bras, dont la pénalité est identique. Un changement du futur ne peut pas modifier la lecture.

La rotation produit un token différent dans 732 des 1 706 fenêtres ajustées (42,9 %) et une décision différente sur 100 jours au total. Précision équilibrée : **52,283 %**, contre **52,495 %** témoin, **52,097 %** marges seules et **54,521 %** TWIN. Écart vs TWIN −2,237 points, IC mensuel 95 % [−4,684 ; −0,082]. Brier 0,249020 contre 0,247736 TWIN. La liaison ne donne pas de gain, et six champs ne comptent pas comme six informations distinctes. Deux replays exacts, réserve fermée.
