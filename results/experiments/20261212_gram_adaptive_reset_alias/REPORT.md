# Quatrième arête admissible ignorée : le réarmement adaptatif ne réarme rien

[Protocole](PROTOCOL.md) · [Code](check.js). Sur **4 096 chaînes** et **49 152 inversions locales**, l'algorithme qui ignore chaque quatrième arête admissible le long d'une série trace **exactement les mêmes** frontières que sans réarmement. Jusqu'à 12 changements, le plus lointain à 11 arêtes, et 1 422 perturbations qui affectent une frontière à 4 arêtes ou plus. Le repère fixe limite la portée à deux, avec 0,736 paire de moins en moyenne.

Raison : après une arête inéligible, la première d'une série est libre. L'appariement glouton prend les arêtes impaires de la série ; la quatrième, huitième, etc., sont déjà bloquées par celle qui précède. Omettre ces arêtes ne change ni les frontières ni l'état d'appariement. Une baisse nulle de cadence ne signifie pas un contrôle réussi. Une règle de reprise réellement nouvelle doit couper un état qui peut encore varier, ou utiliser un signal indépendant de l'erreur ; ne pas sélectionner après coup une période différente sur ce test.

Pas de prix, de score BTC, ni de nouvelle entrée au registre : identité structurelle.