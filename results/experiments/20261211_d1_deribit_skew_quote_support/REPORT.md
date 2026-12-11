# J+1 · Les ailes d’options étaient cotées avant le lancement du DVOL

Premier quart d’heure du **1er août 2019**, échantillon de [chaîne Deribit collecté par Tardis](https://docs.tardis.dev/historical-data-details/deribit) : 48 112 lignes BTC, aucune réception antérieure au timestamp de marché. À 00:15 UTC et sur 120 s de fraîcheur, 224 instruments BTC ont une mise à jour. Après delta absolu 0,15–0,35 et échéance 14–45 jours : **trois calls et deux puts** avec cotations acheteur et vendeur, tous sur la même échéance du 30 août. Le témoin à l’IV de mark ne fournit pas d’échéance supplémentaire. Environ 3,88 Mio compressés lus, arrêt au bord fixé, empreinte du préfixe.

Cela montre la possibilité de reconstruire un contraste directionnel de la demande d’options avant le DVOL. Ce n’est ni une mesure de skew publiée, ni une preuve de couverture à la clôture quotidienne : prochaine étape, vérifier plusieurs journées et fixer l’interpolation vers un delta commun avant toute cible. Ne pas traiter une échéance unique et un quart d’heure comme un échantillon prévisionnel. Pas de valeur de marché, d’ajustement ni de score publié.

`python research/token_grammar/d1_deribit_skew_quote_support.py` · [Protocole](PROTOCOL.md) · [Code](../../../research/token_grammar/d1_deribit_skew_quote_support.py) · [Métriques](metrics.json).
