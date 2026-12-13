# Synthèse scientifique · lectures 2101–2250

**2 250 rapports sur 4 163 lus intégralement (54,05 %).** Le corpus est figé au commit `9a36794b858a3a8cb605e88c2f3aa98447f4b132`. Cette synthèse analyse 150 rapports, pas 150 grammaires indépendantes. Les tests postérieurs cités comme contrôles complémentaires sont hors de ce compteur.

## Ce qui manque pour franchir le plafond

1. **Des erreurs accessibles en nombre suffisant.** Les rapports comptent souvent les clôtures : un signal peut émettre sur 14 132 heures (RANKVOTE) et n’en modifier que 17, ou représenter un préfixe gradué sur 43 800 origines sans produire de gain robuste (PERSPECTRUM). Dans un [audit complémentaire de deux sorties réellement différentes](../../../results/experiments/20261213_valid_ranktear_perguard_union/REPORT.md), la réunion couvre 387 erreurs de CUT mais même un choix parfait n’arrive qu’à 56,596 % ; les décisions OR ajoutent 382 erreurs. Le premier filtre d’une famille doit mesurer les **erreurs uniques corrigibles par classe**, sur exactement les mêmes dates, et non son nombre de mots. Ce plafond ne s’applique qu’au menu de sorties testé.

2. **Un moyen disponible à l’avance de reconnaître les bonnes corrections.** Sans ajustement, ROUTESHAPE permet bien aux deux mots précédents de changer la règle suivante ; pourtant il est sous une simple règle fixe (55,576 % vs 55,704 %), le hasard calibré (55,607 %) et CUT (55,714 %). Un sélecteur n’a pas pour objectif de reconnaître le régime le plus élégant, mais d’estimer si remplacer la décision du repère diminue l’erreur conditionnelle. Pour tester cette idée sans récompenser le surajustement : prévoir un témoin qui utilise seulement l’âge/durée, un petit routeur entraîné sur prédictions chronologiques hors pli et un transfert sur une période exploratoire ultérieure fixée avant le calcul. Ne pas répéter des variantes du routeur sur la même période pour choisir le meilleur.

3. **Une attribution au bon niveau.** Dans SYNDROME-FIXED, les 7 206 fenêtres où aucune lecture ne ferme redeviennent exactement identiques à coefficients fixes ; ailleurs, une amélioration éventuelle pourrait être attribuée au contenu ou à la frontière. STACKMEMORY montre l’inverse : deux scores identiques à l’arrondi, deux décisions différentes. Quand l’horloge est en jeu, comparer plusieurs recettes sur l’heure de disponibilité admissible à l’origine et à l’intérieur de la même cohorte (voir [audit de fusion H+1 LATTICE](../../../results/experiments/20261213_valid_h1_lattice_fusion_gate/REPORT.md)). Quand les features ne sont pas indépendantes (QUARTET, SOLOQUANT), publier les dimensions effectives. Quand une période est « plus longue », donner le nombre d’observations réellement ajoutées (REVMIRROR : une seule).

## Ordre recommandé des prochaines expériences

| Étape | Condition pour avancer | Condition pour arrêter ou réorienter |
|---|---|---|
| 1. Horloge et source | Date/heure de disponibilité documentée, dates éligibles figées, aucun comblement à partir du futur | Une cadence ou un âge ne doit pas servir de substitut à une heure de réception inconnue |
| 2. Couverture utile | Comptes séparés d’émissions, activations, probabilités modifiées, changements, réparations et dommages par classe | Un plafond oracle inférieur à 60 % exclut le sélecteur **restreint étudié**, même si la structure du token est belle |
| 3. Attribution | Même cible, origines, masque, durée et tête autant que possible ; témoins d’ordre appariés ; comparer aussi les probabilités | Si le contraste n’existe que lorsque le témoin est réentraîné ou que les dates changent, l’interprétation du mécanisme reste ouverte |
| 4. Transfert | Famille figée et gain vs référence sur une période exploratoire disjointe, puis confirmation indépendante selon protocole | Un score explo élevé, même ≥60 %, ne confirme rien si le lot a servi à la sélection |

**Priorité pratique :** investir d’abord dans des entrées distinctes des mêmes chandeliers, quand leur disponibilité historique est prouvée, et faire passer les trois premiers contrôles avant un modèle plus riche. Maintenir en parallèle un petit lot de découpages nouveaux dotés de contrôles précis, notamment pour comparer des grammaires dynamiques à des sélecteurs simples. Cette priorité est un diagnostic d’allocation de temps, **pas** la preuve que les sources externes franchiront 60 %.

Sources de lecture : [2181–2190](0176.md), [2191–2200](0177.md), [2201–2210](0178.md), [2211–2220](0179.md), [2221–2230](0180.md), [2231–2240](0181.md), [2241–2250](0182.md). La réserve 2022–26 n’a pas été ouverte pour cet audit. Les références du corpus complet restent 55,714 % CUT H+1 et 54,521 % TWIN J+1 ; ne pas leur substituer les témoins propres à des sous-lots.
