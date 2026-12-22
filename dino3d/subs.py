#!/usr/bin/env python3
"""Subtitle track per episode. Input lines: "<start> <end> text", "|" breaks a line. Usage: subs.py <day> <in.txt> <out.ass>"""
import sys
day,src,out=sys.argv[1:4]
HEAD='''[Script Info]
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,DejaVu Sans,52,&H00FFFFFF,0,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,6,2,2,40,40,330,1
Style: D,DejaVu Sans,130,&H0020D0FF,0,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,10,4,8,40,40,190,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
f=lambda x:'0:%02d:%05.2f'%(x//60,x%60)
o=HEAD+'Dialogue: 1,%s,%s,D,,0,0,0,,{\\fad(150,200)}ДЕНЬ %s\n'%(f(.4),f(2.3),day)
last=0
for l in open(src,encoding='utf8'):
    if not l.strip(): continue
    a,b,x=l.strip().split(' ',2);a=float(a);b=float(b)
    assert a>=last-.01 and b>a,l
    last=b
    o+='Dialogue: 0,%s,%s,S,,0,0,0,,{\\fad(80,60)}%s\n'%(f(a),f(b),x.replace('|','\\N'))
open(out,'w',encoding='utf8').write(o)
