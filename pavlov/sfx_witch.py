# sound effects of the Night Witches film, run inside music.py (STORY=witch)
for k,b_,g,p,far in[('s01',1.13,.9,-.2,0),('s01',1.36,.8,.3,0),('s01',1.62,.8,0,0),('s02',.10,.35,-.4,1),('s02',.62,.4,.4,0),('s02',1.12,.45,-.3,0),('s03',.35,.3,-.4,1),('s03',1.2,.3,.4,1),('s11',.02,1.,-.1,0),('s11',.26,.9,.2,0),('s11',.55,.9,0,0),('s12',.12,.5,-.4,0),('s12',.42,.55,.4,0),('s12',.80,.5,-.3,0),('s12',1.08,.6,.3,0),('s12',1.38,.55,-.4,0),('s12',1.72,.5,.3,0),('s13',.5,.5,.4,0),('s13',1.25,.55,-.4,0),('s13',1.6,.55,.3,0),('s15',.04,1.,0,0),('s15',.26,.8,-.3,0),('s15',.48,.8,.3,0),('s18',.15,.7,-.4,0),('s18',.5,.7,.4,0),('s18',.8,.8,0,0),('s19',.08,.5,-.4,0),('s19',.35,.5,.4,0),('s19',.62,.5,-.3,0),('s20',.05,.55,.3,0),('s20',.4,.55,-.3,0),('s20',.75,.6,.2,0),('s22',.0,.6,-.2,0),('s22',.55,.5,.4,0),('s22',1.1,.55,-.4,0),('s22',1.6,.5,.3,0)]: put(ST[k]+b_,boom(far=far),g,p)
def bed(a,z,x,g): d=z-a; x=x(d+.3); t=T(d+.3); e=np.minimum(1,np.minimum(t/.10,np.maximum(0,d+.3-t)/.28)); put(a,x[:len(e)]*e,g)
def motor(f=27.,sl=0.):   # five-cylinder radial: a sputter of low pulses
    def g(d): t=T(d); ph=2*np.pi*(f*t+sl*t*t/2); s=np.maximum(0,np.sin(ph))**6+.6*np.maximum(0,np.sin(ph*2.5+1))**8; x=lp(N(d),700)*s*2.2+np.sin(ph*2.5)*.35*s; return x/np.abs(x).max()
    return g
fire=lambda d: bp(N(d),90,700)*.6+np.convolve((rs.rand(int(d*SR))>.99965)*rs.uniform(.3,1,int(d*SR)),np.exp(-np.arange(300)/40)*rs.normal(size=300),'same')*1.2
wind=lambda d: bp(N(d),180,900)*(.6+.4*np.sin(2*np.pi*.35*T(d)))
def swish(d=1.): t=T(d); x=bp(N(d),300,2600)*np.sin(np.pi*t/d)**2.5; return x/np.abs(x).max()
def whistle(d,f0=1700,f1=600): t=T(d); return np.sin(2*np.pi*(f0*t+(f1-f0)*t*t/2/d))*np.minimum(1,t/.1)*np.linspace(.4,1,len(t))
put(0.,swish(1.2),.75,-.2); put(.25,swish(1.),.6,.3); bed(0,1.1,wind,.30); bed(0,1.1,fire,.10)
for k,g,f in(('s02',.55,30),('s03',.30,27),('s04',.40,26),('s12',.5,31),('s14',.7,34),('s15',.45,33),('s17',.8,33),('s19',.6,34),('s20',.6,35),('s26',.35,26)): i=int(k[1:]); bed(ST[k],ST['s%02d'%(i+1)] if i<26 else 25*BAR,motor(f),g)
bed(ST['s09'],ST['s09']+.85,motor(28,-9),.6); bed(ST['s09']+.8,ST['s10']+.3,wind,.55); bed(ST['s13'],ST['s14'],motor(29,8),.6); bed(ST['s22'],ST['s23'],motor(22,7),.55)
put(ST['s10']+.12,whistle(1.1),.10); put(ST['s18'],whistle(1.05,1500,800),.10); put(ST['s14']+.45,swish(.8),.9); put(ST['s02']+1.3,swish(.9),.6); put(ST['s17']+.45,swish(.8),.8)
put(ST['s05']+.75,shot(1),.9); put(ST['s05']+.75,lp(shot(),500),.8); put(ST['s16']+1.1,lp(shot(),2500),.4)
for k in('s02','s12','s19','s20','s22'): [put(ST[k]+a,lp(shot(),2200),.13,rs.uniform(-.7,.7)) for a in np.sort(rs.uniform(0,2 if k in('s02','s12','s22') else 1,18 if k in('s02','s12','s22') else 10))]
step=lambda: lp(N(.12),900)*np.exp(-T(.12)*45)
for k,n_,dt in(('s07',4,.55),('s08',4,.52),('s11',5,.18),('s23',4,.52)): [put(ST[k]+.1+i*dt,step(),.34,rs.uniform(-.3,.3)) for i in range(n_)]
bed(ST['s06'],ST['s08'],wind,.14); bed(ST['s07'],ST['s08'],fire,.08); bed(ST['s16'],ST['s17'],wind,.08); bed(ST['s21'],ST['s22'],wind,.14); bed(ST['s23'],ST['s24'],fire,.22); bed(ST['s11'],ST['s12'],fire,.14); bed(ST['s15'],ST['s16'],fire,.16)
clap=lambda d: sum(np.convolve((rs.rand(int(d*SR))>.99975),bp(N(.02),900,4000)*np.exp(-T(.02)*160),'same') for _ in range(4)); bed(ST['s24']+.4,ST['s24']+BAR,clap,.5)
for i in range(18):
    a=rs.uniform(ST['s24'],ST['s26']-.4); d=.09; t=T(d); f0=rs.uniform(3000,4600)
    for j in range(rs.randint(2,5)): put(a+j*.12,np.sin(2*np.pi*(f0*t+rs.uniform(-6000,6000)*t*t))*np.sin(np.pi*t/d)**2,.030,rs.uniform(-.8,.8))
