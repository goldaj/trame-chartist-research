# GRAM · Certifier une frontière sans choisir la suite réelle

Sur **256** mots de huit lettres, la lecture naïve du premier facteur du préfixe se contredit sur **527 préfixes avant la fin**, répartis sur **127 mots**. Ainsi, lire `0` seul émettrait `0`, mais avec `00000001` le premier facteur est le mot entier. L'intersection de toutes les suites possibles évite ce redécoupage.

Le premier facteur est certain **avant la huitième lettre sur 196 mots** : 128 démarrant par 1 (cas du témoin simple) et **68 démarrant par 0**, que ce témoin n'émet pas. Pour `0001000…`, les deux fins possibles au pas huit imposent le premier facteur `0001`. Une lettre plus tôt, trois premiers facteurs étaient encore possibles. Sur les 60 mots restants, la certitude arrive seulement au pas huit. Les 1 064 vérifications de stabilité après émission passent, et l'unicité de la factorisation est vérifiée par énumération sur cette fixture.

La borne de huit lettres est fixée avant de lire : **certifier à huit n'implique pas certifier sur une suite de longueur illimitée**. Avant un éventuel essai, comparer à un témoin qui sait à la fois la première lettre et le temps restant, et dissocier âge du facteur (fin du texte) et âge de la preuve (instant d'émission). Aucun test sur BTC. [Protocole](PROTOCOL.md) · [Code](fixture.cjs) · [Agrégats](metrics.json).
