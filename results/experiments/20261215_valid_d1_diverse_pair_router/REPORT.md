# VALID · La paire diversifiée passe de 60,46 % oracle à 55,40 % sans les réponses

1 096 cibles BTC J+1 (2019–21), 124 opportunités de remplacer TWIN. La paire amplitude + retour reste gelée ; à chaque jour le routeur voit ses marges et, pour la variante enrichie, ses performances sur les 30 cibles déjà closes. Entraînements chronologiques sur 123/172/200 désaccords, embargo de vingt jours. Aucun réglage d’après le lot de test. Test de mutation des étiquettes futures réussi.

| Bras | Précision équilibrée | Changements | Réparées / dégradées | Brier |
|---|---:|---:|---:|---:|
| TWIN | 55,103 % | 0 | 0 / 0 | 0,247491 |
| Marges seules | 55,398 % | 27 | 15 / 12 | 0,247475 |
| Marges + résultats récents | 55,287 % | 28 | 15 / 13 | 0,247500 |
| Commutation systématique | 54,515 % | 124 | 59 / 65 | 0,247659 |
| Oracle, réponses connues | 60,455 % | 59 | 59 / 0 | non évalué |

Le meilleur bras gagne **+0,294 point**, IC95 mois [−0,635 ; +1,235] ; 147/256 rotations mensuelles côté TWIN et budget appariés donnent un score égal ou meilleur. La mémoire récente ne ferme pas l’écart (202/256 témoins) ; en 2019 les deux routeurs dégradent TWIN, même si les écarts sont légèrement positifs en 2020/21. Aucun gain robuste ni 60 % de prévision. TWIN 55,103 % est le témoin local sur 1 096 jours, pas le score global sur 1 826 jours. Le prochain diagnostic utile sépare manque de budget de commutation et mauvais placement de ces changements.

Rejouer depuis le corpus avec `PYTHONPATH=. python check.py chemin/d1_budget_diversity/check.py chemin/menu_familles/check.py chemin/d1_rearmed_return_counts/check.py chemin/d1_signed_run_normal_form/check.py chemin/d1_extrema_timestamps/check.py` en environnement CPU mono-thread. Pas de prix ni de prévisions individuelles ; réserve fermée.
