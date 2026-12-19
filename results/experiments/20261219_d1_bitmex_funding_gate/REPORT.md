# Financement BitMEX XBTUSD : pilote de source, données non reçues
[Protocole](PROTOCOL.md) · [Vérificateur](gate.js). La [documentation BitMEX](https://docs.bitmex.com/api-explorer/get-funding.html) distingue le marché public XBTUSD du compte. Le [centre d’aide](https://support.bitmex.com/hc/en-gb/articles/5903013223837-What-are-the-Trading-Fees-and-where-can-I-see-what-I-ve-paid) documente la grille de paiement à 04 h, 12 h, 20 h UTC et la distinction historique prévu/réglé. Le [blog officiel de 2021](https://www.bitmex.com/blog/five-years-ago-the-perpetual-swap-was-born-everything-changed) confirme le pas de huit heures pour XBTUSD. La date de règlement ne prouve pas l'heure historique de réception/affichage du taux.

La requête publique bornée 1–8 novembre 2021 n'a pas renvoyé de données dans le lecteur web utilisé. Pas d'interprétation comme refus HTTP ou absence d'archive. Le contrôle synthétique de 21 cases passe et rejette trou, doublon et mauvais type; il ne qualifie pas la source elle-même. Retenter éventuellement une fois via le client cloud et la même requête, après une minute ; aucun contournement de refus. Pas de score, ni taux brut, ni réserve.

## Retentative unique, 19 décembre 02 h 58 Strasbourg

La même requête publique bornée depuis le cloud a renvoyé **HTTP 403**. Aucun fichier de données accepté ; les quatre contrôles synthétiques passent toujours. On arrête cette voie sans contournement : ce résultat décrit l’accès depuis le client utilisé, pas l’existence de l’archive. Aucun backtest ni score.
