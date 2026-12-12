# Le corridor récent appartient à la famille SLOPEBAND

[Protocole](PROTOCOL.md) · [Code](check.mjs) · [Agrégats](METRICS.json). [H1-686 SLOPEBAND](../20261208_s3r_exotic_slopeband/REPORT.md) et le [corridor récent](../20261212_h1_slope_corridor_overlay/REPORT.md) ferment tous deux quand les bandes n’ont plus de pente commune. Ils diffèrent sur la fenêtre d’observation, la tolérance initiale et le réancrage ; on ne les traite pas comme un nouveau mécanisme canonique sans argument indépendant.

À tolérance et contexte identiques, **0** différence sur **3 344 premières fermetures**, puis **128 divergences de suffixe** sur **6 561 chemins**. Sur `[0,-1,-2,-1,0,-1,-2,-3,-4]`, repartir du point déclencheur donne la frontière au pas 4 ; partager le point précédent ajoute une fermeture au pas 7. Le réancrage n’est donc pas un alias exact des sorties, mais reste classé comme variante de la même famille. Le test de tolérance à une suppression n’a pas été exécuté sur historique et n’entre pas au registre.

**Compteur canonique inchangé** pour cette série. Résultats de marché d’origine et protocoles inchangés. Rejeu `node check.mjs`, aucun cours, ajustement ou réserve.
