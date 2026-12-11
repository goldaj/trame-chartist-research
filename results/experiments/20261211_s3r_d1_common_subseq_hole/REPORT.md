# D1-1073 · Trou de composition entre alignements

Le port de [H1-1173](../20261211_s3r_exotic_common_subseq_hole/REPORT.md) produit **20 clôtures sur 1 826 jours** (1,10 % ; 8 disjointes). Seulement **28 en TRAIN**, 12 en fenêtre courte et 35 en ajoutant 2012 : insuffisant au seuil gelé de 40. Aucun ajustement du candidat ; **54,521 % est TWIN reconduit à l’identique**, pas un score de la grammaire. Le témoin voix retournée (52 clôtures) peut être ajusté mais reste à 53,919 % ; le volume à la place des mèches (99 clôtures) à 53,503 %, également derrière TWIN.

Fréquences de clôture aux pas 4/5/6/7 : 4/2/8/6. Précontrôle UTC sur passages heure d’été/hiver réussi ; 24 bougies par jour, t−2j et embargo de 20j ; pré-2022 seulement. Deux rejeux identiques, sans publication de prévision ni de cours par cas. Code `research/token_grammar/common_subseq_hole_d1_1073.py`, SHA source BTC `9aea4b2e9717020142424f99cedca5fdda284c00a9ea2f44b1455338d53cf5f8`.
