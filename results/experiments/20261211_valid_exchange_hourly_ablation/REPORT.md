# VALID · ablation horaire de la rupture d’échange

Sur les 43 800 origines déjà prédites, enlever le champ de compte total donne **+0,052 point** face à CUT, 167 décisions réparées et 144 détériorées. Résultat positif après retrait de chacune des cinq années (de +0,048 à +0,056 point), mais **IC apparié [-0,015 ; 0,120] point**, borne inférieure corrigée -0,021 point. Contre durée seule : +0,034 point, 32 réparations contre 17 détériorations, borne corrigée -0,003. Le contrôle contre le token complet est également non concluant (9 réparations, 3 détériorations).

Le vrai point faible est la dépendance à TRAIN : +0,028 point en fenêtre courte, **-0,203 point avec extension 2012**, sous CUT dans chacune des ablations annuelles. Ni le retrait d’une année ni l’ablation d’un champ ne justifient de retenir ce bras. La recherche d’un meilleur découpage continue.

12 000 tirages sur 60 mois communs. Deux archives privées concordantes, seuil d’origine `p > prior`, réserve fermée, aucun refit. Rejeu `python research/trame_parallel/valid_exchange_hourly_ablation.py`.