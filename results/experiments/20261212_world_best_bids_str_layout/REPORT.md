# WORLD — 1 090 chaînes alignées, seconde plage non vérifiée

Première plage 206 exacte 0–16 383 : **1 090** chaînes XDR complètes, toutes de **sept octets** ; aucune ne correspond à la forme ISO date-heure du test, aucune n’est numérique ASCII pure. Cela n’identifie pas la colonne ni l’instrument. Si ce pas de 15 octets s’appliquait à ses 14 008 241 objets, la colonne suivante commencerait à l’offset **210 123 645**. Le second accès, demandé 240 octets avant cet offset, a expiré dans l’ouverture de la connexion : aucun octet lu ni offset validé pour cette plage. Ne pas traiter la longueur constante du début comme preuve du reste.

Reproduction : `python check.py`, HTTP Range (16 Kio réellement lus). [Protocole](PROTOCOL.md). Tant que l’offset ou un lecteur continu n’est pas validé, pas de qualification causale, pas de données de prix ni de score publié.
