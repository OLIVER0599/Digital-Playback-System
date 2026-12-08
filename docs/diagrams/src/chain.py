import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
fig,ax=plt.subplots(figsize=(13.4,3.9)); ax.set_xlim(0,13.4); ax.set_ylim(0,4); ax.axis('off')
K='#222'
blocks=[("Arduino Uno","Timer1 ISR, 8 kHz\nsample table in flash\nPORTD = 8 data bits",'#dbe9ff'),
        ("R-2R DAC","10 k / 20 k ladder\n+ 741 summing stage\nstaircase out",'#fff3cf'),
        ("Low-pass filter","Sallen-Key, 741\nf0 ≈ 3.25 kHz, Q ≈ 0.74\nsmooths the steps",'#e4f5e1'),
        ("Volume stage","inverting 741, 10 kΩ pot\nin the feedback\ngain 0 to -1",'#fde2e2'),
        ("Headphones","330 Ω series resistor\n3.5 mm jack\n(tabs 2 + 5 = L + R)",'#ece6f7')]
w=2.1; gap=0.6; x=0.3
for i,(t,d,c) in enumerate(blocks):
    ax.add_patch(FancyBboxPatch((x,1.0),w,2.1,boxstyle="round,pad=0.04",fc=c,ec=K,lw=2))
    ax.text(x+w/2,2.75,t,ha='center',va='center',fontsize=12.5,weight='bold')
    ax.text(x+w/2,1.85,d,ha='center',va='center',fontsize=9.6)
    if i<4: ax.add_patch(FancyArrowPatch((x+w+0.04,2.05),(x+w+gap-0.04,2.05),arrowstyle='-|>',mutation_scale=20,lw=2.2,color=K))
    x+=w+gap
ax.text(6.7,0.45,"Eight bits per sample, 8000 samples per second: digital on the left, a continuous voltage by the right.",ha='center',fontsize=10.5,style='italic')
ax.text(6.7,3.7,"Lab 4 audio playback chain",ha='center',fontsize=15,weight='bold')
fig.savefig("../chain.png",dpi=140,bbox_inches='tight',facecolor='white')
