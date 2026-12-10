# GRAM · OPPOSITION-JOINTE

Le moment et le cumul peuvent inverser ensemble leur signe sans cesser de s’opposer. Pour `0,+,−,−,+`, un signe latent + à la première place donne cumul +1 et moment −4 ; un signe latent − donne −1 et +4. La robustesse de chaque signe séparément échoue. Cette garantie ne porte que sur les deux signes latents discrets, pas sur un remplacement continu qui inclurait zéro ou mélangerait des amplitudes.

Vérifié contre toutes les affectations sur **32 805** préfixes : **1 132** mots ferment avec la règle jointe contre **1 060** avec la double garde marginale, dont 72 ferment seulement avec le test joint. Les moments extrêmes sont calculés en triant les poids pour un nombre fixé de signes positifs, pas en brute force lors du test analytique. Rejouer : `node research/trame_parallel/gram_jointmoment.js`. Deux sorties identiques ; aucun marché ni ajustement.
