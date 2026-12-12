# J+1 — Les annonces SPF seules demanderaient au moins 12 jours d'exposition

[Protocole](PROTOCOL.md) f5ac9a3. Précontrôle UTC réussi ; 20 éditions 2017–21 dont [quatre nouvellement qualifiées](../20261212_world_spf_cpi_train_2015_17/REPORT.md). Même TWIN, aucun poids ajusté, fenêtre depuis la première origine admissible.

| Jours admissibles par édition | Plafond oracle 2017–21 | Plafond 2020–21 |
|---:|---:|---:|
| 1 | 55,046 % | 56,718 % |
| 3 | 56,012 % | 57,846 % |
| 7 | 58,063 % | 59,626 % |
| 14 | 61,216 % | 63,012 % |
| 21 | 64,606 % | 66,775 % |
| 30 | 68,802 % | 70,666 % |

Premier passage de 60 % : **12 jours** par édition sur cinq ans (240 origines, **13,1 %**, et jusqu'à 105 corrections parfaites) ; **9 jours** sur 2020–21 (72 origines, **9,8 %**, 32 corrections). TWIN vaut respectivement 54,521 % et 56,317 %. Ce seuil est une borne d'exposition présupposant la connaissance de toutes les erreurs, **pas** une durée d'effet macro estimée ni une recommandation pour régler un modèle. Ouvrir plus de jours accroît mécaniquement le plafond. Sur la seule semaine après annonce, 60 % reste hors d'atteinte même pour l'oracle dans les deux lots. Pas de réserve, `python check.py` depuis racine des archives, aucune sortie par cas.
