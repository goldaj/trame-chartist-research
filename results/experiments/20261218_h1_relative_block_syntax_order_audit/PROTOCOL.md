# Audit H+1 : neutraliser les égalités dans le contrôle sans ordre

Audit d'une invariance, pas recherche de meilleurs paramètres. Le [test initial](../20261218_h1_relative_block_syntax/REPORT.md) trie les blocs par rendement net et conserve leur ordre d'entrée en cas d'égalité, même si leurs amplitudes ou formes diffèrent. Fixer un tri lexicographique sur les trois valeurs existantes (net, variation, asymétrie) ; ne changer rien d'autre.

1. Tester sur une ligne synthétique avec un aller-retour et un bloc plat de même net ; leur permutation doit casser l'ancien contrôle sans casser le nouveau. Vérifier également l'égalité des nouveaux triples après des permutations déterministes de lignes réelles ; conserver les agrégats d'origine inchangés.
2. Compter séparément les lignes susceptibles (extrémités de même net, triples différents) et celles effectivement modifiées, sur TRAIN puis 2020 et 2021. Comparaisons exactes des flottants existants, sans nouvelle tolérance ou quantification.
3. Quand au moins une ligne change, rejouer les mêmes bras gelés et les anciens bras en contrôle de reproduction, mêmes origines et labels, graines, modèles et pondérations. Mesurer aussi les décisions changées ancien→canonique par bras. Aucun changement de cible, aucun accès 2022–26.
4. Illustrer séparément une limitation structurelle : pour cinq blocs strictement croissants en amplitude, chacun de rendement positif et à impulsion initiale, énumérer les 120 permutations, puis compter les classes distinguées par la syntaxe précédente. Ce n'est pas une fréquence observée sur BTC.

L'ancienne expérience reste archivée telle quelle. Un résultat modifié reste exploratoire, et il ne peut pas valider le seuil de 60 %.
