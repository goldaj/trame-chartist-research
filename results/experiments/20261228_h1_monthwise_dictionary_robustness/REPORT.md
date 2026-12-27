# Consensus de dictionnaires mensuels H+1

[Protocole préalable](PROTOCOL.md), `065410c73470341a413fee680c54a7adf43160e5`. 18 fits/rejeux composites, 36 évaluations. TRAIN 8 751 heures réparties en 12 mois (672 à 744), TEST deux fenêtres de 1 455 heures, même cible. Trois checks de duplication uniforme de tables et vérifications des replis, deux sorties identiques.

| TEST | Grammaire | POOLED | EQUAL | MEDIAN | RECENT | CONSENSUS | CONTROL-PAST | Activateurs consensus / impair |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2019AugSep | LAST | 54,903 % | 54,903 % | 54,903 % | 54,903 % | 54,903 % | 54,903 % | 1455/1455 |
| 2019AugSep | BAG | 51,316 % | 51,316 % | 51,316 % | 50,096 % | 54,903 % | 54,570 % | 0/178 |
| 2019AugSep | WORD | 54,117 % | 51,946 % | 53,531 % | 50,340 % | 55,076 % | 54,783 % | 128/28 |
| 2019NovDec | LAST | 57,119 % | 57,119 % | 57,119 % | 57,119 % | 57,119 % | 57,119 % | 1455/1455 |
| 2019NovDec | BAG | 54,415 % | 54,415 % | 54,415 % | 50,377 % | 57,119 % | 56,827 % | 0/165 |
| 2019NovDec | WORD | 53,724 % | 52,260 % | 53,078 % | 52,591 % | 56,644 % | 56,987 % | 166/33 |

**Contraste structurel avec J+1 :** LAST est unanime dans les douze mois TRAIN pour les cellules utilisées sur toutes les 2 910 origines TEST, toutes les têtes LAST reproduisent les directions POOLED ; à J+1 les cellules LAST ne s'activent jamais sous consensus annuel. Ce n'est pas une preuve d'indépendance des mois ni de permanence de l'association. BAG n'a aucune cellule unanime tous mois (178/165 origines activent avec mois impairs seulement), conserve LAST. WORD a 128/166 origines d'activation, 24/29 décisions changées : 55,076 % contre LAST 54,903 puis 56,644 % contre 57,119, bornes −0,320/−1,031 pp. L'augmentation du support permet un test plus actif que J+1 mais pas un gain transporté. Médiane, moyenne égale et décembre seul ne gagnent pas face à LAST sur les deux fenêtres. Aucun seuil à ajuster après TEST.

[Code](run.py), [agrégats](metrics.json), deux sorties identiques SHA-256 `fb48219d989c3dd2948f40f5810530bf10ef42f12e1060c2edee9c26d32c32f9` ; quatre répertoires natifs 2018 S1/T3/T4 et 2019, SHA vérifiés. CUT gelé non apparié, réserve fermée, aucun prix, poids, prévision individuelle ni ordre publié. Pas de promotion.
