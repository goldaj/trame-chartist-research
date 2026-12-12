import numpy as np
import router_input as r
def run():
    base_get=r.get;base_pick=r.pick;env={}
    def watch_get():
        t,y,q,p,a=base_get();k=t>=r.stamp(2017)
        env.update(t=t[k],y=y[k].astype(bool))
        return t,y,q,p,a
    def watch_pick(x,fit,use,z,w,p,c):
        early=base_pick(x,fit,use,z,w,p,c)
        t,y=env['t'],env['y'];m=t>=r.stamp(2020)
        origin=t[m].min()-r.H
        print('first origin',str(np.datetime64(int(origin),'s')),'train min/max',str(np.datetime64(int(t[fit].min()),'s')),str(np.datetime64(int(t[fit].max()),'s')))
        for width in [0,20]:
            k=fit&(t<origin-width*r.H)
            alt=base_pick(x,k,use,z,w,p,c)[0];d=(alt==y).astype(int)-(early[0]==y)
            print('purge',width,'removed',int((fit&~k).sum()),'changed',int((alt[m]!=early[0][m]).sum()),
                  'result',r.ba(y[m],(alt==y)[m]),'delta',r.ba(y[m],d[m]))
        return early
    r.get=watch_get;r.pick=watch_pick;r.run()
if __name__=='__main__':run()
