# VALID · Combien de bascules J+1 doivent vraiment réparer TWIN ?

Sur les agrégats déjà publiés, **en 2021, à 30 changements de décision, il faut en réussir au moins 23 (76,7 %) pour que TWIN passe de 55,70 % à 60 %**. À 50 changements, il en faut 33 (66 %). Le menu enrichi ne modifie aucun de ces deux seuils ; il change seulement la capacité maximale lorsque le nombre de bascules est élevé.

| Nombre de bascules sur l’année | 2020, deux menus : réparations requises | 2021, menu avec mode | 2021, menu élargi |
|---:|---:|---:|---:|
| 20 | 15–18 | 18 | 18 |
| 30 | 19–24 | 23 | 23 |
| 50 | 28–34 | 33 | 33 |
| 70 | 36–44 | Impossible dans la borne | 43 |

Les bornes répartissent les réparations entre les vraies classes selon leur capacité dans le menu, et mettent les erreurs dans la classe la moins ou la plus lourde. Les tailles de classe, déduites sans noms ni dates, sont 155/211 en 2020 et 178/187 en 2021. TWIN part de 56,65 % en 2020. En 2021, le mode rend 38 réparations possibles ; le menu élargi arrive à 43. **À 70 bascules, il devrait donc saisir les 43 sans exception** pour franchir le seuil ponctuel ; l’existence d’assez de bascules exploitables à cette cadence n’est pas présumée. Le témoin à volume tourné est inclus dans la seule enveloppe élargie, conformément au [rapport parent](../20261216_valid_j1_pulse_union_after_modal/REPORT.md), pas promu au rang de signal.

Ce calcul fixe un niveau à battre pour tester un arbitre causal, mais ne conseille pas une cadence ni un réglage après coup. Le repère sur les mêmes 365 jours, le nombre de corrections distinctes et les poids de classe sont conservés. Aucun score de routeur, aucun intervalle de confirmation et aucun accès à la réserve.

[Protocole](PROTOCOL.md) · [Code](check.js) · [Chiffres](results.json). Rejouer : `node check.js ../20261216_valid_j1_pulse_unique_repairs/results.json ../20261216_valid_j1_pulse_union_after_modal/results.json`.
