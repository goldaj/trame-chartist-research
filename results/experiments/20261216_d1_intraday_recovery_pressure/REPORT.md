# J+1 — 60,26 % exploratoires en 2020, 51,42 % en 2021

Une heure close donne un point dans le chemin du dernier jour. On compare le plus grand rebond depuis un creux passé et la pire chute depuis un sommet passé, sans utiliser les extrêmes intra-hour. Témoin : même histogramme des déplacements horaires et même déplacement terminal, mais retour cyclique de huit heures. Les tokens réel/témoin diffèrent sur 56 puis 65 jours, sur les mêmes 366/365 cibles.

| Précision directionnelle équilibrée | 2020 | 2021 |
|---|---:|---:|
| TWIN | 56,652 % | **55,698 %** |
| Correcteur par côté et déplacement signé | 57,765 % | 51,751 % |
| Pression rebond/chute | **60,260 %** | 51,417 % |
| Pression sur chemin tourné | 56,475 % | 52,059 % |

En 2020, le bras réel bat le témoin tourné de +3,785 points, intervalle mensuel [+0,657 ; +7,159], et dégrade 42 jours contre 50 qu'il répare par rapport à TWIN. L’écart à TWIN est de +3,608 points mais l’intervalle [−2,565 ; +10,715] inclut zéro. En 2021, le bras réel repasse sous le tourné et perd **4,281 points** contre TWIN [−7,841 ; −0,721]. Le résultat de 2020 franchit ponctuellement la cible numérique, mais il ne se reproduit pas en 2021.

**Gel :** conserver seuils, données et code tels quels. Aucune promotion ni accès à la réserve ; le passage 2020 a déjà échoué au contrôle 2021. Une réplication exploratoire sur 2018/19 peut informer sur le régime sans ajuster cette grammaire. Une confirmation des 60 % demanderait toujours un lot indépendant non consulté et un protocole préspécifié.

UTC, empreintes et mutation du label futur vérifiés. `python check.py parent.py base.py`. [Protocole](PROTOCOL.md) · [Code](check.py) · [Agrégats](metrics.json).
