# Moyenne d'experts par évidence prédictive J+1

**Verdict : pas de gain directionnel de la moyenne bayésienne ni de l'actualisation.** Quatre experts déjà définis : LAST, AGE, AREA, CLOSED. 1826 prédictions hors ajustement (2015–19), 731 dates MONITOR 2020/21. Contrôle : BA des quatre experts reproduites ; aucun changement de définition. 
Les probabilités sont ajustées en odds à prior égal pour mesurer la direction équilibrée ; poids définis sur les pertes OOF brutes. BEST-LL choisit AREA. 

| Bras | BA | Brier équilibré | Logloss équilibré | Delta LAST (pp) | Borne inf. (pp) | Nombre effectif experts |
|---|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 0.24927 | 0.69169 | 0.000 | 0.000 | 1.000 |
| AGE | 54.710 % | 0.24801 | 0.68921 | -2.651 | -6.478 | 1.000 |
| AREA | 52.391 % | 0.24831 | 0.68975 | -4.971 | -9.469 | 1.000 |
| CLOSED | 50.121 % | 0.25244 | 0.69806 | -7.241 | -12.095 | 1.000 |
| EQUAL | 51.736 % | 0.24866 | 0.69047 | -5.626 | -10.177 | 4.000 |
| BEST-LL | 52.391 % | 0.24831 | 0.68975 | -4.971 | -9.469 | 1.000 |
| BMA-FULL | 52.612 % | 0.24821 | 0.68956 | -4.750 | -9.340 | 2.475 |
| BMA-TEMP | 51.135 % | 0.24864 | 0.69043 | -6.227 | -10.775 | 3.999 |
| ONLINE-FULL | 52.486 % | 0.24846 | 0.69006 | -4.876 | -9.282 | 2.557 |
| ONLINE-TEMP | 51.215 % | 0.24862 | 0.69038 | -6.147 | -10.785 | 3.943 |

**Conclusion.** BMA-FULL 52,612 %, poids effectivement répartis sur 2,475 experts ; BMA-TEMP 51,135 %, presque 4 experts effectifs. Les actualisations après vraie réponse ONLINE-FULL 52,486 % et ONLINE-TEMP 51,215 % ne font pas mieux. LAST 57,362 %, supérieur en BA ; AGE a Brier/logloss équilibrés plus faibles que LAST malgré BA moindre. Certaines moyennes améliorent la calibration globale descriptive sans améliorer la décision de direction. Ne pas choisir un décodeur selon une métrique auxiliaire lorsque la cible est BA. Le contraste illustre que même la vraisemblance OOF ne détecte pas automatiquement le meilleur expert sur la fenêtre suivante. Ne pas ajuster température, durée d'oubli ou choix des experts sur ce lot.

Protocole avant fit `720f35f1b014fffdeb4c538f78d25f1fa436e368`. Deux sorties identiques, 2,07 s cumulées V8 ; contrôle FNV, grille, split, équivalence du seuil après correction d'odds, prévision avant mise à jour et reproduction des quatre scores PASS. Le contrôle causal vérifie l'état de poids avant la vraie réponse, pas une disponibilité réelle de marché. 10 bras/replays dépendants. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. TWIN 56,317 % non apparié. Aucun 60 % confirmé, aucune réserve, aucune promotion ni conclusion financière.
