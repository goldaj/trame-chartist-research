# GRAM — Dater un token par sa fixation et sa réception

[Protocole](PROTOCOL.md) 21a6120. `python check.py`, Python standard. Une étiquette du 28 décembre désigne la fixation à 00 h UTC le 29. Dans la fixture, le paquet n'arrive que trois heures après la fixation ; avec le tampon simulé de deux heures, le mot ne change qu'à 05 h UTC le 29. La valeur est égale à la veille, mais l'âge repart à zéro. Dédupliquer par valeur aurait gardé la mauvaise fraîcheur ; prendre la date étiquetée exposerait une valeur non acquise.

La correction suivante n'est admise qu'à sa propre porte ; modifier sa valeur future ne change pas la sortie plus tôt. Le 31 décembre étiqueté est rejeté puisque sa fixation tombe le 1er janvier ; le repli périme selon la porte du dernier paquet. Ce contrat suppose un vrai temps de réception ou une borne explicitement qualifiée ; le CSV actuel n'en livre pas. Aucun score ni donnée BTC, réserve fermée.
