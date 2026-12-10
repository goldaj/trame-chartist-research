# GRAM — ne pas confondre rang grossier et ordre inconnu

Sur **16 384 mots** de sept lettres à quatre niveaux, énumération exacte des **604 800 ordres fins compatibles** avec les regroupements. La fermeture simultanée est impossible dans 5 818 mots, possible ou impossible selon le départage dans 10 548, et présente pour tous les départages dans **18 seulement** ; même pour ces 18, **aucun instant n'est unanimement déterminé**. Un départage arbitraire par ordre d'arrivée déclarerait 1 548 clôtures, mais c'est une convention, pas un prix observé.

La règle à quatre rangs reste incapable de fermer exactement dans les données qu'elle reçoit. Le nouveau contrôle distingue ça d'un modèle d'observation où des prix distincts auraient été arrondis au même rang : l'ordre latent est alors incertain. Pour des bougies réelles, conserver un état explicite « ambigu » plutôt que construire un faux ordre par l'horloge.

Chaque nombre de raffinements a été vérifié contre le produit des factorielles des multiplicités. Deux exécutions identiques ; `node research/trame_parallel/gram_coarse_mirror.js`. Aucun prix, aucun fit, aucun score BTC.
