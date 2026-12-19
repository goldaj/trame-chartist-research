# Une frontière ne doit pas raccourcir artificiellement une répétition

[Protocole](PROTOCOL.md) · [Code](replay.js). Deux rejeux `node replay.js` identiques. Dans **6 762/45 927** couples chemin/coupure (14,72 %), le maximum des longueurs déjà calculées dans chaque morceau est trop petit. Pour la coupe au milieu : 1 074/6 561, écart maximal 4 pas. Les coupures symétriques ont les mêmes comptes (1↔7 : 770, 2↔6 : 1 012, 3↔5 : 1 062). Le résumé qui retient aussi longueur et signe des suites aux bords a **zéro écart** sur tous les couples.

Exemple : huit signes positifs séparés en deux groupes de quatre donnent 4 avec les maxima isolés, mais 8 quand le suffixe et le préfixe sont rattachés. Les deux morceaux doivent être clôturés avant de composer. Un zéro met fin à la suite. C’est une vérification d’encodage pour une grammaire de rythme, pas une preuve de prévision, de compression réelle ou de profit. Aucun prix ni accès à la réserve.
