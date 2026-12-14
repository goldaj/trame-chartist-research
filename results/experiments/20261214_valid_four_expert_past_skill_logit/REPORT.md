# VALID : le succès récent ne suffit pas à prévoir la prochaine correction

Les quatre experts conservent 19 591 désaccords horaires et 799 quotidiens sur lesquels tester le routeur. Le gain de prévision récent (retours clos avant l'origine, demi-vies 7/30 jours) améliore le correcteur horaire par rapport au même logit sans historique, mais **54,248 %** reste sous **55,964 % CUT**. À J+1, **51,468 %** contre **52,743 %** sans historique et **55,062 % TWIN**. Les AUC pour distinguer réparations et dégradations valent **0,532 H** et **0,483 J** avec historique. Le témoin qui réassigne les historiques est encore moins bon, mais cela ne démontre aucun gain face à la stratégie de ne pas basculer.

La règle demeure libre à chaque prévision : c'est l'information de choix qui manque, pas un droit de changer plus fréquent. Les hyperparamètres ne sont pas choisis d'après MONITOR, réserve fermée. Afficher les intervalles en blocs et toutes erreurs introduites, ne pas promouvoir le candidat.
