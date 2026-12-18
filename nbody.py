import numpy as np
import matplotlib.pyplot as plt
#setting normalisedn constants
G=1.0
dmin=1.5
dt=0.01

# 1. Create the 3D window and canvas
fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='3d')
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

m,p,v=[],[],[]
dots,trails=[],[]
x_trails,y_trails,z_trails=[],[],[]

fig.patch.set_facecolor('black')
ax.set_facecolor('black')
ax.axis('off')

ax.set_xlim(-15, 15)
ax.set_ylim(-15, 15)
ax.set_zlim(-15, 15)

# Subtle xy-grid so you can judge distance clearly
grid = np.arange(-10, 11, 5)
Xg, Yg = np.meshgrid(grid, grid)
ax.plot_wireframe(Xg, Yg, np.zeros_like(Xg), color='cyan', linewidth=0.4, alpha=0.2)


n=int(input("Enter the number of Bodies:"))
acc=[n]
for i in range(0,n):
    m.append(float(input(f"Enter the mass of body{i+1}:")))
    pos_temp = []
    vel_temp = []
    for axis in ['x', 'y', 'z']:
        pos_temp.append(float(input(f"Enter {axis} position of body {i+1}: ")))
        vel_temp.append(float(input(f"Enter {axis} velocity of body {i+1}: ")))
        p.append(np.array(pos_temp))
        v.append(np.array(vel_temp))
for k in range(n):
    F=np.zeros(3)
    for l in range(n):
        if k!=l:
            d=p[l]-p[k]
            r=np.sqrt(np.sum(d**2))
            F+=G*m[k]*m[l]*d/r**3
    acc[k]=F/m[k]

    for i in range(n):
     v[k]+=acc[k]*dt
     p[k]+=v[k]*dt
colors = ['deepskyblue', 'orange', 'lime', 'cyan', 'magenta', 'yellow', 'white']
for a in range(0,n,1):
    c=colors[a%len(colors)]
    x_trails.append([])
    y_trails.append([])
    z_trails.append([])

    trail, = ax.plot([], [], [], '-', color=c, linewidth=1.2, alpha=0.7)
    dot, = ax.plot([], [], [], 'o', color=c, markersize=10)
    dots.append(dot)
    trails.append(trail)

for b in range(0,n-1,1):    
    x,y,z=p[b]
    x_trails[b].append(x)
    y_trails[b].append(y)
    z_trails[b].append(z)
    if len(x_trails[b])>40:
     x_trails[b].pop(0)
     y_trails[b].pop(0)
     z_trails[b].pop(0)

     trails[b].set_data([x],[y])
     trails[b].set_3d_properties([z])
     dots[b].set_data([x],[y])
     dots[b].set_3d_properties([z])
     plt.pause(0.002)  

plt.ioff
plt.show()   