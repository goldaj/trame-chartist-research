import unittest
import numpy as np
import torch

from research.continuous_direction.models import ContinuousDirectionModel
from research.token_grammar.diagnostics import signed_uniform_grammar
from .run import Expanded, descriptors, normalized_descriptors, encode_ordinal, tensor, metrics


class ReplayContract(unittest.TestCase):
    def test_padded_historical_model_at_initialization(self):
        for w in (16,32):
            for d in (1,2):
                torch.manual_seed(8)
                old=ContinuousDirectionModel(width=w,depth=d,mode="joint")
                torch.manual_seed(8)
                new=Expanded(w,d,"joint")
                x=np.random.default_rng(42).standard_normal((3,20))
                for expected,actual in zip(old(torch.from_numpy(x)),new(tensor(x))):
                    torch.testing.assert_close(expected,actual,rtol=1e-12,atol=1e-12)
    def test_future_suffix_never_enters_earlier_context(self):
        a=np.random.default_rng(42).standard_normal((4,20))
        b=a.copy();b[:,10:]=1000
        da,mask=descriptors(a);db,_=descriptors(b)
        np.testing.assert_array_equal(da[:,:10],db[:,:10])
        self.assertFalse(mask[0].any())
        self.assertTrue(mask[-1].all())
    def test_cx_statistics_train_only(self):
        a=np.random.default_rng(42).standard_normal((50,20))
        x,y,m,s=normalized_descriptors(a,a)
        p,q,n,t=normalized_descriptors(a,2*a+42)
        np.testing.assert_array_equal(x,p)
        np.testing.assert_array_equal(m,n)
        np.testing.assert_array_equal(s,t)
        self.assertFalse(np.array_equal(y,q))
    def test_historical_fixed_edges_and_balancing(self):
        g=signed_uniform_grammar()
        x=np.array([-5.,-1.,0.,1.,1.01,5.,20.,100.,101.])
        np.testing.assert_allclose(encode_ordinal(x,g),g.decode(g.encode(x.tolist())))
        y=np.array([-1.,-2.,1.,0.])
        r=metrics(y,np.ones(4),np.full(4,100.),100*np.exp(y/10000),np.full(4,.6),.5)
        self.assertEqual(r["ba"],.5)
        self.assertEqual(r["n_nonflat"],3)
        self.assertEqual(r["accuracy"],.25)


if __name__=="__main__":
    torch.set_num_threads(1)
    unittest.main()
