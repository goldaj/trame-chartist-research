# BTC en or : la dissociation de forme est trop rare

348 origines communes 2021, **56,651 %** pour TWIN. La fin de la fenêtre tombe dans des tiers extrêmes opposés **une seule fois** (0,29 %). TWIN avait déjà raison ; le vote relatif crée une erreur (**56,368 %**) et les deux autres votes ne changent rien. Même avec un oracle du masque, aucun gain global. PAXG retardé de 24 h produit deux activations disjointes, dont une réparation par son vote ; pas de portée confirmatoire.

Le désaccord binaire des rendements finaux déclenche 25 fois, sans recouvrement avec la dissociation de forme. **57,548 %** sur les mêmes 348 jours, 9 réparations/6 dégâts, mais IC95 % du gain [−0,843 ; +2,578] points. Sur la référence globale 1 826 jours avec repli TWIN, **54,715 %** pour ce vote ; au plus 55,275 % si toutes les erreurs de sa zone étaient corrigées. Il ne valide pas la grammaire des tiers. PAXG est ici un marché distinct en USDT, pas l'or spot USD.

Contrôles UTC, continuité des fenêtres, empreintes et fixtures d'alias terminal et de translation du niveau log passés. Pas d'ajustement, ni de prix par cas, ni de lecture de la réserve. Reproduction : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 60 python d1_gold_endpoint_dissociation.py TWIN.npz DOSSIER_BTCUSDT DOSSIER_PAXGUSDT`.
