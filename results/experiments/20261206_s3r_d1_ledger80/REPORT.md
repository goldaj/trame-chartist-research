# D1-82 · LEDGER80

**Aucun gain confirmé dans le lot D1-51 à D1-81.** L'audit aligne **196 vecteurs sur les mêmes 1 826 jours**, issus de 29 archives plus TWIN. Il reste **106 profils de probabilité distincts** et **106 suites de décisions distinctes** : les traces répétées ne sont pas de nouveaux tests indépendants.

| Mesure | Meilleur point du lot | TWIN | Gain ponctuel | Borne inférieure simultanée du gain |
|---|---:|---:|---:|---:|
| Direction équilibrée | 54,807 % (59 BASIS) | 54,521 % | +0,287 point | −3,50 points |
| Brier, plus bas = mieux | 0,246755 (61 TAKERFLOW, témoin proxy) | 0,247736 | +0,000981 | −0,002633 |

Zéro variante gagne de façon établie sur l’une ou l’autre métrique après correction sur le lot. L'enveloppe descriptive supérieure du score directionnel maximal vaut **58,10 %** pour les variantes testées ici ; ce n’est ni une confirmation, ni un plafond théorique, ni une seconde période distincte de LEDGER50. Le meilleur score directionnel de ce lot ne gagne qu'une année face au TWIN canonique. Les diagnostics 58 et 65 sont agrégés sans prévisions par date et ne sont pas traités comme des candidats.

[Protocole avant analyse](../../../research/s3r_d1/PROTOCOL_82_LEDGER80.md) · [Code](../../../research/s3r_d1/ledger80.py) · [Agrégats, leaders et empreintes](metrics.json). Une première vérification a détecté un filtre de chemin copié du volet H1, corrigé afin d'inclure les deux archives D1 valides des cycles 60 et 71 ; protocole inchangé. Fixtures alias et bootstrap passées ; deux audits finaux identiques octet à octet. Commande : `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python -m research.s3r_d1.ledger80 --out daily82`. Aucun prix ou résultat par jour publié, réserves intactes.
