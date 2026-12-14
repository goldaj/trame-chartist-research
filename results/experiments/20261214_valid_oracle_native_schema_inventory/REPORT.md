# VALID — distinguer le seuil natif du nom de la colonne

Lecture des **noms de colonnes seulement** dans les 518 archives gelées. **511** n'exposent que `prior` parmi les champs de seuil apparents, **7** possèdent un deuxième champ au nom évocateur. L'audit du code classe les sept sans regarder les scores :

- **Cinq** emploient effectivement un seuil inhabituel pour `cross` : H1-720/H1-757/D1-635 → `priors_frozen` ; H1-765/D1-681 → `prior_relay`. Le repère hors masque garde son propre seuil.
- **Deux** sont de faux amis : H1-742 `prior_mask` et D1-655 `prior_clock` sont des **prédictions concurrentes**, pas des seuils. Leur bras principal utilise `prior`.

Six exemples aux extrémités et au milieu des deux signatures `prior` seules sont aussi documentés par leurs blobs de code : H1-406/598/833, D1-323/503/719. Le [registre attesté](verified_thresholds.json) couvre donc **13** runs, et non les 518. Le fait que les six exemples emploient `prior` ne prouve pas sa destination pour les 505 autres archives.

Prochaine mesure permise : une enveloppe native restreinte aux branches attestées comme telles, puis élargissement par vérification explicite des scripts ou équivalences d'implémentation, avec le résultat harmonisé précédent **étiqueté séparément**. Après audit de seuil et de provenance, le candidat causal sera libre de changer **à chaque prévision**, sans cadence minimale. Cet inventaire n'a lu ni seuils numériques, ni vecteurs de marché/labels, et ne fournit aucun nouveau plafond ni score.

Reproduction : `python valid_oracle_native_schema_inventory.py ../20261214_valid_oracle_first_frozen_pool/registry.json` avec le module de registre et les archives épinglées.
