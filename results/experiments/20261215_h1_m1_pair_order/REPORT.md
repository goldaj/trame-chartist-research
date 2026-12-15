# H1 · L’ordre à deux minutes améliore le témoin, pas CUT de façon robuste

- **2020, 8 759 heures** : CUT 56,825 % ; sans ordre 56,853 % ; ordre réel **56,903 %** (24 réparations, 18 dégâts ; +0,077 point vs CUT, IC [−0,048 ; +0,208]) ; témoin permutation 56,794 %. Brier du témoin légèrement meilleur que celui de l’ordre réel.
- **2021, 8 759 heures** : CUT **53,813 %** ; sans ordre 53,766 % ; ordre réel 53,777 % (13 réparations, 16 dégâts ; −0,036 point vs CUT) ; témoin 53,617 %. L'écart à la permutation seule surévalue le signal : le témoin introduit des erreurs et le CUT intact fait mieux. Les IC face au témoin incluent zéro aux deux périodes.

Le modèle ne lit que les paires terminées, et la permutation garde chaque somme de paire, pas l’ordre interne. Unité inchangée et couverture publiée (8 755/8 754 heures qualifiées). Rejouer depuis le checkout TRAME avec `PYTHONPATH=. python check.py`, archives Bitstamp minute 2019–21 et référence CUT gelée ; un thread CPU. Aucun prix ou résultat par date, aucune réserve.
