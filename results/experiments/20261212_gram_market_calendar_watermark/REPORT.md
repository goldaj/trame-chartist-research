# GRAM · Clore le même token monde plus tôt selon le calendrier

[Protocole](PROTOCOL.md) · [Code](check.js) · [Agrégats](METRICS.json). Dans **27 000** combinaisons synthétiques, soit **81 000** origines, la clôture par échéance propre à chaque voix rend **exactement les mêmes lettres** qu'attendre uniformément 8 minutes. **60 %** des mots se ferment plus tôt ; avance moyenne **4,03 min**, **7,50 min** quand la seconde voix est hors séance. Dans 21 600 cas, un mot reste ouvert quand le suivant s'ouvre : l'identifiant d'origine doit donc rester dans l'état. La coupure du flux à l'heure de clôture et la suppression d'une arrivée franchement tardive ne changent aucune lettre.

Un marché déclaré fermé ne produit pas une observation manquante. À l'inverse, un statut inconnu n'est pas affirmé fermé. Le test suppose un calendrier fixé, des identifiants d'origine fiables et des bornes d'attente préspécifiées ; il ne valide ni une latence fournisseur ni une panne de production. Une donnée recevable à l'échéance est admise avant fermeture. Pas de réécriture après l'échéance. Le gain de délai ne vaut pas gain directionnel ; à une origine de décision, une lettre toujours ouverte reste ouverte. Pas de nouveau comptage canonique, ni données marché ou réserve.

Rejeu : `node check.js`.
