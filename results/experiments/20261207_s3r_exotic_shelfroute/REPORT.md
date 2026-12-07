# H1-275 — SHELFROUTE : le fichier reste non qualifié

Le [lien officiel gratuit](https://docs.tardis.dev/historical-data-details/bitstamp) a renvoyé un HTTP 302 vers HTTPS. Le chemin de fichier annoncé correspond, mais l'autorité de destination n'est pas couverte par le contrôle du domaine `tardis.dev`. Une query est présente ; ni sa valeur, ni le chemin intégral, ni l'hôte non vérifié ne sont publiés. La redirection n'a pas été suivie : aucun corps lu et aucune donnée de carnet reçue.

Les fixtures rejettent notamment HTTP, domaine préfixé trompeur, port non standard et information utilisateur. L'absence de provenance vérifiée n'implique pas que la destination soit malveillante. Ne pas répéter le même appel ; seule une confirmation d'un domaine de distribution par le fournisseur, ou une source indépendante officiellement ouverte, débloquera cette piste. Ce n'est pas un blocage de la recherche horaire.

Protocole `e0e537d73911c365e0a05ecf3c3febd1bd2d4e65`. Code `research/s3r_exotic/shelfroute_h1_275.py` ; commande `python -m research.s3r_exotic.shelfroute_h1_275 --out exotic275`. [Statut et empreintes](metrics.json). Aucun fit ni réserve.
