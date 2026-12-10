# H1-965 · Couper quand la règle de signe gagnante change
Dans le mot horaire, deux règles très simples (répéter le dernier signe non nul ou l'inverser) se disputent chaque lettre. La frontière marque le moment où le score cumulé pondéré par le corps change de leader, sans fermer sur une égalité. Le token retient aussi le temps écoulé depuis le dernier score non nul actualisé.

Le découpage est actif sur **22 789 des 43 800 origines** et donne **55,720 % contre 55,714 % CUT**, soit +0,006 point (IC mensuel [−0,085 ; +0,091]). Il change 367 décisions, sans améliorer Brier. L'ablation obtient 55,715 %, le duel sans pondération 55,698 % et le témoin à poids déplacés 55,676 %. Aucun avantage confirmé. Même source Bitstamp, budget CPU et seuil ; deux replays identiques et aucun accès à la réserve ni divulgation horaire.

Rejouer : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=. timeout 60 python research/token_grammar/duelregret_h1_965.py /tmp/duelregret965`.
