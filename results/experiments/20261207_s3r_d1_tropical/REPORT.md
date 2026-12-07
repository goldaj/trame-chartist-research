# D1-256 TROPICAL — impulsions max-plus dans le dernier jour

[Protocole](../../../research/s3r_d1/PROTOCOL_256_TROPICAL.md) · [Code](../../../research/token_grammar/tropical_d1.py) · [Mesures](metrics.json)

Le token retient, pour chaque sens, le segment qui maximise la somme normalisée moins une pénalité de longueur, et sa durée. Les deux séries synthétiques (groupée et alternée) ont les mêmes marges, mais le mot les sépare. Le témoin réordonne les deux blocs centraux, conserve les blocs aux bords et les marges. Fenêtres H1 closes. Deux exécutions donnent les mêmes mesures et fichiers de prédictions locaux.

Sur 1 826 jours, **54,055 %** contre **54,521 % TWIN**, 54,037 % pour les marges et 53,987 % avec blocs réordonnés. 26 décisions changent. Delta contre TWIN −0,466 point (IC95 −0,963 à +0,066), contre le témoin réordonné +0,068 point (−0,432 à +0,617). L'ordre retenu ne fournit pas de gain directionnel démontré. Pas de réglage, de promotion ni d'accès à la réserve.

Rejouer : `PYTHONPATH="$PWD/deps:$PWD" OPENBLAS_NUM_THREADS=1 python -m research.token_grammar.tropical_d1 --out out/d1-256`.
