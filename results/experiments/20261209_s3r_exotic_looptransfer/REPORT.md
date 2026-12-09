# H1-793 LOOPTRANSFER · Une géométrie transporte mieux que ses marges seules

**Sur les 36 640 heures appariées**, apprendre les trajectoires sur Bitstamp et relire le même modèle sur Binance donne **56,096 %**. Le même transfert sans aire donne **55,998 %** : écart **+0,098 point** (IC95 % par mois **+0,019 à +0,179** ; borne inférieure corrigée du panier sur ce support +0,002 point). Mais CUT reste à **56,150 %** sur les mêmes heures et le témoin sans aire a un meilleur Brier. L'écart avec CUT est **−0,054 point**, IC95 % **−0,179 à +0,075**. Ce volet ne valide donc ni un nouveau meilleur modèle ni un gain global.

| Source des caractéristiques TRAIN → prévision | H+1 apparié | Brier apparié |
|---|---:|---:|
| CUT (référence) | 56,150 % | 0,245157 |
| Bitstamp → Binance, avec aire | 56,096 % | 0,245124 |
| Bitstamp → Bitstamp, avec aire | 56,081 % | 0,245115 |
| Binance → Binance, avec aire | 56,019 % | 0,245112 |
| Binance → Bitstamp, avec aire | 56,048 % | 0,245110 |
| Bitstamp → Binance, marges seules | 55,998 % | 0,245105 |

Les quatre aires ont chacune le même signe sur les deux places dans **48,29 %** des fenêtres ; par clause, **82,23 %** des signes concordent. 262 décisions diffèrent du transfert sans aire et 284 du même entraînement appliqué à Bitstamp. Avec toutes les 43 800 origines, le transfert donne **55,669 %**, CUT 55,714 % ; la borne corrigée contre les marges n'est plus positive. On ne compte ni Binance comme une seconde histoire indépendante, ni BTC/USDT comme synonyme de BTC/USD : changer la place et la devise arrive ensemble. La direction à prédire reste celle de Bitstamp.

37 674 fenêtres communes, 36 640 ajustées après embargo de 20 heures et 720 exemples. Les autres gardent CUT. 53 archives Binance vérifiées, aucune barre invalide sur ce contrôle ; preuve de provenance dans les métriques. Invariance causale de la géométrie et décodeur égal à Ridge standard lorsque la place n'est pas changée. Réserve 2022–26 fermée.

[Protocole](PROTOCOL.md) · [Métriques et empreintes](metrics.json) · [Script](../../../research/token_grammar/looptransfer_h1_793.py). Depuis la racine : `PYTHONPATH=$PWD/deps:$PWD:$PWD/research/token_grammar OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python research/token_grammar/looptransfer_h1_793.py exotic793/a`. Deux sorties métriques et deux archives privées identiques octet pour octet ; aucun prix ni trajectoire par observation publiée.
