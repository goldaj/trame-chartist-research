# Limite d'identification du routeur sans étiquettes

[Protocole](PROTOCOL.md) gelé au commit 38bac9f66be8171ab4f98c2f51cea1624e570c31. Quatre mondes exacts, 32 sélecteurs (16 par profil), 10 mélanges, fixtures PASS. Aucun fit marché.

| Profil X | Conditionnelle Y sachant X | Expert OLD | NEW | Routeur par profil | Oracle régime |
|---|---|---:|---:|---:|---:|
| 0 | 0 | 80 % | 20 % | 80 % | 80 % |
| 0 | 1 | 20 % | 80 % | 20 % | 80 % |
| 1 | 0 | 80 % | 20 % | 20 % | 80 % |
| 1 | 1 | 20 % | 80 % | 80 % | 80 % |

**Preuve.** Considérons deux processus ayant la même loi du préfixe observable X, et conditionnelles Y binaires inversées. Un sélecteur causal ne voyant que X (et éventuellement un hasard indépendant) a la même distribution de décisions dans les deux. Couplons les préfixes et le hasard, et choisissons Y'=1−Y. Avec classes équilibrées, BA=P(décision correcte) ; exactement une des deux décisions appariées est correcte. Donc BA_0+BA_1=1 et min≤1/2. Le calcul exhaustif sur deux profils et tous les 16 sélecteurs par profil vérifie l'identité en arithmétique entière (numérateur sur 50). Le meilleur pire cas vaut 50 % ; l'oracle renseigné sur le régime fait 80 %. Mélanger à 50/50 donne BA optimale observable 50 %, oracle régime 80 %. Les nombres sont propres à ce scénario construit, pas une borne du marché.

Conséquence opérationnelle : la ressemblance du vocabulaire des tokens n'assure pas la ressemblance du lien à la cible. Mesurer séparément la variation de P(X), l'orientation conditionnelle et la possibilité de les détecter à temps via labels antérieurs. Cette limite explique pourquoi un routeur par histogramme seul peut échouer même avec deux experts complémentaires, sans démontrer que l'échec BTC résulte exactement de ce mécanisme. Ne pas traiter la borne comme une preuve d'impossibilité. [Code et agrégats](metrics.json), exécution `node run.js`.
