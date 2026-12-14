# Deux lexiques imbriqués : leur désaccord fixe une frontière sensible à l’ordre

Sur **59 049** mots ternaires, fermer quand exactement un lexique accepte le prochain symbole produit **37 098** frontières, contre 43 590 quand un seul refus suffit et 28 212 quand les deux doivent refuser. Échanger les parents interrogés sans réentraîner les lexiques change **22 020** frontières ou expirations (37,29 %). Garder identiques l’histogramme de la partie d’apprentissage, ses deux dernières lettres et tout le suffixe laisse encore **6 807 classes sur 10 935** où l’ordre initial change le front.

À la même frontière, centrer la lettre sur le lexique qui la refuse plutôt que celui qui l’accepte produit **1 610 inversions strictes** (4,34 % des fronts), et 14 758 différences si l’on compte aussi les zéros. Le signe brut ne s’inverse jamais strictement contre le centré refusant sur cet alphabet borné ; les 10 636 divergences concernent donc la neutralité. Les tests de préfixe et de miroir passent.

Cette construction teste un vrai emboîtement de deux mémoires, pas un vote directionnel validé. Un test de marché devrait opposer d’abord l’âge des mêmes frontières et la lettre qui accepte au centré refusant, puis vérifier si l’une des différences change des décisions. Aucun BTC ni réserve.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](metrics.json). `python check.py`, <1 s.