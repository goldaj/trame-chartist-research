# Un corridor de pentes ferme le token quand aucune pente ne convient encore

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). Au fil des points, la zone de pentes compatibles rétrécit. Le segment finit au point précédent quand elle devient vide, mais **le token ne paraît qu’au point qui révèle la rupture**. Le côté par lequel la zone est devenue vide est la lettre, pas le signe de variation de la journée.

Sur **6 561 chemins synthétiques**, 3 344 ferment au moins un token. À durée, déplacement et variation totale identiques, **37 groupes sur 45** permettent plusieurs mots. Même avec les **mêmes frontières** ajoutées au témoin, **112 groupes sur 219** gardent plusieurs lettres. Exemple : `[0,1,1,0,-1,-2,-3,-4,-5]` et `[0,-1,-2,-3,-2,-2,-3,-4,-5]` finissent à −5, parcourent tous deux sept unités et révèlent leur unique frontière au pas 5, mais par des côtés opposés. Les **59 049 préfixes** ne changent pas en ajoutant la suite ; le reflet conserve les frontières et inverse les lettres.

Le prochain test réel doit normaliser la tolérance avec une échelle passée, dater la lettre à sa révélation et comparer la même horloge sans lettre. Le comptage synthétique ne constitue ni une fréquence de marché ni une prévision. Rejeu : `node check.mjs`, aucun cours, ajustement ou réserve.
