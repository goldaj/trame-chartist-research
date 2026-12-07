# D1-301 ADSRANGE — accès partiel à la source officielle

Suite de D1-300 sans hausse du budget. Un seul GET de l'archive officielle ADS, avec `Range: bytes=0-4095` et encodage identity. Pas de redirection ni de relance. Si 200 ou erreur, fermer sans lire le corps et ne rien réessayer. Si 206, exiger un Content-Range explicite commençant à zéro, de longueur au plus 4 Kio et cohérent avec le total déclaré. Lire au plus 4 Kio + 1 octet pour vérifier longueur et signature ZIP, sans aucune décompression ni conservation d'octets; empreinte du préfixe et métadonnées uniquement. Tester fixtures locales pour transport 200, 206 valide et plage incohérente. Rejouer le verdict JSON sans second appel.

Ne rien conclure sur les millésimes avant un test distinct des métadonnées de fin de fichier. Aucun accès à BTC, aucune lecture de valeurs, aucun backtest. Si plage ignorée, abandonner cette route large au profit de sources officielles découpées ou d'autres capteurs.
