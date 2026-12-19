# Cotations Bitstamp : contrôle de réception non exécuté

Le [protocole](PROTOCOL.md) a limité la lecture à trois adresses publiques de l’archive de cotations BTCUSD, chaque premier jour UTC du deuxième trimestre 2019. Trois requêtes ont été lancées avec délai maximal 15 s et plafond 12 Mio.

| Date UTC | Résultat de la requête initiale | Archive contrôlable |
|---|---|---|
| 2019-04-01 | Timeout avant réception d’un en-tête ou d’un corps | Non |
| 2019-05-01 | HTTP 302, sans corps | Non |
| 2019-06-01 | HTTP 302, sans corps | Non |

Limite de l’essai : la commande initiale ne suivait pas les redirections, et le code retour 0 de curl sur les deux réponses 302 n’atteste aucun téléchargement. Ne pas prendre ces réponses pour un refus, pour un lien cassé, ni pour une observation du carnet. **0/3 archives inspectables, 0/72 origines qualifiées**, disponibilité non déterminée. Aucun test de signal, réserve inchangée.

Pour une reprise distincte : geler d’abord l’autorisation des redirections HTTPS du fournisseur, sans clé ni cookies, avec un plafond identique et en notant le code final et la taille. Si une redirection mène à un accès privé ou payant, arrêter. Ne pas lancer deux reprises concurrentes.
