# Sensibilité de détection des corrections — simulation synthétique

**Les règles savent retrouver un changement de 5 points lorsqu'il est injecté et stable ; elles ne suffisent pas à certifier 60 % sur un petit échantillon.** 192 scénarios/graines/tailles simulés (6 × 2 × 16), quatre règles = 768 bras. Les graines sont partagées entre scénarios et les bras sont appariés, ce ne sont pas 768 simulations indépendantes. Les horizons H1/J1 désignent uniquement les tailles et longueurs de bloc, pas des données de marché.

| Scénario | Taille | Gain attendu de KNOWN (pp) | g0 choisi /16 | BA SELECT | Borne delta>0 /16 | BA≥60 /16 | Borne BA≥60 /16 |
|---|---|---:|---:|---:|---:|---:|---:|
| NUL | J1 | -2.00 | 1 | 55.05 % | 0 | 0 | 0 |
| NUL | H1 | -2.00 | 0 | 54.95 % | 0 | 0 | 0 |
| FAIBLE | J1 | 1.00 | 14 | 56.30 % | 6 | 0 | 0 |
| FAIBLE | H1 | 1.00 | 16 | 55.87 % | 6 | 0 | 0 |
| CIBLE | J1 | 5.00 | 16 | 61.04 % | 16 | 11 | 2 |
| CIBLE | H1 | 5.00 | 16 | 59.84 % | 16 | 6 | 0 |
| RARE | J1 | 3.50 | 16 | 58.68 % | 16 | 3 | 0 |
| RARE | H1 | 3.50 | 16 | 58.50 % | 16 | 1 | 0 |
| FORT | J1 | 7.00 | 16 | 62.80 % | 16 | 16 | 8 |
| FORT | H1 | 7.00 | 16 | 61.78 % | 16 | 16 | 13 |
| DRIFT | J1 | -2.00 | 16 | 53.82 % | 0 | 0 | 0 |
| DRIFT | H1 | -2.00 | 16 | 52.75 % | 0 | 0 | 0 |

**Lecture :**
- Avec un vrai signal stable de +5 pp, sélection du bon indicateur 16/16 pour chacune des tailles, borne positive de différence 16/16. Pourtant l'objectif strict (borne BA ≥60 %) n'est certifié que 2/16 fois à taille J1, 0/16 à H1, ce qui est compatible avec un score attendu de 60 % exactement. La différence de puissance entre horizons ne se déduit pas de ces 16 graines ; le seuil est au niveau de la vraie moyenne.
- Avec +7 pp (score attendu 62 %), le seuil strict passe 8/16 à taille J1 et 13/16 à H1. Une vraie marge au-dessus de l'objectif aide à certifier le score.
- +1 pp : le vrai indicateur est sélectionné 14/16 J1 et 16/16 H1, mais bornes positives seulement 6/16 pour les deux. Une sélection correcte n'implique pas une validation fiable d'un petit effet.
- RARE (5 % de cas, correction forte) : indicateur sélectionné 16/16 aux deux tailles, gain attendu +3,5 pp, borne positive 16/16. Le modèle a assez de support TRAIN dans cette simulation. En MONITOR, aucune borne BA≥60. Correction rare ne suffit pas toujours à atteindre la cible.
- NUL : aucune borne positive ; J1 12/16 choisissent BASE, H1 16/16. g0 n'est pas un vrai signal dans NUL, la sélection 1/16 J1 est une fausse sélection. DRIFT : la règle identifie bien g0 TRAIN 16/16 aux deux tailles mais tombe à 53,82/52,75 % en test, aucune borne positive. NUL et DRIFT test partagent les mêmes tirages et mêmes paramètres : ce contraste montre directement le risque de transporter un choix correct dans un régime où le mécanisme disparaît.

### Limites et conséquences pour TRAME

Le générateur iid à classes équilibrées est volontairement favorable (signal directement observable parmi 16 indicateurs, pas de régime latent ni séquence financière crédible). Les 16 replays par cellule ne déterminent pas une puissance précise ; bootstrap en blocs artificiel, 400 réplications. Aucun résultat de prix, rendement ou seuil marché. L'échec récurrent des backtests réels ne doit plus être attribué uniquement à l'algorithme de sélection : dans ce banc simple, il sait identifier une correction forte ; une information pertinente, sa stabilité et un support suffisant sont les conditions critiques. Priorité à diagnostics de couverture effective et transport de la correction, pas augmenter aveuglément le nombre de bras. Aucun nouvel ajustement portant sur BTC, aucune réserve consultée.

Protocole avant exécution `8e0407d8b59cbb6d5fda91133045a3aac60badb4`. Deux sorties identiques en V8, 30,8 s cumulées. Reproduction `node runner.js`, agrégats et résultats de simulation dans metrics.json. Aucun nombre de grammaire unique ni nouveau backtest marché ajouté.
