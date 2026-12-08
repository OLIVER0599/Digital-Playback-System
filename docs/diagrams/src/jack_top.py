import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyArrowPatch
fig,ax=plt.subplots(figsize=(13,8.6)); ax.set_xlim(0,13); ax.set_ylim(0,9); ax.axis('off')
K='#222'
ax.text(0.3,8.6,'Socket from ABOVE, the round hole facing you (front)',fontsize=14.5,weight='bold')
ax.text(0.3,8.1,'Jaycar PS0133 (3.5 mm stereo PCB socket), positions as measured on the real part. No manufacturer pinout is published.',fontsize=11,color='#b00020')
# body
ax.add_patch(Rectangle((2.2,2.6),4.8,4.4,fc='#3a3a3a',ec=K,lw=2.5))
ax.add_patch(Rectangle((3.4,1.7),2.4,0.9,fc='#c8c8c8',ec=K,lw=2))   # nut front
ax.add_patch(Circle((4.6,1.7),0.55,fc='white',ec=K,lw=2.5))
ax.text(6.2,1.75,'FRONT: round hole,\nthe plug goes in here',ha='left',va='center',fontsize=11.5,weight='bold')
ax.add_patch(FancyArrowPatch((4.6,0.15),(4.6,1.1),arrowstyle='-|>',mutation_scale=22,lw=2.5,color='#0b5fa5'))
ax.text(4.9,0.25,'plug direction',fontsize=10.5,color='#0b5fa5')
ax.text(4.6,7.3,'BACK',ha='center',fontsize=11.5,weight='bold')
tabs={1:(2.7,6.4),2:(2.6,4.6),3:(4.6,3.1),4:(6.0,4.7),5:(6.5,5.5)}
for n,(x,y) in tabs.items():
    ax.add_patch(Circle((x,y),0.32,fc='#e8c45a',ec=K,lw=2)); ax.text(x,y,str(n),ha='center',va='center',fontsize=14,weight='bold')
ax.text(2.0,4.6,'left',ha='right',va='center',fontsize=11); ax.text(7.5,5.5,'right',ha='left',va='center',fontsize=11)
# table
ax.text(8.9,7.4,'Measured with a tone test',fontsize=13,weight='bold')
rows=[('3','S  sleeve','GROUND (common ground)','#555'),('2','T  tip','left ear','#0b5fa5'),('5','R  ring','right ear','#b06000'),('1','TN  tip switch','not used, left empty','#888'),('4','RN  ring switch','not used, left empty','#888')]
y=6.7
for code,name,job,c in rows:
    ax.text(8.9,y,f'Tab {code}',fontsize=13,weight='bold',color=c); ax.text(8.9,y-0.35,f'{name}: {job}',fontsize=10.5,color=c); y-=0.95
ax.text(8.9,1.5,'Found by tone test: generator ground on one tab,\nsignal on another, headphones plugged in.\nPCB tabs grip a breadboard poorly: mine seated\nonly after straightening. Clip leads or soldered\nwires on tabs 2, 3 and 5 are safer.',fontsize=10.5,va='top')
plt.savefig('jack_top.png',dpi=130,bbox_inches='tight',facecolor='white')
