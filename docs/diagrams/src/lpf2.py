import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
fig,ax=plt.subplots(figsize=(13,7.5)); ax.set_xlim(0,14); ax.set_ylim(0,8.9); ax.axis('off')
K='#222'
def w(xs,ys): ax.plot(xs,ys,color=K,lw=2,solid_capstyle='round')
def dot(x,y): ax.plot(x,y,'o',color=K,ms=7)
def hres(x0,x1,y,lab):
    m=(x0+x1)/2; a=x0+(x1-x0)*0.2; b=x1-(x1-x0)*0.2
    w([x0,a],[y,y]); w([b,x1],[y,y])
    n=6; xs=[a+(b-a)*i/n for i in range(n+1)]; ys=[y]+[y+(0.22 if i%2==0 else -0.22) for i in range(n-1)]+[y]
    w(xs,ys); ax.text(m,y+0.45,lab,ha='center',fontsize=12,weight='bold')
def hcap(x0,x1,y,lab,dy=0.5,lx=None):
    m=(x0+x1)/2; w([x0,m-0.12],[y,y]); w([m+0.12,x1],[y,y])
    w([m-0.12]*2,[y-0.4,y+0.4]); w([m+0.12]*2,[y-0.4,y+0.4])
    ax.text(m,y+dy,lab,ha='center',fontsize=11,weight='bold')
def vcap(x,y0,y1,lab):
    m=(y0+y1)/2; w([x,x],[y0,m+0.12]); w([x,x],[m-0.12,y1])
    w([x-0.4,x+0.4],[m+0.12]*2); w([x-0.4,x+0.4],[m-0.12]*2)
    ax.text(x-0.6,m,lab,fontsize=11,weight='bold',va='center',ha='right')
def gnd(x,y):
    w([x,x],[y,y-0.25])
    for i,l in enumerate([0.5,0.32,0.14]): w([x-l,x+l],[y-0.25-0.15*i]*2)
# input
ax.text(0.3,4.0,'Vin\n(from DAC\nop-amp, pin 6)',ha='right',va='center',fontsize=11)
dot(0.5,4.6) if False else None
ax.plot(0.5,4.6,'o',mfc='white',mec=K,ms=9)
ax.text(0.3,4.6,'Vin',ha='right',va='center',fontsize=12,weight='bold')
ax.texts[0].remove()
w([0.5,1.5],[4.6,4.6]); hres(1.5,3.5,4.6,'R1 = 330 Ω'); w([3.5,4.0],[4.6,4.6]); dot(4.0,4.6)
ax.text(4.0,4.15,'A',fontsize=12,ha='center',va='top')
hres(4.0,6.0,4.6,'R2 = 330 Ω'); w([6.0,7.0],[4.6,4.6]); dot(7.0,4.6)
ax.text(7.0,4.15,'B',fontsize=12,ha='center',va='top')
# C2
w([7.0,7.0],[4.6,3.6]) ; vcap(7.0,3.6,2.6,'C2 = 100 nF (104)'); w([7,7],[2.6,2.3]); gnd(7.0,2.3)
# op amp
ax.add_patch(Polygon([[8.4,5.4],[8.4,2.6],[11.4,4.0]],fc='#f4f1e8',ec=K,lw=2))
w([7.0,8.4],[4.6,4.6]); ax.text(8.55,4.6,'+',fontsize=16,va='center'); ax.text(8.55,3.4,'–',fontsize=18,va='center')
ax.text(7.7,4.75,'pin 3',fontsize=10,ha='center'); ax.text(7.75,3.25,'pin 2',fontsize=10,ha='center',va='top')
ax.text(9.2,4.0,'741',fontsize=13,weight='bold',va='center')
# supplies
w([9.8,9.8],[4.95,5.9]); ax.text(9.8,6.0,'+9 V  (pin 7)',ha='center',fontsize=11,color='#b00020',weight='bold')
w([9.8,9.8],[3.05,2.1]); ax.text(9.8,1.8,'–9 V  (pin 4)',ha='center',fontsize=11,color='#0b5fa5',weight='bold')
# output
w([11.4,12.6],[4.0,4.0]); dot(12.6,4.0); ax.text(11.9,4.15,'pin 6',fontsize=10,ha='center')
w([12.6,13.4],[4.0,4.0]); ax.plot(13.4,4.0,'o',mfc='white',mec=K,ms=9); ax.text(13.4,4.35,'Vout',fontsize=12,ha='center',weight='bold')
# feedback pin2->pin6
w([8.4,8.0],[3.4,3.4]); w([8.0,8.0],[3.4,3.0-1.1+0.0]) ; 
w([8.0,8.0,12.6,12.6],[3.4,1.1,1.1,4.0]); ax.text(10.3,1.25,'direct wire: pin 2 to pin 6  (unity gain)',ha='center',fontsize=10,style='italic')
# C1 pair
def capmid(x0,x1,y):
    m=(x0+x1)/2; w([x0,m-0.12],[y,y]); w([m+0.12,x1],[y,y]); w([m-0.12]*2,[y-0.35,y+0.35]); w([m+0.12]*2,[y-0.35,y+0.35])
w([4.0,4.0,5.8],[4.6,6.8,6.8])
capmid(5.8,8.6,6.8)
w([8.6,12.6,12.6],[6.8,6.8,4.0])
ax.text(7.2,7.4,'C1 = 220 nF  (marked 224)',ha='center',fontsize=11,weight='bold')
ax.text(7.0,0.45,'Unity-gain Sallen-Key low-pass: C1/C2 = 2.2 (Q = 0.74, near Butterworth),  f0 = 1 / (2π R √(C1·C2)) ≈ 3.25 kHz',ha='center',fontsize=12)
ax.text(0.2,8.6,'Lab 4, 4-6/4-7 filter  (R1 = R2 = 330 Ω)',fontsize=13,weight='bold')
plt.savefig('lpf_circuit_v2.png',dpi=130,bbox_inches='tight',facecolor='white')
