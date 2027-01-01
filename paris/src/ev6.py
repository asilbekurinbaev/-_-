sl(range(0,6));cheer(3.2,.10,0);S_(5,lp(nz(4),420)*np.linspace(.2,1,len(T(4))),.09);S_(5,whoosh(3.2,200,900,.6),.10)
for b in(7.4,8.1,8.8):S_(b,hiss(.4),.05,.5*(-1)**int(b*2))
S_(10.02,boom(),.55);S_(11.2,thunder(),.3);S_(10,fire(12),.05)
def cough_():
    x=T(.22);return bp(nz(.22),260,1500)*np.exp(-x*17)*np.minimum(1,x*200)
for b in(9.4,9.7,12.1,14.3,14.6,16.8,18.4,18.7,20.6):S_(b,cough_(),.16,.7*(-1)**int(b*3))
for b in(13,15,17,19):S_(b,thud(),.3)
def choir(d,f=196):
    t=T(d);x=sum(np.sin(2*np.pi*f*k*t*(1+c)+c*900)*a for k,a in((1,1),(1.5,.6),(2,.5),(3,.25)) for c in(-.003,0,.0035));return x*np.minimum(1,t*2)*np.minimum(1,(d-t)*2)*.16
S_(28.7,creak(1.0,24),.16);S_(30,thunder(),.45);S_(30,choir(9.4),.11)
for b in range(31,39):S_(b,boom(),.32)
S_(39,choir(4,175),.06);S_(43,boom(),.4);S_(44,boom(),.5)
land(45,1.1);S_(45,choir(6.2,147),.18)
for b in range(46,53):land(b,.45);S_(b,whoosh(.5,300,2000,.6),.25);S_(b+.5,whoosh(.35,1500,5000,.5),.12);S_(b+.5,metal(1),.14)
land(53,1.1);S_(53,hiss(1.4),.30);S_(53,metal(1),.4)
def coins(d,n):
    x=np.zeros(len(T(d)))
    for k in range(n):
        q=T(.12);f=3200+3600*rng.random();i=rng.integers(0,len(x)-len(q));x[i:i+len(q)]+=np.sin(2*np.pi*f*q)*np.exp(-q*42)*rng.random()
    return x
S_(54,coins(1.7,60),.12);S_(56,coins(2.6,16),.05);S_(54,fire(8),.05);S_(66,boom(),.5);S_(66,horn(3,82),.14);S_(66,sea(3.6),.13);S_(71,metal(1),.12);S_(72.6,creak(.9,30),.12);S_(74,boom(),.35)
