# GRAM — Un parseur peut retrouver un état certain sans réécrire le passé

Deux barrières fixées avant une séquence de bougies. Premier et dernier côté atteint décrivent des transactions observables, pas des traversées continues. Une bougie qui touche les deux barrières avec O/C à l'intérieur admet plusieurs ordres : propager l'ensemble des couples (premier touché depuis le début, dernier touché maintenant), sans inventer le trajet. Aucune touche conserve l'état. Une touche ultérieure unique rend le dernier côté certain mais ne résout pas le premier. Si une bougie manque, interrompre le segment, pas de rétablissement historique.

Témoins : prendre systématiquement l'ordre du corps, et remettre tout à inconnu jusqu'au prochain segment après un double contact. Fixture avec trajectoires fines différentes, mais même état final partiellement identifié ; compter séparément état et historique, vérifier commutation à l'échelle et causalité. Aucun fit ni réserve.
