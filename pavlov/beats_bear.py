"""One clock for picture and sound of the Wojtek film: 120 bpm, 24 fps, so a beat is exactly 12 frames.  All times in seconds inside the shot."""
BPM=120; BAR=2.0
DUR={'s11':.5,'s12':.5,'s15':.5,'s16':.5,'s17':.5,'s18':.5,'s24':2,'s25':2,'s26':3}
ST={}; q=0
for i in range(1,27): k='s%02d'%i; ST[k]=q*BAR; q+=DUR.get(k,1)
NB=q
B4=[0,.5,1.,1.5]
GUNS=dict(s03=B4,s11=[0,.5],s18=[.25,.75],s21=B4,s26=[i*.5 for i in range(11)])      # our guns fire
BOOMS=dict(s01=[(0,.8),(.5,.8),(1.,1.)],s02=[(0,.5),(1.,.6),(1.5,.5)],s04=[(0,1.),(1.,.9)],s12=[(0,.8),(.25,.6),(.5,.9),(.75,.7)],s13=[(0,.7),(1.,.8)],s14=[(0,.4),(1.,.5)],s15=[(0,.6),(.5,.7)],s16=[(0,.9),(.5,1.)],s17=[(.5,.6)],s19=[(0,1.4)],s20=[(1.5,.4)],s21=[(1.,.5)],s26=[(0,.8),(2.,.8),(4.,1.)])
