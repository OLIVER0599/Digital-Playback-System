import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, math, cmath
from matplotlib.patches import Polygon, Rectangle
fig,ax=plt.subplots(figsize=(15,8)); ax.set_xlim(0,16.5); ax.set_ylim(0,8.8); ax.axis('off')
K='#222'
def w(xs,ys,c=K): ax.plot(xs,ys,color=c,lw=2.5,solid_capstyle='round')
def dot(x,y): ax.plot(x,y,'o',color=K,ms=8)
def zig(x0,x1,y,lab,ly=0.5):
    a=x0+(x1-x0)*0.2;b=x1-(x1-x0)*0.2;n=6
    w([x0,a],[y,y]);w([b,x1],[y,y])
    xs=[a+(b-a)*i/n for i in range(n+1)];ys=[y]+[y+(0.22 if i%2==0 else -0.22) for i in range(n-1)]+[y]
    w(xs,ys); ax.text((x0+x1)/2,y+ly,lab,ha='center',fontsize=12,weight='bold')
def gnd(x,y):
    w([x,x],[y,y-0.25])
    for i,l in enumerate([0.5,0.32,0.14]): w([x-l,x+l],[y-0.25-0.15*i]*2)
Y=4.8
ax.plot(0.5,Y,'o',mfc='white',mec=K,ms=9); ax.text(0.3,Y,'Vin\n(from LPF\npin 6)',ha='right',va='center',fontsize=11,weight='bold')
w([0.5,1.8],[Y,Y]); w([1.8,2.1],[Y,Y]); m=2.7
w([2.1,m-0.12],[Y,Y]); w([m+0.12,3.3],[Y,Y]); w([m-0.12]*2,[Y-0.4,Y+0.4]); w([m+0.12]*2,[Y-0.4,Y+0.4])
ax.text(m,Y+0.6,'C = 220 nF\n(marked 224)',ha='center',fontsize=11.5,weight='bold')
w([3.3,4.2],[Y,Y]); zig(4.2,6.3,Y,'R1 = 10 kΩ'); w([6.3,7.2],[Y,Y]); dot(7.2,Y)
ax.text(7.2,Y-0.45,'pin 2 node',fontsize=10,ha='center',va='top')
ax.add_patch(Polygon([[8.4,5.6],[8.4,2.6],[11.4,4.1]],fc='#f4f1e8',ec=K,lw=2))
w([7.2,8.4],[Y,Y]); ax.text(8.55,Y,'–',fontsize=18,va='center'); ax.text(8.55,3.4,'+',fontsize=16,va='center')
ax.text(7.9,Y+0.12,'pin 2',fontsize=10,ha='center',va='bottom')
ax.text(9.2,4.1,'741',fontsize=13,weight='bold',va='center')
w([8.4,7.4,7.4],[3.4,3.4,2.9]); gnd(7.4,2.9); ax.text(7.2,3.5,'pin 3',fontsize=10,ha='right',va='bottom')
# supplies
w([9.8,9.8],[4.95,5.9]); ax.text(9.8,6.0,'+9 V (pin 7)',ha='center',fontsize=11,color='#b00020',weight='bold')
w([9.8,9.8],[3.25,2.2]); ax.text(9.8,1.9,'–9 V (pin 4)',ha='center',fontsize=11,color='#0b5fa5',weight='bold')
# output
w([11.4,12.6],[4.1,4.1]); dot(12.6,4.1); ax.text(12.0,4.25,'pin 6',fontsize=10,ha='center')
# feedback pot
w([7.2,7.2,8.0],[Y,7.0,7.0]); zig(8.0,10.8,7.0,'',0); w([10.8,12.6,12.6],[7.0,7.0,4.1])
ax.annotate('',xy=(9.4,7.12),xytext=(9.4,7.8),arrowprops=dict(arrowstyle='-|>',lw=2.5,color=K))
w([9.4,11.7,11.7],[7.8,7.8,7.0]); dot(11.7,7.0)
ax.text(9.4,8.15,'10 kΩ pot used as a variable resistor  =  the VOLUME knob',ha='center',fontsize=12,weight='bold')
ax.text(7.0,6.2,'outer leg 1\nto pin 2',fontsize=10,ha='right')
ax.text(11.9,7.5,'wiper and outer leg 2\nboth to pin 6',fontsize=10,ha='left')
# speaker branch
w([12.6,13.2],[4.1,4.1]); zig(13.2,14.8,4.1,'330 Ω',0.45); w([14.8,15.4,15.4],[4.1,4.1,3.7])
ax.add_patch(Rectangle((14.9,2.5),1.0,1.2,fc='#e8e8e8',ec=K,lw=2)); ax.text(15.4,3.1,'8 Ω\nspeaker',ha='center',va='center',fontsize=10.5,weight='bold')
w([15.4,15.4],[2.5,2.1]); gnd(15.4,2.1)
ax.text(0.3,8.5,'Volume-control stage (inverting amplifier with a high-pass input), reconstructed from the lab text',fontsize=14,weight='bold')
ax.text(0.3,0.75,'Gain = –(pot setting) / 10 kΩ, from 0 up to –1.   High-pass corner = 1/(2π·R1·C) ≈ 72 Hz.',fontsize=12.5)
ax.text(0.3,0.25,'The 330 Ω keeps the speaker current within what a 741 can supply.',fontsize=12.5)
plt.savefig('volume_stage.png',dpi=130,bbox_inches='tight',facecolor='white')
R,C=10e3,220e-9
print('fc',1/(2*math.pi*R*C))
for f in (10,100,1000):
    s=1j*2*math.pi*f*R*C; H=-(s/(1+s))
    print(f, round(abs(H),3), round(math.degrees(cmath.phase(H)),1), 'out pp', round(2*abs(H),3))
