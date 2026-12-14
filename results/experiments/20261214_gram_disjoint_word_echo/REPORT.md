# L’écho d’un mot de deux lettres crée un front que l’anagramme ne reproduit pas

Sur **6 561 trajectoires ternaires de huit pas**, la fermeture exige un mot répété dans le même ordre, sans chevauchement avec l’ancienne occurrence. Elle émet sur **3 414** chemins, contre **4 590** si l’on permet l’ordre inverse, et **5 352** si l’on ne contrôle que la dernière lettre. L’anagramme change l’instant ou le statut de la fermeture 1 944 fois (29,63 %).

À histogramme global, deux dernières lettres et front de l’anagramme identiques, le front strict diffère dans **507 classes sur 765**. La signature du pont entre les occurrences est non nulle sur 2 392/3 414 émissions. Au même front strict, elle contredit le signe net du préfixe 648 fois et le signe de la dernière lettre 848 fois. La symétrie par miroir et la conservation des premières fermetures lors d’un changement du suffixe ont passé les assertions.

Le découpage est donc sensible à l’ordre et la lettre n’est pas une simple copie du dernier mouvement. Cela ne démontre ni couverture élevée avec une vraie série autocorrélée, ni avantage BTC. Transfert : fixer une fenêtre de huit pas et l’alphabet sur TRAIN, comparer le pont et les témoins à front identique, conserver le repli en l’absence de clôture et séparer couverture des émissions et erreurs accessibles.

[Protocole](PROTOCOL.md) · [Code](check.py) · [Comptes](metrics.json). `python check.py`, moins d’une seconde ; aucune donnée de marché.