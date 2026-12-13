# VALID · Le seuil d’aire n’est plus un alias dès huit pas

Pour trois déplacements cardinaux, au plus deux des trois paires sont perpendiculaires. La double aire retirée par la corde a donc une amplitude **≤2**, vérifiée sur les 64 triplets. Une double aire absolue >2 garantit la robustesse, mais le seuil n'est pas nécessaire : parmi les boucles d'aire absolue deux, **88/2 016** à huit pas et **1 408/26 320** à dix restent robustes. Zéro à quatre ou six pas. Le calcul local et le retrait effectif concordent sur 349 632 contrôles non nuls.

Exemple à huit pas : est, est, ouest, nord, nord, sud, ouest, sud. Double aire +2, signe strictement préservé à chaque suppression autorisée. En revanche **640 mots à huit et 8 960 à dix** ont une robustesse différente quand on change l'ancre de la même boucle, alors que l’aire reste fixe : les sommets de départ et de fin sont protégés par définition. Ne pas traiter la robustesse comme une propriété intrinsèque indépendante du choix d'origine. Un éventuel pilote doit garder cette origine explicite et comparer à un témoin qui sait à la fois l’aire, la durée et les sommets protégés.

Aucun prix, modèle ni gain prédictif ; ce contrôle n’annule pas l’équivalence démontrée à six pas. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Mesures](metrics.json).
