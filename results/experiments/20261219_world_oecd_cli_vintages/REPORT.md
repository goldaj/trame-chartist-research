# CLI américain OCDE : filtre de millésime non qualifié

[Protocole antérieur](PROTOCOL.md) · [FAQ OCDE sur les révisions](https://www.oecd.org/fr/data/insights/data-explainers/2024/04/composite-leading-indicators-frequently-asked-questions.html) · [API et sélection de la structure](https://www.oecd.org/fr/data/insights/data-explainers/2024/09/api.html)

L’OCDE documente des éditions successives du CLI et explique pourquoi la copie courante ne reconstitue pas les chiffres initialement disponibles. L’accès statique au visualiseur ne donne pas les dimensions exactes de sélection. Le lecteur web n’a pas rendu la structure SDMX ; l’essai sur le cloud a ensuite expiré à la connexion, avant lecture de structure :

```sh
curl --silent --show-error --fail --proto '=https' --max-time 12 \
  --max-filesize 3000000 \
  'https://sdmx.oecd.org/public/rest/dataflow/OECD.SDD.STES/DSD_STES_REVISIONS@DF_STES_REVISIONS/4.0?references=all' \
  -o structure.xml
# curl (28) Connection timed out after 12001 milliseconds
```

**0 des 3 observations qualifiées.** Aucune valeur ni édition de la réserve n'a été récupérée. Aucun filtre de millésime n'a été vérifié et aucune date ou heure de publication exacte n'est attestée ici. C'est une limite de cet accès, pas une preuve d’absence d’archives. Pas de requête de données globale, pas de réessai périodique du même accès, pas d’entrée dans TRAME avant de trouver un export garantissant à la fois les mois observés et les millésimes avant 2022. Aucun score de marché.
