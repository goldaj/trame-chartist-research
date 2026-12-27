# Pondération bayésienne des arbres de contexte J+1

**Verdict : aucune amélioration directionnelle, malgré un modèle à profondeur variable fondé sur la vraisemblance marginale.** TRAIN 2913, MONITOR 731, 6 bras. Arbre CTW binaire profondeur8, mélange KT au nœud (Beta(1/2,1/2)) et produit des enfants, ratio d'évidence calculé en log-space. CTW-FROZEN donne exactement les mêmes directions que dernier signe. CTW-ONLINE actualise les comptes après la vraie réponse, mais perd 7,763 points par rapport à LAST. 

| Bras | BA | Brier | Logloss | Delta LAST (pp) | Borne inf. (pp) | Changements | Réparations / dégradations |
|---|---:|---:|---:|---:|---:|---:|---:|
| LAST | 57.362 % | 0.24697 | 0.68706 | 0.000 | 0.000 | 0 | 0 / 0 |
| KT8 | 49.419 % | 0.27037 | 0.74174 | -7.942 | -11.580 | 354 | 149 / 205 |
| CTW-FROZEN | 57.362 % | 0.24807 | 0.68928 | 0.000 | 0.000 | 0 | 0 / 0 |
| CTW-ONLINE | 49.599 % | 0.24804 | 0.68922 | -7.763 | -11.147 | 353 | 162 / 191 |
| CTW-REVERSE | 48.279 % | 0.24816 | 0.68947 | -9.083 | -13.897 | 376 | 158 / 218 |
| KT0 | 50.000 % | 0.24808 | 0.68930 | -7.362 | -10.513 | 333 | 125 / 208 |

**Conclusion.** LAST 57,362 %, CTW-FROZEN 57,362 % (zéro changement), CTW-ONLINE 49,599 %, CTW-REVERSE 48,279 %. KT ordre8 49,419 %, KT ordre0 50 %. L'ordre causal normal a un avantage brut sur l'ordre inversé en version figée, mais ne dépasse pas le témoin simple. Les probabilités CTW-FROZEN/ONLINE ont des Brier/logloss proches, mais la règle de classification bascule dans la version online. La compression/prédiction probabiliste et l'optimisation de BA à seuil fixe ne coïncident pas nécessairement. Ce test n'exclut pas les autres alphabets ou arbres ; ne pas retuner profondeur ni seuil sur MONITOR.

Protocole avant fit `ab372ae5cfb719bc992d60421e168c8d6cbd86cd`. Deux sorties V8 identiques en 1,15 s cumulées ; contrôle FNV source, grille, split, p(0)+p(1)=1 sur tous les calculs, arbre vierge, mise à jour hypothétique immuable, apprentissage et score avant révélation PASS. Reproduction : node runner.js <CSV strictement lignes 1–3654 LF final>. Les agrégats incluent les masses de changements et réparations rétrospectives, non causales. TWIN 56,317 % historique non apparié. Aucun objectif 60% confirmé, aucune réserve ni promotion, ni conseil financier.
