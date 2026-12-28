# Alphabet légal des désaccords de marques

[Protocole avant analyse](https://github.com/goldaj/trame-chartist-research/blob/7fe413e61f1d7ed272cadb44c5abecb4ab9e978c/research/glass_ceiling/20261228_mark_disagreement_legal_alphabet/PROTOCOL.md). Aucun marché, fit ni réserve. Soient a=2×close précédente, b=high+low précédent, c=2×close courante, d=high+low courant. s=[c>a], A=[c>b] xor s, B=[d>a] xor s, C=[d>b] xor s. Le symbole est 4A+2B+C.

## Proposition exacte

**Le masque 6 (A=B=1,C=0) est impossible, même avec égalités.** Si s=1, on aurait c>a, c≤b, d≤a, donc d≤a<c≤b et [d>b]=0 ; C=1, contradiction. Si s=0, c≤a, c>b, d>a, donc d>a≥c>b et [d>b]=1 ; C=1, contradiction. Les sept autres masques sont réalisables pour chaque signe : témoins entiers OHLC explicites dans metrics.json. 1 296 quadruplets scalaires et 11 025 paires OHLC légales (valeurs 1–5) contrôlés, invariance affine exacte.

Le masque de cumul OR=6 est néanmoins possible : OR de 4 et 2, par exemple. Ne pas confondre alphabet des événements individuels et état de l'automate. La propagation exhaustive abstraite des états première frontière (âge≥2, cap8) donne 49 états ouverts et 14 fermés, soit 63 états âge×OR×drapeau de clôture ; aucun état d'âge zéro dans ce comptage. Le graphe des 25 couples close/milieu réalisables par chandelles entières engendre exactement cette même enveloppe jusqu'à l'âge 8, en respectant les marques communes entre deux transitions. Cette égalité, plus les contraintes universelles de fermeture et d'alphabet, démontre l'atteignabilité de l'enveloppe (pas des contenus nets et majorités à chaque état, qui n'ont pas été étudiés).

23 368 mots abstraits (7^5 + 3^8), 7 647 où COUNT ferme strictement avant COVER sur le premier segment. Fréquence dans ces fixtures seulement, pas marché. 15 625 chaînes de trois chandelles sur les 25 couples de marques contrôlées : témoin réel synthétique cohérent, chandelle plate à 1 puis deux chandelles open=2, high=2, low=1, close=1. Les masques sont 3, 2 ; le nombre de désaccords cumulé est 3 mais OR=3, donc COUNT ferme à 2 tandis que COVER reste ouvert.

**Conséquence pour les modèles.** Une table factorisée sur le masque individuel ne doit pas allouer du prior à 6. Une table sur le cumul OR peut le rencontrer, donc le retirer serait une erreur. Les bras COVER déjà testés portent sur le signe net et la majorité d'instabilité, pas l'identité de chaque masque ; on ne change pas leurs probabilités a posteriori. Aucune nouvelle preuve directionnelle ni nouveau backtest. Reproduction `node certify.js`.
