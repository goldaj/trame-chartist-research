import unittest
import numpy as np
from .features import causal_fields,rich_fields,Fit,percent_bps
from research.token_grammar.diagnostics import Grammar


class RatioContract(unittest.TestCase):
    def setUp(self):
        self.x=np.random.default_rng(42).standard_normal((30,20))*10.
        self.fit=Fit.from_train(self.x)

    def test_future_suffix(self):
        new=self.x.copy()
        new[:,10:]=300
        a,b=(self.fit.inputs(y)[0] for y in (self.x,new))
        for k in a:np.testing.assert_array_equal(a[k][:,:10].numpy(),b[k][:,:10].numpy())

    def test_price_level_invariance(self):
        p=np.exp(np.c_[np.zeros(len(self.x)),self.x.cumsum(axis=1)]/10000.)
        r=lambda a:10000*np.log(a[:,1:]/a[:,:-1])
        a,b=(self.fit.inputs(r(p*unit))[0] for unit in (1.,3000.))
        for k in a:np.testing.assert_allclose(a[k].numpy(),b[k].numpy(),atol=1e-8)

    def test_local_scale_ignores_present_and_future(self):
        y=self.x.copy();y[:,12:]=250
        a,b=(causal_fields(z,self.fit.floor,self.fit.ref) for z in (self.x,y))
        np.testing.assert_array_equal(a[-1][:,:13],b[-1][:,:13])
        self.assertFalse(np.array_equal(a[0][:,12],b[0][:,12]))

    def test_masks_and_slots(self):
        a,_=self.fit.inputs(self.x)
        self.assertTrue(np.all(a["R-CX96"][:,0,1:].numpy()==0))
        self.assertTrue(np.all(a["R-MOVE"][:,:,1:].numpy()==0))
        self.assertTrue(np.all(a["R-CX32"][:,:,33:].numpy()==0))
        for arr in a.values():self.assertEqual(tuple(arr.shape),(30,20,97))

    def test_sign_and_fixed_bounds(self):
        z=self.x.copy();z[:,7]=0.
        a,_=self.fit.inputs(z)
        for k in ("R-G0a","R-G0b","R-G1","R-G2","R-CX32","R-CX96"):
            self.assertTrue(np.all(a[k][:,7,0].numpy()==0.))
        self.assertAlmostEqual(float(percent_bps(100.)),10000*np.expm1(.01))


if __name__=="__main__":
    unittest.main()
