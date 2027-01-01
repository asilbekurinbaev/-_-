def coins(d,n):
    x=np.zeros(len(T(d)))
    for k in range(n):
        q=T(.12);f=3200+3600*rng.random();i=rng.integers(0,len(x)-len(q));x[i:i+len(q)]+=np.sin(2*np.pi*f*q)*np.exp(-q*42)*rng.random()
    return x
S_(0,sea(7.2),.15);S_(0,boom(),.35);S_(5,coins(1.6,14),.06)
for b in range(1,10):S_(b,creak(.4,34),.035)
S_(9.7,creak(.8,26),.18);S_(10.02,boom(),.6);S_(10.02,crack(.7),.35);S_(11.2,thunder(),.3);S_(10,fire(24),.10)
for b in range(13,17):S_(b,thud(),.35);S_(b,creak(.3,40),.05)
S_(18.35,whoosh(.5,250,1500,.6),.30);land(19,1.2);clang(19,1.5);clang(19.35,.5);clang(19.6,.3)
for b in range(31,39):S_(b,creak(.35,38),.05,.5*(-1)**b);S_(b,thud(),.35)
S_(34,fire(8),.10)
for b in(43,44):ram(b);clang(b,.8);cheer(.5,.10,b)
land(45,1.1);S_(45,thunder(),.6);S_(46,thunder(),.45);S_(45,sea(2.0),.30);cheer(6,.15,45);S_(45,horn(2.6,98),.2);S_(45,rainb(1.5),.07)
sl((47,48,49,52,53));S_(50,crack(1),.55);S_(50,splash(1.5),.5);S_(51,crack(1),.5);S_(51,splash(1.4),.45);S_(50,boom(),.4);S_(51,boom(),.4);S_(47,fire(5),.14)
S_(54,sea(3.6),.12);S_(58.4,lp(nz(5),500),.03);S_(62.4,creak(.4,44),.04)
for b in(62.6,63.4,64.2,65):S_(b,thud(),.09);S_(b,crack(.2),.05)
S_(66,boom(),.7);S_(66,horn(3.6,73),.20);S_(66,sea(7),.16);S_(70,horn(2.8,98),.08);S_(74,boom(),.5)
