# H1-960 · HALL-OPEN
La dette d’appariement est observée avant la fermeture sur chaque préfixe, sans attendre une bijection complète. Les 43 800 origines peuvent être corrigées, dont 42 585 avec une dernière position non fermée ; 6 887 contiennent au moins une fermeture antérieure ou finale.

Avec entraînement long, le score principal est **55,698 %** contre **55,714 % CUT** (écart −0,016 point, IC [−0,131 ; +0,107]), 629 directions changées. Les comptes simples (signes, sommets isolés et taille) atteignent 55,737 %, la dette gloutonne 55,707 %. Le bras limité aux fenêtres où une fermeture a été observée atteint 55,755 % (exploratoire), sans démontrer que l'ouverture ou le couplage maximal augmente la précision. Brier principal 0,24564031 contre 0,24564200 (plus bas = meilleur).

Source Bitstamp épinglée et même horloge H1. Déficit vérifié par [oracle combinatoire](../20261210_gram_hall_deficit/REPORT.md), deux rejeux identiques, aucun ordre ni réserve. Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/hallopen_h1_960.py /tmp/hallopen960`.
