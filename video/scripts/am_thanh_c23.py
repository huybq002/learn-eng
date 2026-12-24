"""Âm thanh cho tập 1, cảnh 2 và 3."""
import sys;sys.path.insert(0,'scripts');import am_thanh_lib as A
from am_thanh_lib import *
A.nap('tap01-c23');s,e,w,add=A.s,A.e,A.w,A.add
nhac=A.nhac
# --- Cảnh 2: sáng sớm, chim hót, nhạc nhẹ
for t in(.4,1.9,3.3):A.chim(t)
nhac(.6,w('early',8)-.2,88);k=w('early',8)-.15
for i in range(3):add(k+i*.17,boom(.16,150));add(k+i*.17,.05*noise(.08,3,40))
nhac(s('prac'),e('h2')+.9,104);A.chim(s('prac')+1.2)
coo=lambda t0,g=.09:[add(t0+i*.2,g*np.sin(pi2*(330*tt(.17)+9*np.sin(pi2*26*tt(.17))))*np.sin(np.pi*tt(.17)/.17)) for i in range(3)]
coo(e('h1')+.35);add(e('h1')+.35,boing(.08));coo(e('h2')+.15);add(e('h2')+.15,tone(1318,.5,6,.06))
add(e('h2')+.05+.85+.3,whoosh(.25,.06));add(e('h2')+.05+.85+.55,tone(98,.9,3,.12));add(e('h2')+1.45,tone(103.8,.9,3,.10))
add(s('ah')-.03,boom(.35,120));add(s('ah'),slide(400,1300,.35,.07))
for i in range(12):add(s('ah')+i*.075,.05*noise(.06,5,30))
add(s('ah')+.55,slide(1500,600,.8,.03));add(s('ah')+1.35,boing(.08))
nhac(s('tom')-.1,e('tom')+.5,108)
for i in range(6):add(e('tom')+.1+.45+i*.2,slide(900-i*90,260,.3,.055))
add(w('nice',2),boing(.2));add(e('nice')+.4,slide(400,130,.8,.06))
nhac(s('good')-.1,s('cups')-.15,116);c=w('good',3)-.1
for i in range(5):add(c+i*.09,tone(2400+(i%3)*500,.12,35,.035))
# --- Cảnh 3
nhac(s('cups')-.12,s('milk')-.12,138)
for i in(0,3,6,10,14):add(w('cups',i)-.2,whoosh(.24,.07));add(w('cups',i)-.05,tone(784,.2,14,.05))
for i in range(4):add(s('yes')+i*.35,boing(.05))
add(w('milk',4)-.08,tone(1046,.8,5,.09));add(w('milk',4)+.02,tone(1318,.8,5,.08));add(w('milk',4)+.12,tone(1568,.9,5,.08))
for i,f in enumerate((130.8,164.8,196,261.6)):add(s('mach')-.45+i*.05,tone(f,2.2,1.4,.07))
drone(s('never')-.12,w('never',1)-.1,.05);add(w('never',0)-.05,boom(.35));add(w('never',1)-.08,.06*noise(.25,2,9))
for i in(4,5,6):add(w('hear',i)-.03,boom(.3+.04*(i-4),100))
A.lang(e('hear')+.1,s('nooo'));drone(e('hear')+.05,s('nooo')-.06,.05);q=e('hear')
for i in range(6):add(q+.15+i*.26*(1-i*.04),boom(.16+.03*i,60))
add(q+1.58,.09*noise(.06,2,50));add(s('nooo')-.05,slide(500,160,1.5,.05))
f=e('nooo')+.05;add(f,.24*noise(1.0,3,3.4));add(f,boom(.55));add(f,slide(200,1400,.3,.06))
add(f+1.1,slide(700,180,.75,.05))
for t in(2.0,2.35):add(f+t,tone(1500,.07,60,.09))
add(w('said2',2)-.05,boom(.3));nhac(s('mean'),s('def')-.2,92);add(w('mean',1)-.1,tone(740,.4,8,.06))
nhac(s('def')-.1,s('wr')-.2,120)
for i in(3,5,8):add(w('def',i)-.1,whoosh(.2,.05));add(w('def',i)+.15,tone(150,.25,12,.14))
for i in range(int((e('wr')-s('wr'))/.13)):add(s('wr')+i*.13,.022*noise(.09,2,16))
nhac(s('towel')-.1,e('towel')+2.0,112);add(e('towel')+.8,boing(.16))
for i,fq in enumerate((784,988,1175)):add(e('towel')+1.6+i*.09,tone(fq,.6,6,.07))
A.xuat('mix-c23.wav')
