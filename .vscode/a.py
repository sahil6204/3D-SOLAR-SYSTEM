import matplotlib.pyplot as plt
import numpy as np
import math
from matplotlib.animation import FuncAnimation
u=90
q=60
Q=(math.pi/180)*q
g=9.8
k=math.sin(2*Q)
l=math.sin(Q)
m=math.cos(Q)
n=math.tan(Q)
t=2*u*k/g
R=u*u*2*k*m/g
x=np.linspace(R,0,100)
y=x*n*(1-x/R)
z=R*n/4*(x+1)/(x+1)
a=R/2
b=n*R/4
T=2*u*Q/g
plt.ion()
fig, ax=plt.subplots()
for i in range(0,round(R),round(R/10)):
 
  ax.scatter(a,b,color='r')
  ax.scatter(0,0,color='blue')
  ax.scatter(2*a,0,color='g')
  ax.text(a,b,f"({a:.1f},{b:.1f})")
  ax.text(0,0,f"({0:.1f},{0:.1f})")
  ax.text(R,0,f"({R:.1f},{0:.1f})")
  ax.legend(loc="upper right")
  r=0.1*R
  r1=0.12*R
  angle=np.linspace(0,Q,100)
  ax.plot(r*np.cos(angle),r*np.sin(angle),color='g')
  ax.text(0.12*R*np.cos(Q/2),0.12*R*np.sin(Q/2),f"({q} degree)")
ax.annotate(
    "", 
    xy=(r1 * np.cos(Q * 1.1), r1 * np.sin(Q * 1.1)),  # Arrow tip
    xytext=(0, 0),                                   # Start at origin
    arrowprops=dict(arrowstyle="-|>", color='b', lw=1.5, mutation_scale=30)
)
ax.annotate(
    "", 
    xy=(R,0),  # Arrow tip
    xytext=(0, 0),                                   # Start at origin
    arrowprops=dict(arrowstyle="<|-|>", color='b', lw=1.1, mutation_scale=15)
)
ax.annotate(
    "", 
    xy=(R/2,b),  # Arrow tip
    xytext=(R/2, 0),                                   # Start at origin
    arrowprops=dict(arrowstyle="<|-|>", color='b', lw=1.1, mutation_scale=15)
)
ax.text(R/2, 0.01*b, f"{R:.1f} m")
ax.text(R/2*1.01, b/2, f"{b:.1f} m")
plt.xlabel("Range (m)")
plt.ylabel("Height (m)")
plt.title(f"Projectile Trajectory (θ = {q}°)")
ax.grid(True, linestyle="--", alpha=0.4)

ax.set_xlim(0,R)
ax.set_ylim(0,b)
dot,=ax.plot([],[],'ro',markersize=0.01*R)
x2_list = []
y2_list = []
trail, = ax.plot([], [], 'y-', linewidth=2)
for t in np.linspace(0,T,100):
 x1=u*m*t
 y1=u*l*t-0.5*g*t*t
 x2_list.append(x1)
 y2_list.append(y1)
 trail.set_data(x2_list,y2_list)
 dot.set_data([x1],[y1])
 plt.pause(0.02)

plt.ioff()
plt.show()



   