"""Contract tests: python -m unittest research.s3r_synthetic.test_synthetic."""
import unittest
from dataclasses import replace
import numpy as np

from .codecs import (CATEGORIES, Notice, WORLDS, bulletin, core_token, encode, episode,
                     events, hier1, structured_language)
from .run import define_target, fuse, scores, split, vq


class SyntheticContract(unittest.TestCase):
    def setUp(self):
        self.series=episode(np.random.default_rng(42),"shape")

    def test_seed_reproducibility_and_ohlc_geometry(self):
        for world in WORLDS:
            a,b=(episode(np.random.default_rng(42),world) for _ in range(2))
            np.testing.assert_array_equal(a.r,b.r)
            self.assertEqual(a.notices,b.notices)
            self.assertTrue(np.all(a.hi >= np.maximum(0,a.r)))
            self.assertTrue(np.all(a.lo <= np.minimum(0,a.r)))
            self.assertTrue(np.all(a.volume>=0))

    def test_all_features_ignore_modified_suffix_at_every_origin(self):
        keys = set()
        for world in WORLDS:
            ref=episode(np.random.default_rng(11),world)
            for t in (80,113,196,251):
                arrays=[np.r_[a[:t+1],np.full(len(a)-t-1,999.)]
                        for a in (ref.r,ref.hi,ref.lo,ref.volume)]
                altered=replace(ref,r=arrays[0],hi=arrays[1],lo=arrays[2],volume=arrays[3],
                    notices=ref.notices+(Notice(t-1,t+1,"Impulsion haussière annoncée"),))
                a,b=(encode(s,np.array([t])) for s in (ref,altered))
                for k,v in a.items():
                    keys.add(k)
                    np.testing.assert_array_equal(v,b[k])
        self.assertIn("CX1",keys)
        self.assertIn("L1b_WORD",keys)

    def test_history_at_most_79_bars(self):
        t=164
        a=self.series.r.copy()
        a[:t-78]=40000
        ref1,ref2=(encode(s,np.array([t])) for s in (self.series,replace(self.series,r=a)))
        for k in ref1:
            np.testing.assert_array_equal(ref1[k],ref2[k])
        self.assertEqual(ref1["RAW79"].shape,(1,79))
        self.assertEqual(ref1["CX1"].shape,(1,4*192))

    def test_availability_uses_arrival_and_publication(self):
        n=(Notice(1,5,"Impulsion baissière annoncée"),Notice(7,3,"Impulsion haussière annoncée"))
        self.assertEqual(bulletin(n,4),(0.,0.,0.,-1.,-1.))
        self.assertEqual(bulletin(n,5)[:2],(-1.,1.))
        self.assertEqual(bulletin(n,7)[:2],(1.,1.))
        self.assertEqual(bulletin(n,24),(0.,0.,0.,-1.,-1.))

    def test_typed_text_adds_no_semantic_information(self):
        hot=structured_language(("au-dessus","neuf","absent"))
        self.assertEqual(tuple(hot),(1,0,0,1,0,0,1))
        self.assertEqual(len(hot),sum(map(len,CATEGORIES)))

    def test_event_emitted_at_confirmation(self):
        self.assertEqual(events(np.array([5,4,0]),7),(1,1,0.,1))
        self.assertEqual(events(np.array([5,4,0,-6]),7),(1,2,6.,1))
        self.assertEqual(events(np.array([5,4,0,-6,-2]),7),(-1,0,0.,2))

    def test_multiscale_only_closed_block(self):
        r=np.ones(72)
        a,b=r.copy(),r.copy()
        b[-1]=100.
        # At time 96 (four-bar age 1), time 96 is outside the completed 4-bar block.
        first,changed=(hier1(x,96) for x in (a,b))
        np.testing.assert_array_equal(first[7:10],changed[7:10])
        self.assertNotEqual(first[3],changed[3])

    def test_prefit_artifacts_ignore_test_rows(self):
        rng=np.random.default_rng(22)
        tr,te=rng.normal(size=(20,4*192)),rng.normal(size=(9,4*192))
        a,b,h1=fuse(tr,te)
        a2,b2,h2=fuse(tr,te+100.)
        self.assertEqual(h1,h2)
        np.testing.assert_array_equal(a,a2)
        self.assertEqual(b.shape,(9,4*48))
        self.assertFalse(np.array_equal(b,b2))
        tr,te=rng.normal(size=(30,4*16)),rng.normal(size=(8,4*16))
        a,b,h1=vq(tr,te,32)
        a2,b2,h2=vq(tr,te+100.,32)
        self.assertEqual(h1,h2)
        np.testing.assert_array_equal(a,a2)

    def test_frequencies_and_proper_scores(self):
        edge,cent,prior=define_target(np.r_[np.arange(-101.,0),np.arange(1.,102)])
        self.assertEqual(len(edge),7)
        self.assertEqual(len(cent),8)
        self.assertAlmostEqual(prior.sum(),1.)
        s,paths=scores(np.full((2,8),.125),np.array((-10,10)),cent,np.array((2,5)),np.array((0,1)))
        self.assertAlmostEqual(s["nll_bits"],3.)
        self.assertAlmostEqual(s["brier_up"],.25)
        np.testing.assert_allclose(paths,(3.,3.))

    def test_independent_synthetic_panels_and_next_step(self):
        a,b,c=split("iid",73,True)
        self.assertFalse(np.any(np.isin(a.y,b.y)))
        self.assertFalse(np.any(np.isin(c.y,b.y)))
        ref=np.random.SeedSequence([73,WORLDS.index("iid")]).spawn(11)
        expected=episode(np.random.default_rng(ref[0]),"iid")
        self.assertEqual(a.y[0],expected.r[81])
        self.assertEqual(a.X["RAW79"][0,-1],expected.r[80])

    def test_reject_invalid_geometry_or_short_context(self):
        with self.assertRaises(ValueError):
            core_token(self.series,16)
        with self.assertRaises(ValueError):
            encode(self.series,np.array([33]))
        with self.assertRaises(ValueError):
            define_target(np.zeros(128))


if __name__=="__main__":
    unittest.main()
