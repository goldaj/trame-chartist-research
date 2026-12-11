# H1-1288 · Inversion de phase de tri

Protocole structurel [GRAM](../20261211_gram_sort_phase_flip/REPORT.md), indépendamment contrôlé [ici](../20261211_valid_sort_phase_parity/REPORT.md). Quatre lettres à ratios normalisés, fenêtres H1 de huit positions et 24 heures pour le seuil de magnitude, end = t−3 h. Pour chaque préfixe 4–8, compter les phases de tri adjacentes disjointes en partant pair ou impair, y compris les phases sans échange jusqu'au tri. Fermer au premier signe non nul opposé au dernier signe connu, sans rupture en cas d'égalité. Durée, orientation et nombre d'inversions. Contrôles sur la même grille : phase prédite par parité, durée seule, inversions seules, histogramme, ordre inversé, et première phase connue sans exiger d'inversion.

## Résultat exploratoire

- 43 800 origines, 11 248 fermetures ; 8 732 fermetures TRAIN long (2013–16). Deux exécutions identiques octet pour octet ; `python research/token_grammar/sort_phase_flip_h1_1288.py <sortie>` depuis la racine d'analyse avec dépendances épinglées.
- CUT 55,714 %, candidat 55,722 %, +0,007 point ; intervalle 95 % apparié par mois [−0,093;+0,106] point. Brier 0,245643 contre 0,245642 ; pas de gain établi.
- Remplacer l'orientation par la parité donne aussi 55,722 %. Durée seule 55,722 % (plus exactement 55,7223 % contre 55,7216 %). Sur le même masque routé : candidat 55,693 %, durée 55,743 %, histogramme 55,731 %.
- Avec 2015–16 seulement le candidat donne 55,635 %. Le prolongement à partir de 2012 donne 55,358 %. Rien ne justifie une promotion ; pas de consultation de la réserve.

[Métriques](metrics.json) · [Code](../../../research/token_grammar/sort_phase_flip_h1_1288.py).
