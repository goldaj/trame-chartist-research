"""Close-only, causal, dimensionless input representations."""
from dataclasses import dataclass
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from research.token_grammar.diagnostics import Grammar,fit_signed_quantile_grammar
from research.s3r_btc import run as historical

N=20
WIDTHS=(3,4,5,6,8,12,16,20)
ARMS=("R-G0a","R-G0b","R-G1","R-G2","R-CX32","R-CX96","R-MOVE","R-LEVEL")
FIXED=Grammar("signed_uniform_g1",(.25,.5,1.,2.),(.125,.375,.75,1.5,3.))
REF={"R-G0a":"G0a","R-G0b":"G0b","R-G1":"G1","R-G2":"G2",
     "R-CX32":"CX1-32","R-CX96":"CX1-96","R-MOVE":"G0b","R-LEVEL":"G0b"}


def percent_bps(log_bps):
    return 10000. * np.expm1(log_bps/10000.)


def shape(x):
    y=np.asarray(x,dtype=float)
    if y.ndim!=2 or y.shape[1]!=N or not np.isfinite(y).all():raise ValueError("finite 20-return histories required")
    return y


def train_scale(x):
    simple=np.abs(percent_bps(shape(x)))
    bounds=simple[simple>0.]
    if len(bounds)==0:raise ValueError("no price movement in TRAIN")
    return max(.25,float(np.quantile(bounds,.25))),float(np.median(bounds))


def causal_fields(x,floor,ref):
    r=shape(x)
    simple=percent_bps(r)
    p=np.cumsum(r,axis=1)
    typical=np.full_like(r,max(floor,ref))
    out=np.zeros((*r.shape,6))
    for j in range(1,N):
        if j>=3:typical[:,j]=np.maximum(floor,np.median(np.abs(simple[:,max(0,j-8):j]),axis=1))
        recent=p[:,max(0,j-6):j]
        delta=p[:,j]
        upper=recent.max(axis=1)
        lower=recent.min(axis=1)
        spread=percent_bps(upper-lower)
        from_lower=percent_bps(delta-lower)
        # Bound extrapolation outside range without erasing distances (other channels).
        pos=np.clip(from_lower/np.maximum(spread,typical[:,j])-.5,-3.,3.)
        prior=p[:,:j]
        rank=((prior<delta[:,None]).sum(1)+.5*(prior==delta[:,None]).sum(1))/j-.5
        out[:,j,:]=np.stack((percent_bps(delta-recent.mean(axis=1))/typical[:,j],
            percent_bps(delta-upper)/typical[:,j], from_lower/typical[:,j], pos,rank,
            np.log(typical[:,j]/ref)),axis=-1)
    return simple/typical,out,typical


def rich_fields(x,typical):
    r=shape(x)
    chunks=[]
    validity=[]
    for w in WIDTHS:
        z=sliding_window_view(r,w,axis=1)
        u=percent_bps(z)
        p=np.concatenate((np.zeros((*z.shape[:2],1)),np.cumsum(z,axis=-1)),axis=-1)
        net=percent_bps(p[...,-1])
        denominator=typical[:,w-1:]
        width=percent_bps(np.ptp(p,axis=-1))
        lower=percent_bps(p[...,-1]-p.min(axis=-1))
        upper=percent_bps(p[...,-1]-p.max(axis=-1))
        l1=np.abs(u).sum(axis=-1)
        h=w//2
        a=np.stack((net/(denominator*np.sqrt(w)),np.abs(u).mean(axis=-1)/denominator,
             u.std(axis=-1)/denominator,width/(denominator*np.sqrt(w)),
             percent_bps(p.max(axis=-1))/(denominator*np.sqrt(w)),
             percent_bps(p.min(axis=-1))/(denominator*np.sqrt(w)),upper/denominator,lower/denominator,
             lower/np.maximum(width,denominator)-.5,
             net/(l1+denominator*1e-8),(u>0).mean(axis=-1)-.5,
             (u[...,h:].mean(axis=-1)-u[...,:h].mean(axis=-1))/denominator
             ),axis=-1)
        chunks.append(np.pad(a,((0,0),(w-1,0),(0,0))))
        validity.append(np.broadcast_to(np.arange(N)[:,None]>=w-1,(N,12)))
    return (np.stack(chunks,axis=-1).reshape(len(x),N,96),
            np.stack(validity,axis=-1).reshape(N,96))


def normalize_fit(x,mask):
    mu=np.array([x[:,mask[:,i],i].mean() for i in range(x.shape[-1])])
    sd=np.array([x[:,mask[:,i],i].std() for i in range(x.shape[-1])])
    return mu,np.maximum(sd,1e-8)


def norm_apply(x,mask,mu,sd):
    return np.where(mask[None,:,:],np.clip((x-mu)/sd,-10.,10.),0.)


SHARED_MASK=np.broadcast_to(np.arange(N)[:,None]>0,(N,6))


@dataclass(frozen=True)
class Fit:
    floor:float
    ref:float
    unit:float
    historic_unit:float
    quantile:Grammar
    shared_mu:np.ndarray
    shared_sd:np.ndarray
    rich_mu:np.ndarray
    rich_sd:np.ndarray

    @classmethod
    def from_train(cls,train):
        floor,ref=train_scale(train)
        m,s,typical=causal_fields(train,floor,ref)
        b,mask=rich_fields(train,typical)
        mean,sd=normalize_fit(s,SHARED_MASK)
        bmean,bsd=normalize_fit(b,mask)
        q=fit_signed_quantile_grammar(m.ravel().tolist())
        u=float(train.std());unit=float(m.std())
        if min(u,unit)<1e-9:raise ValueError("degenerate scale")
        return cls(floor,ref,unit,u,q,mean,sd,bmean,bsd)

    def inputs(self,x):
        raw,context,typical=causal_fields(x,self.floor,self.ref)
        rich,mask=rich_fields(x,typical)
        common=norm_apply(context,SHARED_MASK,self.shared_mu,self.shared_sd)
        ext=norm_apply(rich,mask,self.rich_mu,self.rich_sd)
        combined=np.concatenate((common,ext[:,:,:90]),axis=2)
        move=np.clip(raw/self.unit,-12.,12.)
        def nmove(z):return np.clip(z/self.unit,-12.,12.)
        return {
            "R-G0a":historical.tensor(nmove(np.floor(raw+.5)),common,6),
            "R-G0b":historical.tensor(move,common,6),
            "R-G1":historical.tensor(nmove(historical.encode_ordinal(raw,FIXED)),common,6),
            "R-G2":historical.tensor(nmove(historical.encode_ordinal(raw,self.quantile)),common,6),
            "R-CX32":historical.tensor(move,combined,32),
            "R-CX96":historical.tensor(move,combined,96),
            "R-MOVE":historical.tensor(move),
            "R-LEVEL":historical.tensor(x/self.historic_unit,common,6),
        },float(np.mean(np.abs(raw/self.unit)>12.))

    def metadata(self):
        return {"scale_floor_bps":self.floor,"reference_move_bps":self.ref,
                "move_ratio_train_std":self.unit,"g2_relative_edges":list(self.quantile.boundaries_bps),
                "g2_relative_centers":list(self.quantile.centers_bps),
                "fitted_affine_sha256":historical.digest(self.shared_mu,self.shared_sd,self.rich_mu,self.rich_sd)}
