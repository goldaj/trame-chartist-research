# Carnet BTC : l’ordre de capture tranche de vraies ambiguïtés

Premier contrôle réel après les [fixtures d’ordre OFI](../20261216_trame_ofi_order_ambiguity/REPORT.md). Trois préfixes Tardis de 256 Kio compressés, XBTUSD BitMEX du 1er novembre 2019, 2020 et 2021, obtenus sans clé ni abonnement. Les [formats Tardis](https://docs.tardis.dev/downloadable-csv-files) documentent l’ordre des lignes comme ordre de capture ; il ne s’agit pas d’un numéro de séquence de l’échange ni de la réception par notre propre système.

| Préfixe | Cotations | Durée | Groupes à horodatage égal | Groupes exploitables avec bornes |
|---|---:|---:|---:|---:|
| 2019 | 27 331 | 11 min 13 s | 0 | 0 |
| 2020 | 26 159 | 6 min 49 s | 0 | 0 |
| 2021 | 27 938 | 43 min 37 s | 154 | 146 |

Sur les 146 groupes 2021 bornés par deux cotations singletons, **51** ont plusieurs valeurs OFI possibles si on jette l’ordre des lignes. **Deux** peuvent même prendre des signes strictement opposés. Les 146 résultats dans l’ordre de capture sont dans l’intervalle exact. Les huit autres groupes manquent d’une borne singleton utilisable ou dépassent le budget d’énumération de six. Dans tous les préfixes, `timestamp == local_timestamp` sur **81 428/81 428** lignes : on ne peut **pas** en déduire une latence nulle ni reconstruire deux horloges indépendantes. Les 154 groupes à égalité en 2021 restent tous à égalité dans le champ local ; l’ordre des lignes, et non le tri par horodatage seul, tranche.

Le premier chemin via les archives journalières publiques BitMEX n’a pas qualifié XBTUSD : quatre requêtes sur des dates différentes ont rendu des octets identiques qui ne sont pas gzip ; trois anciens préfixes gzip authentifiés sont triés par symbole et ne contiennent encore aucune ligne XBTUSD. C’est une limite des réponses et préfixes testés, pas une absence du contrat dans le fichier complet.

Rejeu : pour y=2019,2020,2021, récupérer le premier intervalle d’octets `0-262143` de `https://datasets.tardis.dev/v1/bitmex/quotes/y/11/01/XBTUSD.csv.gz`, sauvegarder comme `tardis-y.gz` et les en-têtes HTTP comme `tardis-y.headers`. Lancer `python3 audit.py <dossier>`. Les empreintes et rapports sont dans [metrics.json](metrics.json). Ces trois débuts de journée ne couvrent pas un seul intervalle H+1 entier et ne constituent pas une estimation de fréquence ni un backtest. Prochain pas : couvrir plusieurs jours pré-2022 complets et mesurer la stabilité d’un token à partir d’un retard d’ingestion fixé au préalable, sans renommer la copie d’horloge en latence mesurée. Aucune cotation, prix, ordre ou réserve partagé ou utilisé hors qualification.
