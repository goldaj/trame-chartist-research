# Protocole gelé — H1 first-hit vs terminal
Hypothèse : la direction du premier franchissement ±1 BTC preneur, perdue dans le solde de fin de minute, ajoute de l’information directionnelle que ne donne pas une exposition de même âge aux mêmes trades. Suite de [GRAM](../20261213_gram_binance_intraminute_first_hit/REPORT.md), distincte de l'aire. Pas une source indépendante de Binance ; archive d’événements, latence réelle non établie.

Douze jours 2019 déjà reçus, liste ci-dessous, maximum un par mois ; le 3 janvier, le 25 juillet et le 3 octobre étaient déjà inspectés dans d'autres explorations. TRAIN janvier–juin ; MON juillet–décembre ; échantillon de convenance, surtout des jeudis ; ni réplication indépendante ni capacité suffisante pour conclure à 60 %. Aucun accès 2022–26. Origines 01:00–23:00 UTC par date, dernière minute clôturée à origine−5 min, douze minutes, zéro imputé interdit. Même cible H+1 native et même fenêtre pour tous. CUT au seuil prior natif. Prédicteur par bras = offset logit(CUT)−logit(prior) + un seul coefficient ridge (pénalité quadratique 2, pas d’intercepte), fit TRAIN puis gelé. Moyen des 12 signes ternaires : premier passage réel, solde terminal ±1 BTC et premier passage reversé (ordre des trades renversé au sein de chaque minute, volume et fenêtre inchangés). Contrôles : CUT seul et règle d’invariance du solde sous inversion ; score BA au seuil 0, corrections utiles/nuisibles, contraste apparié réel−terminal et réel−inversé en IC95 % par bootstrap de journées (2000, graine 1213, descriptif avec six blocs). Aucun choix de seuil sur MON. Une règle convaincante doit au moins battre CUT et les deux témoins ; sinon aucune promotion. Pas de prix ni de prévisions par cas. Monofil CPU, 60s maximum par exécution, deux replays.

CUT privé SHA-256 `ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546`. SHA-256 des fichiers d’archives préexistants (identité locale ; le checksum officiel n'est pas affirmé pour les douze) :
```
c3df0633afde76b37bfd160e76cb752612d3095b5a04ffd31802c41cfb2db166  BTCUSDT-aggTrades-2019-01-03.zip
172ced9519cc02fcd6d8ee11c6577871ba995ef25297490739b01a1e82fa974e  BTCUSDT-aggTrades-2019-02-07.zip
82bba5919eb43f49a39308c03b557becacb5030e9f1e459afd229bf36ea393dc  BTCUSDT-aggTrades-2019-03-07.zip
3b8b6f3cc53595a40e8f33f1e804101fd4d74991a482f9ae464c83aa8dc6a58a  BTCUSDT-aggTrades-2019-04-04.zip
7264c3883feee7a378370ee01000881304c0ee6c18702e6bc5c38b9f5c43c0c8  BTCUSDT-aggTrades-2019-05-02.zip
07423eb52ce7aa2ea6c53ea0524b5d6f75e949ed88a25cb24a01ce28180b61b2  BTCUSDT-aggTrades-2019-06-06.zip
f342b627727faf31ba62a7920cf48c9fe0febae7595eab6d993cae11ff63d790  BTCUSDT-aggTrades-2019-07-25.zip
f2a8c1cfc8d0ba7c21238e929b44a7a4e08d3938688484384b818b3dbf3bda24  BTCUSDT-aggTrades-2019-08-01.zip
c403ed7192e0b6b0ebdbf92fef86da42919bf2cd118fec9f98f1fb38aaffe857  BTCUSDT-aggTrades-2019-09-05.zip
f35e2c72d77a0dbc81b1ce9e168a1ec5f02033eee5c6b0aca16b613d8e152bd4  BTCUSDT-aggTrades-2019-10-03.zip
22dfb082414527a43bccd5605415a0559414506833632ceec4f93b6d425bf46a  BTCUSDT-aggTrades-2019-11-07.zip
98c5cec5bed6ec84c5c617f1441c947d4f6f7fc5c246ae395b1549259ab1636c  BTCUSDT-aggTrades-2019-12-05.zip
```
