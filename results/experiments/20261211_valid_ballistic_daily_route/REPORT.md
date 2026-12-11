# D1-1116 : audit du routage par fermeture

Sur les 1 826 jours exploratoires, la correction locale fait **29 corrections et 26 dégradations**, écart **+0,119 point** contre TWIN, IC95 % apparié par mois **[−0,523 ; +0,753]**. Sans 2021, l’écart devient **−0,087 point**. Pas de gain établi.

Sur le même masque des fermetures, la deuxième collision transparente est derrière de 0,305 point IC95 % [−0,063 ; +0,675], et le premier choc de 0,297 point [−0,061 ; +0,670]. La direction brute est encourageante contre les témoins, mais aucun intervalle n’est strictement positif. Ne pas promouvoir le candidat.

`check.py` s'est arrêté sur le contrôle des 55 désaccords parce qu'il utilisait 0,5. `check_v2.py` applique le seuil `prior` gelé de TWIN et reproduit les 55 cas. Deux calculs concordants, aucun accès à la réserve ni export de prévisions individuelles.