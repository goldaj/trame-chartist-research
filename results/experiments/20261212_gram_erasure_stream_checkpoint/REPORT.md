# Le parseur gelé peut reprendre sans redécouper le passé

[Protocole](PROTOCOL.md) · [Code](check.js) · `node check.js`. Les directions sont représentées par quatre bits par actif. Le contrôle par retrait de plateforme donne exactement les mêmes réponses que les déterminants sur **4 096** combinaisons de supports. Conserver aussi durée entamée, sommes signées, version et horodatage du dernier paquet.

**16 807 flux synthétiques**, **100 842 reprises sérialisées** et **19 068 fermetures** ; la lecture continue et les reprises aux différents préfixes produisent les mêmes signatures. Un fragment qui commence à 23 h peut se fermer à minuit. Remettre à zéro à minuit ferait perdre un signal. En revanche une heure manquante ou un paquet déclaré invalide provoquent un reset ; le rejeu refuse une heure répétée ou rétrograde. Expiration vérifiée séparément.

Ce contrat couvre le découpage seulement, pas les entrées réelles, les agrégats du jour, le moteur TWIN ou l’authenticité d’un journal. Aucun poids ajusté, aucun score ou résultat de confirmation.