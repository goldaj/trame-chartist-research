# H1-250 CORRECTIONPORT : pénaliser les corrections redondantes

**55,499 %** sur 43 800 origines H1 2017–21, contre **55,714 %** pour CUT. Écart -0,215 point, intervalle 95 % apparié mensuel [-0,366 ; -0,076]. Contrôles : Ridge simple 55,516 %, moyenne des corrections 55,668 %. Brier 0,245502 contre 0,245642 pour CUT. 1331 décisions modifiées (masse 3,042 %) : 631 erreurs corrigées et 700 réponses justes perdues. 16/59 mois ajustables au-dessus de CUT. Gain et seuil 60 % non établis.

Douze prédictions consécutives gelées, empreintes vérifiées, score jamais utilisé pour sélectionner une entrée. Le modèle apprend seulement sur des probabilités qui existaient à la date d'origine et sur des labels antérieurs à l'embargo de 20 h. Un second terme quadratique amortit les canaux qui contredisent CUT ensemble ; pas d'intercept. Contrôle : la fixture aux deux perturbations redondantes atténue le déplacement et laisse CUT inchangé quand la correction est nulle. Rejeu exact des métriques et de l'archive privée, aucun prix ni prévision horaire publié.

Diagnostic distinct : au moins un candidat diffère sur 8662 heures, couvrant 4219 erreurs de CUT. Le **plafond d'un oracle** qui connaîtrait d'avance les bonnes réponses et les remplacerait sans erreur serait 65,213 %. Ce n'est pas une prévision, ni un protocole autorisant à connaître le futur.

[Protocole avant exécution](https://github.com/goldaj/trame-chartist-research/blob/ee545407181603cf04dee2445faad8f8d80d1b55/research/s3r_exotic/PROTOCOL_250_CORRECTIONPORT.md). Rejouer avec CUT54 et les douze archives privées épinglées : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_exotic.correctionport_h1_250 --out exotic250`. Réserves 2022–26 fermées ; pas d'ordres ni extrapolation de rentabilité.
