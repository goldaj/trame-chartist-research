# D1-1034 — Double remise à zéro différée

Précontrôle UTC et deux relectures identiques. 629 clôtures sur 1 826 origines, contre 794 sans filtre ; 97 fenêtres de douze jours disjointes en MONITOR et 66 en TRAIN principal.

Précision équilibrée **54,037 %** contre **54,521 % TWIN**, écart −0,483 point (IC apparié [−1,510 ; +0,603] points). Le masque donne 53,817 %, la durée 53,910 %, et le double arrêt non filtré 53,478 %. Le candidat dépasse ces variantes mais ne démontre ni gain de direction contre TWIN ni apport solide des champs. Brier 0,247606 contre 0,247736 TWIN, amélioration de calibration qui ne se traduit pas par une meilleure précision. TRAIN avec 2012 : 53,859 %. Identifiant canonique commun avec H1-1134. Réserve fermée.

Rejouer : `PYTHONPATH=. python research/token_grammar/async_reset_d1_1034.py /tmp/trame-d1-1034`.
