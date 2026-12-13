# WORLD · Le taux négatif BoJ n'a pas une seule horloge

La Banque du Japon a annoncé à **03 h 38 UTC le 29 janvier 2016** un taux de −0,10 % sur la tranche de réserves concernée, pas sur tous les dépôts. La réunion avait fini sept minutes avant. Le communiqué de décision et la synthèse économique ont la même heure : ils ne constituent pas deux épisodes indépendants. Dater l’information à minuit UTC l’antidate de **3 h 38**. [Communiqué d'époque et calendrier](https://www.boj.or.jp/en/mopo/mpmdeci/mpr_2016/k160129a.pdf)

| Champ | Disponibilité / sens de la date |
|---|---|
| Décision et régime annoncé | Publication indiquée à 03 h 38 UTC. Première grille strictement ultérieure : 04 h H+1 ; 30 janvier 00 h J+1. Réception effective non attestée. |
| Régime en application | Prévu dès la période de réserves commençant le 16 février au Japon. Ce calendrier était connu dès janvier ; ce n’est pas une deuxième surprise. |
| Transactions interbancaires négatives | Le discours du 7 mars atteste qu’il n’y en a pas eu le 16 sur le marché overnight non garanti et qu’il y en a eu à partir du 17. On ne dispose pas ici de la publication d’époque du premier chiffre ni de la réception des transactions : occurrence ≠ disponibilité. [Discours et détail du marché](https://www.boj.or.jp/en/about/press/koen_2016/ko160307a.htm) |
| Détails nouveaux du procès-verbal | Embargo au **17 mars 23 h 50 UTC**, 48 j 20 h 12 après l'annonce ; première grille suivante au 18 mars 00 h UTC pour les deux horizons. Aucun texte nouveau à réinjecter en janvier. [Procès-verbal officiel](https://www.boj.or.jp/en/mopo/mpmsche_minu/minu_2016/g160129.pdf) |

Proposition de token : séparer `annonce_publiée`, `date_d'effet_prévue`, `état_effectif` et `marché_observé_disponible`. Ne pas remplir le dernier champ à la date effective ni avec une déclaration rétrospective. Étape suivante pour un panel : archives journalières du call rate et preuve de leur première diffusion, puis témoins calendrier seul sur des événements indépendants. Ici un seul épisode, aucun prix, aucun score ni fit, réserve fermée. [Protocole](PROTOCOL.md) · [Code](replay.mjs) · [Agrégats](metrics.json).
