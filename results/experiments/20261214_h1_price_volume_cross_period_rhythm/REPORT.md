# H1 · Le croisement de rythmes ne dépasse pas CUT

Sur **8 760 heures** de 2021, l’interaction alternance prix × déplacement du volume donne **53,727 %**, contre **53,807 %** pour CUT. Elle répare **160** erreurs et en ajoute **167**. Le différentiel −0,080 point a un intervalle par blocs [−0,420 ; +0,239] point. Alternance du prix seule **53,467 %**, amplitude plutôt que volume **53,558 %**, volume tourné garde exactement CUT après choix d’un coefficient nul sur TRAIN.

La fixture confirme que le produit capte un contraste que la boucle annule, mais cette différence se traduit par des changements non sélectifs. Les deux décompositions ne mesurent pas des agressions acheteuses/vendeuses : seules les bougies et le volume total sont utilisés. Même heure de décision et une heure de garde, quatre fenêtres TRAIN incomplètes qui conservent CUT, réserve non lue. Aucun nouveau choix de paramètres sur 2021.

`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python run.py 3600 TRAME_DATA` · [Protocole](PROTOCOL.md) · [Métriques](metrics.json).