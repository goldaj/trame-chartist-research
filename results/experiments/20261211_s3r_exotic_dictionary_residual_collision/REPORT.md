# H1-1236 — Dictionnaire qui cesse d’être décodable de façon unique

Nouvelle ponctuation : le dictionnaire formé sur paires passées admet deux lectures complètes après un chevauchement encore sans ambiguïté. [Contrôle par deux lecteurs](../20261211_valid_dictionary_product_automaton/REPORT.md), vérification des 65 536 mots et deux exécutions identiques. La règle ferme sur **3 134 des 43 800 origines** (7,16 %) et 2 472 cas de TRAIN long.

**55,726 % contre 55,714 % CUT**, seulement **+0,012 point** [−0,088 ; +0,114]. Brier légèrement moins bon, 347 directions changées. La taille et la durée seules montent à 55,737 %, la lecture inversée à 55,727 %, et le routage uniquement sur fermeture ne bat pas CUT (55,714 % arrondi). Aucun gain établi, pas de promotion ou de sélection sur la réserve.