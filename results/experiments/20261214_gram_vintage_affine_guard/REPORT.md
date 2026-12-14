# GRAM — un changement d'échelle peut inverser une innovation si on mélange les éditions

Si trois observations partagées identifient un ajustement y=αx+β, α>0, alors revenir à l'ancienne échelle ou calculer le signe au sein du nouveau bulletin donne exactement le même signe. Sur **182 952** fixtures affines, aucun écart entre ces deux méthodes, tandis qu'un raccord ancien→nouveau modifie 43 568 signes, dont **20 496 inversions strictes**. Ces proportions ne représentent pas la fréquence des révisions macro réelles. Exemple : −4,−3,−2 devient −9,−8,−7 et le mois nouveau vaut −6 ; le raccord prétend une baisse (−6 vs −2), le bulletin montre une hausse (−6 vs −7).

Deux ancres distinctes fixent l'affine ; la troisième sert de contrôle, pas de preuve générale. Les ancres constantes, une pente négative, et une troisième ou quatrième ancre incompatible sont rejetées dans les tests. Pour des chiffres publiés arrondis, l'égalité rationnelle exacte peut être trop stricte : qualifier séparément une tolérance ou des intervalles avant de l'utiliser sur une vraie édition.

Le token correspond à **la nouvelle publication**, sans réécrire le passé. Si l'hypothèse affine ne tient pas, le mouvement au même millésime et les révisions d'observations communes restent deux champs distincts. Aucune valeur prédictive déduite. Reproduction : `python gram_vintage_affine_guard.py`.
