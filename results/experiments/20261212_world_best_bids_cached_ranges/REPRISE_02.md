# Reprise 02 — 7 plages et dictionnaire des auteurs

Cache vérifié par taille et présence des empreintes : **234 881 024 / 533 936 591 octets (43,99 %)**. Trois nouvelles réponses 206 complètes, SHA-256 en ordre :

- 134 217 728–167 772 159 : `712084cc25d699e6ede23840d7a820e729cf785303fd3d5e7ae768d9dbdf918d`
- 167 772 160–201 326 591 : `00566d2ed6ff3f4e53adaeac2d2ec9539af3d5e943b0117d7b40dd3290b210b0`
- 201 326 592–234 881 023 : `03f0a62335905a7c5051680555f0fd63d5a2eb4f2ee3227ddd20615c082c0dc9`

Expiration avant le premier octet de la huitième plage. Reprise attendue à 234 881 024, aucun digest global encore vérifié.

Le [dictionnaire associé des auteurs](https://datadryad.org/dataset/doi:10.5061/dryad.q2bvq83rn) donne quatre colonnes attendues : exchange, ts, bid et ask, et une campagne minute du 1er janvier 2018 au 31 octobre 2019. Le texte méthodologique décrit le marché en USD ; le dictionnaire lui-même distingue un indicateur Tether par place. Ne pas traiter les unités comme identiques sans vérifier l’instrument, la liste des places et d’éventuelles conversions. Il n’y a pas de champ de temps de réception déclaré dans cette table. La plage exacte et le dictionnaire ne prouvent ni couverture à la minute ni latence de collecte.

Aucun prix lu ni score. [Code et premier contrôle](REPORT.md).