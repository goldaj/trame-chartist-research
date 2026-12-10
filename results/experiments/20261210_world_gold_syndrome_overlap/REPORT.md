# WORLD · La fréquence ne suffit pas à reconnaître les mêmes fenêtres

Les empreintes coïncident presque aussi souvent avec la trajectoire PAXG lissée qu’avec l’original, mais seulement **621 fenêtres** sont communes : **33,6 % de l’union**. L’intersection descend à **524** en inversant l’ordre du PAXG (27,3 % de l’union). Le BTC/USDT mène à **617** fenêtres en commun (33,2 %). Ces agrégats font la différence entre stabilité du nombre de tags et stabilité de leur emplacement. Ils ne mesurent pas la prévision BTC. Les fenêtres se chevauchent ; pas d’intervalle naïf par heure.

Mêmes 11 462 fenêtres, deux sorties identiques. Rejouer : `PYTHONPATH=. python research/trame_parallel/world_gold_syndrome_overlap.py`.
