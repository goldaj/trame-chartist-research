# H+1 · factorisation par prochaine émission de grammaire

[Protocole avant score](https://github.com/goldaj/trame-chartist-research/blob/78688ec20a07549bb956cd75c826439be033c685/results/experiments/20261228_h1_next_grammar_emission_factorization/PROTOCOL.md) · [Code](run.py) · [Agrégats](metrics.json).

16 évaluations causales et deux oracles diagnostiques séparés, 8 740 TRAIN (2018), deux DEV de 1 444 origines (2019), 16 SHA, 729 fixtures de marginalisation. Émission future E : aucune fermeture, fermeture suivie de MED, fermeture suivie d'AREA. Comptages TRAIN respectifs 7 116 / 907 / 717 ; DEV 1 176 / 152 / 116 puis 1 184 / 144 / 116. Le test structurel confirme absence de fermeture si âge inférieur à 2, fermeture certaine si âge 7. Aucune vraie valeur E future fournie aux huit bras causaux.

| Bras | Août–sept. | Nov.–déc. |
|---|---:|---:|
| LAST | 55,058 % | 56,932 % |
| AGE-DIRECT | 55,058 % | 56,932 % |
| MODE-AGE-DIRECT | 53,794 % | 56,574 % |
| LAG-DIRECT | 54,798 % | 56,467 % |
| MIX-LAST | 55,058 % | 56,932 % |
| MIX-AGE | 55,058 % | 56,932 % |
| MIX-MODE-AGE | 54,147 % | 56,264 % |
| MIX-LAG | 54,147 % | 56,264 % |
| ORACLE-EVENT (non causal) | 58,936 % | 60,681 % |

**Diagnostic nouveau :** contrairement au groupe gap/corps futur étudié précédemment, la vraie émission donne +56 puis +54 réponses justes, borne +2,534 et +2,315 points vs LAST. Le score de 60,681 % du second oracle n'est pas une prévision : il connaît la clôture future et ne constitue pas un plafond théorique. Il donne une indication de la pertinence potentielle de cette cible auxiliaire.

La prédiction causale du type d'émission gagne descriptivement : MIX-MODE-AGE top1 85,873/86,704 % contre fréquence dominante 81,440/81,994 %, NLL équilibrée 0,37439/0,35875 contre MIX-LAST 0,60692/0,59538. Mais AGE seul réalise les mêmes top1 ; la direction n'augmente pas : MIX-AGE exactement LAST sur les deux fenêtres, MIX-MODE-AGE et MIX-LAG mêmes scores et mêmes différences agrégées contre LAST (−11/−9 net, 59 bascules par fenêtre, bornes −1,774/−1,613). La parité des agrégats ne prouve pas l'égalité des vecteurs. Le modèle direct mode×âge perd également. Pas de règle nouvelle promue, ni de retuning sur ces dates. Mesurer à l'avenir les événements informatifs et distinguer le hasard de la fermeture des déterminants structurels ; la classe majoritaire ne mesure pas l'utilité directionnelle.

CUT 55,308 % H+1 descriptif sur dates distinctes, TWIN 56,317 % J+1 non comparable ; aucune réserve ouverte, aucun poids, prix ni prévision unitaire publiée. Résultats exploratoires, pas d'inférence de rentabilité.
