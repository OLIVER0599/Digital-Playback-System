import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch
fig,ax=plt.subplots(figsize=(11,7)); ax.set_xlim(0,11); ax.set_ylim(0,7); ax.axis('off')
R,K='#d62828','#111111'
# rails
rails=[(5.6,'+9 V rail',R),(3.7,'GROUND rail (0 V)','#2a7f2a'),(1.8,'-9 V rail','#1d4ed8')]
for y,l,c in rails:
    ax.add_patch(Rectangle((3.6,y-0.12),6.6,0.24,color=c))
    ax.text(10.3,y,l,va='center',fontsize=11,color=c,weight='bold')
# batteries
def batt(x,y,name):
    ax.add_patch(FancyBboxPatch((x,y),1.7,1.2,boxstyle="round,pad=0.05",fc='#eee',ec=K,lw=2))
    ax.text(x+0.85,y+0.6,name+"\n9 V",ha='center',va='center',fontsize=11)
batt(0.3,4.6,'Battery 1'); batt(0.3,0.6,'Battery 2')
def wire(pts,c,lbl=None,lp=None):
    xs,ys=zip(*pts); ax.plot(xs,ys,color=c,lw=3,solid_capstyle='round')
    if lbl: ax.text(*lp,lbl,fontsize=10,color=c,weight='bold')
# battery 1: red top -> +9 rail ; black -> ground
wire([(2.1,5.5),(3.0,5.5),(3.0,5.6),(4.2,5.6)],R,'red',(2.2,5.7))
wire([(2.1,4.9),(2.7,4.9),(2.7,3.7),(4.2,3.7)],K,'black',(2.2,4.55))
# battery 2: red -> ground ; black -> -9
wire([(2.1,1.5),(2.9,1.5),(2.9,3.7),(4.2,3.7)],R,'red',(2.2,1.6))
wire([(2.1,0.9),(2.6,0.9),(2.6,1.8),(4.2,1.8)],K,'black',(2.2,0.55))
# op amp
ax.add_patch(Rectangle((6.0,2.55),1.6,0.0,color='w'))
ax.add_patch(FancyBboxPatch((6.1,2.4),1.7,1.0,boxstyle="round,pad=0.03",fc='#fff8dc',ec=K,lw=2))
ax.text(6.95,2.9,"741",ha='center',va='center',fontsize=13,weight='bold')
ax.plot([6.5,6.5],[5.6,3.45],color=R,lw=3); ax.text(5.0,4.7,"pin 7 (+SUPPLY)",fontsize=10,color=R,rotation=0)
ax.plot([7.4,7.4],[2.35,1.8],color='#1d4ed8',lw=3); ax.text(7.55,2.05,"pin 4 (-SUPPLY)",fontsize=10,color='#1d4ed8')
# uno gnd
ax.add_patch(FancyBboxPatch((8.4,4.0),1.4,0.7,boxstyle="round,pad=0.03",fc='#cfe8ff',ec=K,lw=2))
ax.text(9.1,4.35,"Uno GND",ha='center',va='center',fontsize=11)
ax.plot([9.1,9.1],[4.0,3.7],color=K,lw=3)
ax.text(0.3,6.5,"Split +/-9 V supply from two 9 V batteries, joined at a common ground",fontsize=12,weight='bold')
ax.text(0.3,0.1,"Battery 1 black and Battery 2 red share the ground rail. That junction is 0 V for the Uno, ladder bottom, and pot ground end.",fontsize=9.5)
plt.savefig('power.png',dpi=130,bbox_inches='tight',facecolor='white')
