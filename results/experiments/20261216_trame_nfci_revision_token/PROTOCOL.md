# NFCI : distinguer la révision publiée du nouveau mouvement

**Qualification et protocole, pas un score.** Pour une publication r dont la dernière semaine de référence est t, noter x(t,r) le NFCI communiqué pour t. À la parution, observer séparément :
- le **mouvement dans le nouveau millésime** M = x(t,r) − x(t−1,r) ;
- la **révision d'une même semaine** R = x(t−1,r) − x(t−1,r−1).
La différence des deux dernières valeurs vedettes S = x(t,r) − x(t−1,r−1) vaut M+R lorsque les semaines de référence sont réellement consécutives. Ne pas traiter S, M et R comme trois informations indépendantes. R est disponible après r, jamais au vendredi de la semaine révisée. Une valeur finale rétroactive ne peut pas la remplacer.

## Provenance et critères d'arrêt

La [FAQ Chicago Fed](https://www.chicagofed.org/-/media/publications/nfci/nfci-faqs-pdf.pdf) indique l'horaire habituel du mercredi 8 h 30 ET pour les données du vendredi passé, décalé au jeudi selon les jours fériés. Le [catalogue ALFRED du NFCI](https://alfred.stlouisfed.org/series?seid=NFCI) est un point de départ pour les millésimes. La [Chicago Fed](https://www.chicagofed.org/publications/blogs/chicago-fed-insights/2020/nfci-revisions) traite spécifiquement la révision T−1 comme une information possible sur les conditions financières ; elle signale deux semaines manquantes dans l'archive de son étude, et que le VIX est un des composants. Son analyse de volatilité ne valide pas une direction BTC. La rubrique [changes as of April 2021](https://www.chicagofed.org/research/data/nfci/current-data-aws) justifie de qualifier cette rupture avant d'utiliser R sur des semaines voisines : les révisions méthodologiques ne sont pas un choc de marché.

Pour chaque paire de publications pré-2022, confirmer date, continuité de la semaine, modèle/convention comparable et deux observations t−1 explicitement visibles. Refuser les doublons, les joins par date de référence, les paires non consécutives, et ne pas imputer zéro aux révisions non observées. Conserver séparément le calendrier standard et l'heure effectivement attestée. À défaut d'heure mais avec jour de publication attesté, ne considérer que les origines UTC après la fin de ce jour à New York. Pas de test H+1 autour d'un horaire supposé. Exclure les ruptures non qualifiées au lieu d'imputer.

## Comparaison prévue à J+1

1. Vérifier le registre, geler les origines TWIN et le plan chronologique TRAIN/MONITOR avant d'inspecter les scores. Réserver 2022–2026 fermé.
2. Sur les mêmes origines et à budget de modèle identique, comparer TWIN seul, TWIN + signe de M, TWIN + signes conjoints M/R, et contrôle TWIN + signes de M et du R de la publication précédente. Fixer la représentation zéro distincte ; tester si l'ajout de R améliore la correction des erreurs plutôt que son simple niveau ou le calendrier de diffusion.
3. Premier test : une seule prévision quotidienne éligible par publication. Pas de pseudo-réplication des dates par remplissage hebdomadaire. Documenter couverture, bascules justes et fausses, balanced accuracy sur les mêmes origines et incertitude par blocs de semaines. Tester le VIX déjà observable comme contrôle de redondance s'il existe sur les mêmes dates, sans sélection sur MONITOR.
4. Si les deux versions de t−1 ne sont pas qualifiées ou si les origines couvrent trop peu de semaines pour établir le split et les contrôles, publier l'audit sans score.

Aucun millésime numérique n'a encore été qualifié par cette expérience. Aucun score, aucune décision de marché.
