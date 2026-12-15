# GRAM · Une zone neutre stabilise les frontières, au prix de vrais petits signaux

Sur 78 125 mots synthétiques, inverser le signe d’une petite impulsion déplace les dates de découpe **dans 92,53 % des cas** pour le signe brut. Deux encodages l’ignorent exactement. Mais conserver la dernière direction dans la zone neutre produit **31,0 % de frontières en moins** que le témoin brut, tandis que revenir à un symbole neutre en produit **30,8 % de plus**. Il ne suffit donc pas d’ignorer les petits signes : la façon d’encoder les passages neutres détermine le rythme du parseur.

| Encodage | Frontières originales | Dates affectées par inversion faible | Dates affectées par inversion forte |
|---|---:|---:|---:|
| Signe brut | 212 475 | 92,53 % | 92,53 % |
| Zone neutre qui conserve le dernier signe fort | 146 550 | 0 % | 86,90 % |
| Symbole neutre instantané | 277 815 | 0 % | 56,76 % |

Il y a 218 750 perturbations par type, testées une à la fois (chemins et positions corrélés, pas des observations de marché). Toute inversion forte change immédiatement la couleur lue dans les deux variantes robustes même quand la date de fermeture ne change pas. Après une impulsion faible, les deux variantes manquent tous les 93 750 changements de signe brut identifiés près de zéro par ce critère strict de concordance. Le test ne sait pas si ce sont du bruit ou des informations. Une étude de marché devrait donc comparer à fréquence de frontières appariée, ne pas qualifier d’avance tous les petits mouvements de bruit, et séparer stabilité, latence et prévision.

[Protocole](PROTOCOL.md) fixé au commit `dfb04cc182747de2816c0d6551edaf0507916659`. Émissions vérifiées sur les préfixes; pas de fermeture artificielle au dernier pas. Rejeu `python check.py`, [comptes](metrics.json), [code](check.py). Aucun score BTC ni accès à la réserve.