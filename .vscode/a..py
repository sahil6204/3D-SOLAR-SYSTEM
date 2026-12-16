import matplotlib.pyplot as plt
import numpy as np
import math
fig, ax=plt.subplots()
fig.patch.set_facecolor('black')          # Colors the outer white border black
ax.set_facecolor('black')                 # Colors the inside plot area black
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)  # Stretches plot to all 4 edges
ax.plot(0,0,'ro',markersize=25)

# 1. Stretch the 3D plot box to fill 100% of the window (removes margins)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

# 2. Automatically maximize the window on Windows
manager = plt.get_current_fig_manager()
try:
    manager.window.state('zoomed')       # Works for TkAgg backend on Windows
except AttributeError:
    manager.window.showMaximized()       # Works for QtAgg / PyQt backend on Windows

ax.text(-1,-1,"SUN", fontsize=8,color="#EA6506")
ax.set_xlim(-250,250)
ax.set_ylim(-200,200)
ax.set_aspect('equal') 
ax.set_facecolor('black')
dot1,=ax.plot([],[],'o',color="#00F2FFFF",markersize=16)
dot2,=ax.plot([],[],'o',color='darkred',markersize=12)
dot3,=ax.plot([],[],'o',color='peru',markersize=30)
dot,=ax.plot([],[],'o',color='grey',markersize=8)
dotb,=ax.plot([],[],color='dimgrey',markersize=8)
dot4,=ax.plot([],[],'o',color='wheat',markersize=20)
dot6,=ax.plot([],[],'*',color='yellow',markersize=4)

name1=ax.text(0,0,"Earth",fontsize=10,fontweight='bold',color="#00D9FF")
name2=ax.text(0,0,"Mars",fontsize=10,fontweight='bold',color='yellow')
name3=ax.text(0,0,"Jupiter",fontsize=10,fontweight='bold',color='red')
name4=ax.text(0,0,"Saturn",fontsize=10,fontweight='bold',color='red')
name=ax.text(0,0,"moon",fontsize=8,fontweight='bold',color='red')
name6=ax.text(0,0,"Halley's comet",fontsize=6,fontweight='bold',color='w')
# Separate lists for each planet
x1_list, y1_list = [], []
x2_list, y2_list = [], []
x3_list, y3_list = [], []
x4_list, y4_list = [], []
x_list, y_list =[],[]
xb_list, yb_list =[],[]
x6_list, y6_list =[],[]
# Separate trail lines for each planet
trail1, = ax.plot([], [], '-',color="#00FBFF27", linewidth=1)   # Earth's blue orbit
trail2, = ax.plot([], [], 'g-', linewidth=1,alpha=0.3)   # Mars's green orbit
trail3, = ax.plot([], [], 'y-', linewidth=1,alpha=0.3)#jupiter
trail, = ax.plot([], [],'w-', linewidth=1,alpha=0.3)   # moon
trailb, = ax.plot([], [], '--',color='dimgrey', linewidth=1,alpha=0.3)#atroidbelt
trail4, = ax.plot([], [],'w-', linewidth=1,alpha=0.3) #saturn
trail6, = ax.plot([], [],'w-', linewidth=1,alpha=0.3) #saturn
angles = np.random.uniform(0, 2 * np.pi, 1000)#Astroid Belt
radii = np.random.uniform(25, 35, 1000)
ax.plot(radii * np.cos(angles), radii * np.sin(angles), '.', color='darkgrey', markersize=2)
ang=np.random.uniform(0,2*np.pi,3000)#for background stars
radi = np.random.uniform(10, 10000, 3000)
ax.plot(radi * np.cos(ang), radi * np.sin(ang), '.', color='white', markersize=2,alpha=0.6)
ax.plot(radi * np.cos(ang), radi * np.sin(ang), '*', color='lightyellow',alpha=0.8, markersize=2)

saturn_ring, = ax.plot([], [], 'o', markerfacecolor='none', markeredgecolor='palegoldenrod', markersize=28, markeredgewidth=2, zorder=6)
arrow = ax.annotate(
    "",
    xy=(0,0),
    xytext=(0,0),
    arrowprops=dict(arrowstyle="-", color="#FFEA00B0", lw=2,alpha=0.5)
)  
while(1<2):
 for t in np.linspace(0,8*math.pi,5000):
  x1=10*np.cos(2*t)#for earth
  y1=10*np.sin(2*t)
  x1_list.append(x1)
  y1_list.append(y1)
  trail1.set_data(x1_list,y1_list)
  dot1.set_data([x1],[y1])
  name1.set_position((x1-0.8,y1-0.8))
  x2=15.2*np.cos(1.62*t)#for mars
  y2=15.2*np.sin(1.62*t)
  x2_list.append(x2)
  y2_list.append(y2)
  trail2.set_data(x2_list,y2_list)
  dot2.set_data([x2],[y2])
  name2.set_position((x2+0.8,y2+0.8))
  x3=48*np.cos(0.88*t)
  y3=48*np.sin(0.88*t)
  x3_list.append(x3)
  y3_list.append(y3)
  trail3.set_data(x3_list,y3_list)
  dot3.set_data([x3],[y3])
  name3.set_position((x3+0.8,y3+0.8)) 
  x=x1+2*np.cos(10*t)
  y=y1+2*np.sin(10*t)
  x_list.append(x)
  y_list.append(y)
  if len(x_list)>25:
   x_list.pop(0)
   y_list.pop(0)
  dot.set_data([x],[y])
  trail.set_data((x_list,y_list))
  name.set_position((x+0.3,y+0.3))
  x4=75*np.cos(0.33*t)              #saturn
  y4=75*np.sin(0.33*t)
  x4_list.append(x4)
  y4_list.append(y4)
  trail4.set_data(x4_list,y4_list)
  dot4.set_data([x4],[y4])
  name4.set_position((x4+0.8,y4+0.8))
  saturn_ring.set_data([x4], [y4])
  x6=100+105*np.cos(t)                     #for halley's comet
  y6=30*np.sin(t)
  x6_list.append(x6)
  y6_list.append(y6)
  if len(x6_list)>25:
   x6_list.pop(0)
   y6_list.pop(0)
  trail6.set_data(x6_list,y6_list)
  dot6.set_data([x6],[y6])
  name6.set_position((x6+0.8,y6+0.8))
  plt.pause(0.02)
  alp=np.arctan(y6/x6)
  arrow.xy=((x6+3*np.cos(alp), y6+3*np.sin(alp)))
  arrow.set_position((x6,y6))
  plt.pause(0.002)

plt.ioff()
plt.show()
