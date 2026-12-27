# sound effects of the Leo Major film, run inside music.py (STORY=leo)
for k,b_,g,p,far in[('s01',.5,.35,-.4,1),('s01',1.45,.35,.4,1),('s03',1.05,.6,-.4,0),('s04',.95,.4,.3,0),('s05',.3,.45,-.5,0),('s05',1.12,.95,.1,0),('s08',1.2,.3,-.4,1),('s10',.10,.8,-.3,0),('s10',.55,.7,.4,0),('s12',.12,.8,.2,0),('s12',.75,.8,-.4,0),('s12',1.4,.8,.4,0),('s15',.06,.95,-.2,0),('s15',.16,.6,.2,0),('s16',.55,.6,.3,0)]: put(ST[k]+b_,boom(far=far),g,p)
for i in range(11): put(ST['s10']+i/12,shot(),.34,.1)
for i in range(13): put(ST['s11']+i/13,shot(),.42,-.1)
for k in('s02','s05','s12'): [put(ST[k]+a,lp(shot(),1800),.10,rs.uniform(-.7,.7)) for a in np.sort(rs.uniform(0,2,16))]
put(ST['s02'],rumble(BAR),.5); put(ST['s14']+.05,lp(shot(),3000),.15); put(ST['s14']+.30,bp(N(.25),500,3000)*np.hanning(int(.25*SR)),.5); put(ST['s19']+.05,lp(shot(1),900),.9)
def bed(a,z,x,g): d=z-a; x=x(d+.3); t=T(d+.3); e=np.minimum(1,np.minimum(t/.12,np.maximum(0,d+.3-t)/.28)); put(a,x[:len(e)]*e,g)
fire=lambda d: bp(N(d),90,700)*.6+np.convolve((rs.rand(int(d*SR))>.99965)*rs.uniform(.3,1,int(d*SR)),np.exp(-np.arange(300)/40)*rs.normal(size=300),'same')*1.2
wind=lambda d: bp(N(d),180,900)*(.6+.4*np.sin(2*np.pi*.35*T(d)))
cheer=lambda d: sum(bp(N(d),f*.9,f*1.12)*(.6+.4*np.sin(2*np.pi*rs.uniform(2,6)*T(d)+i)) for i,f in enumerate((420,560,760,980,1300)))
step=lambda: lp(N(.12),900)*np.exp(-T(.12)*45)
bed(0,4*BAR,fire,.09); bed(ST['s16'],ST['s17'],fire,.20); bed(ST['s05'],ST['s06'],wind,.14); bed(ST['s08'],ST['s10'],wind,.08); bed(ST['s21'],ST['s22'],wind,.14); bed(ST['s23'],ST['s24'],wind,.10); bed(ST['s22'],ST['s23'],cheer,.30); bed(ST['s24']+.6,ST['s25'],cheer,.08); bed(ST['s26'],25*BAR,wind,.08)
for k,n_,dt in(('s03',4,.5),('s05',6,.19),('s08',8,.26),('s12',10,.2),('s16',4,.5),('s18',7,.15),('s20',7,.15),('s23',3,.65),('s26',11,.5)): [put(ST[k]+.1+i*dt,step(),.32,rs.uniform(-.3,.3)) for i in range(n_)]
t=T(2.2); [put(ST['s21']+.05+j*1.05,sum(np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,q in((196,1.4),(392,1.9),(471,2.4),(588,2.8),(784,3.4)))*.25,.8) for j in(0,1)]
for i in range(16):
    a=rs.uniform(ST['s24'],ST['s26']-.4); d=.09; t=T(d); f0=rs.uniform(3000,4600)
    for j in range(rs.randint(2,5)): put(a+j*.12,np.sin(2*np.pi*(f0*t+rs.uniform(-6000,6000)*t*t))*np.sin(np.pi*t/d)**2,.035,rs.uniform(-.8,.8))
