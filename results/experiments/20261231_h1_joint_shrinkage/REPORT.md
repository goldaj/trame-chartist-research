# H+1 — rétrécissement de la dépendance du token

[Protocole](PROTOCOL.md) préenregistré à da9af9abb94778cb010f04c0afc37b17fcf46fe4. 12/12 scores parents FACT/JOINT reproduits à 1e-12 (BA brute/ajustée, Brier amplitude, exactitude et logloss conjoint), 12 scores nouveaux SHR25/50, 16 SHA, 364 contrôles de préfixe, 24 troncatures et perturbations de la réponse actuelle, 18 paires à marginales et décisions égales. Deux rejeux identiques 2,419/2,508 s, SHA256 d27059c72962ce89dcbf63927c0a7f261685a34f7a0dd3a64af3b9eead8e60f9. Bootstrap circulaire 1000 blocs24h, descriptif.

**0/12** borne positive d'exactitude du token, **0/12** logloss pour les mélanges. Août-septembre 2019 ONLINE : FACT14,906→SHR25 15,805 (borne −.300pp)→SHR50 15,655→JOINT14,682%; logloss2.193112→2.193089/2.193167/2.193625. Novembre-décembre ONLINE :15,730→15,655/15,506/14,682%, logloss2.147607→2.147603/2.147687/2.148115. Roulant récent FACT14,382, SHR25 13,258, SHR50 13,783, JOINT13,333%. Les marginales gardent leur BA, aucune amélioration directionnelle ni exacte du token qui se transporte. Ne pas choisir le mélange a posteriori. Réserve fermée.

Rejouer les quatre racines horaires Bitstamp déjà épinglées du parent avec `python check.py <racine2018H1> <racine2018Q3> <racine2018Q4> <racine2019>` ; [scores agrégés](metrics.json), sans observations ni sorties unitaires.
