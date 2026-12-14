# VALID · Une minute d’avance change 18 % des signes horaires

Sur les **8 760 mêmes heures** de 2021, déplacer le bloc d’une minute vers le passé inverse **1 573** signes du rythme croisé (**18,0 %**) et **158** directions prédites au coefficient gelé. Déplacer de cinq minutes inverse **3 357** signes (**38,3 %**) et change **332** directions. Le score initial 53,727 % devient 53,660 % puis 53,613 % ; les trois restent sous CUT 53,807 %. Ne pas sélectionner un décalage d’après ces écarts.

À J+1, 11/365 signes s’inversent à une minute et 32/365 à cinq ; aucune décision ne change car le coefficient déjà retenu était nul. Les ensembles de données restent complets aux mêmes origines. La rotation *à l’intérieur du même bloc* renverse exactement le signe dans la vérification, mais ne correspond pas au déplacement réel de l’horloge, qui remplace des minutes.

Même précontrôle UTC local à J+1 et mêmes marges avant prévision, seulement augmentées de 1/5 minutes. Comparaison sans réajustement, aucune donnée réservée ni mesure de latence de réception. `OPENBLAS_NUM_THREADS=1 python run.py 3600 TRAME_DATA` et version 86400 · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).