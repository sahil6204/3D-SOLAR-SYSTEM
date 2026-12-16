import matplotlib.pyplot as plt
import numpy as np
plt.ion()
# 1. Create the 3D window and canvas
fig = plt.figure(figsize=(5, 5))
ax = fig.add_subplot(111, projection='3d')
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

# 1. Stretch the 3D plot box to fill 100% of the window (removes margins)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)

# 2. Automatically maximize the window on Windows
manager = plt.get_current_fig_manager()
try:
    manager.window.state('zoomed')       # Works for TkAgg backend on Windows
except AttributeError:
    manager.window.showMaximized()       # Works for QtAgg / PyQt backend on Windows

# 2. Make the background deep space black
fig.patch.set_facecolor('black')
ax.set_facecolor('black')
ax.axis('off') # Hides the grey 3D grid walls for a cleaner space look

ax.set_xlim(-100, 100)
ax.set_ylim(-100, 100)
ax.set_zlim(-100, 100)


# 4. Plot the Sun at (0, 0, 0) with a soft outer glow + bright core




# 5. Add the "SUN" label slightly above it in Z

x_list,y_list,z_list=[],[],[]
xm_list,ym_list,zm_list=[],[],[]
xma_list,yma_list,zma_list=[],[],[]
xj_list,yj_list,zj_list=[],[],[] 
xme_list,yme_list,zme_list=[],[],[]
xv_list,yv_list,zv_list=[],[],[]
xh_list,yh_list,zh_list=[],[],[]
xs_list,ys_list,zs_list=[],[],[]
xu_list,yu_list,zu_list=[],[],[]
xn_list,yn_list,zn_list=[],[],[]
xsun_list,ysun_list,zsun_list=[],[],[]
traile, = ax.plot([], [], [], '-', color='yellow', linewidth=1.5)
dote, = ax.plot([], [], [], 'o', color='deepskyblue', markersize=8)
labele = ax.text(0, 0, 0, "Earth", color='white', fontsize=9, fontweight='bold')

trailm, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotm, = ax.plot([], [], [], 'o', color='grey', markersize=4)
labelm = ax.text(0, 0, 0, "moon", color='white', fontsize=6, fontweight='bold')

trailma, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotma, = ax.plot([], [], [], 'o', color="#FF3300C4", markersize=7)
labelma = ax.text(0, 0, 0, "mars", color='white', fontsize=9, fontweight='bold')

trailj, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotj, = ax.plot([], [], [], 'o', color="#FFAA00", markersize=15)
labelj = ax.text(0, 0, 0, "Jupiter", color='white', fontsize=9, fontweight='bold')

trailme, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotme, = ax.plot([], [], [], 'o', color="#00FFAE1B", markersize=5)
labelme = ax.text(0, 0, 0, "Mercury", color='white', fontsize=6, fontweight='bold')

trailv, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotv, = ax.plot([], [], [], 'o', color="#FFAA00", markersize=5)
labelv = ax.text(0, 0, 0, "Venus", color='white', fontsize=9, fontweight='bold')

trailh, = ax.plot([], [], [], '-', color='white', linewidth=1)
doth, = ax.plot([], [], [], 'o', color="#FF7300", markersize=12)
labelh = ax.text(0, 0, 0, "Halley's Comet", color='white', fontsize=7, fontweight='bold')

trails, = ax.plot([], [], [], '-', color='white', linewidth=1)
dots, = ax.plot([], [], [], 'o', color="#FFAA00", markersize=10)
labels = ax.text(0, 0, 0, "Saturn", color="#EEFF0041", fontsize=7, fontweight='bold')

trailsun, = ax.plot([], [], [], '-', color='white', linewidth=1,alpha=0.5)
dotsun, = ax.plot([], [], [], 'o', color="#FFAA00", markersize=26)
labelsun = ax.text(0, 0, 0, "SUN", color="#5D00FFFF", fontsize=7, fontweight='bold')

trailu, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotu, = ax.plot([], [], [], 'o', color="#FFAA00", markersize=9)
labelu = ax.text(0, 0, 0, "Uranus", color="#5D00FFFF", fontsize=8, fontweight='bold')

trailn, = ax.plot([], [], [], '-', color='white', linewidth=1)
dotn, = ax.plot([], [], [], 'o', color="#6200FF", markersize=12)
labeln = ax.text(0, 0, 0, "Neptune", color="#00D5FFFF", fontsize=10, fontweight='bold')

# for zoom feature
def on_key(event):
    scale = 0.8 if event.key in ['+', '='] else (1.25 if event.key == '-' else None)
    if scale:
        ax.set_xlim([x * scale for x in ax.get_xlim()])
        ax.set_ylim([y * scale for y in ax.get_ylim()])
        ax.set_zlim([z * scale for z in ax.get_zlim()])
        fig.canvas.draw_idle()

fig.canvas.mpl_connect('key_press_event', on_key)

angles = np.random.uniform(0, 2 * np.pi, 500)#Astroid Belt
radii = np.random.uniform(25, 35, 500)
astz_offset = np.random.uniform(-1.0, 1.0, 500) 
belt_plot, =ax.plot([],[],[], '.', color='darkgrey', markersize=2)


saturn_ring, = ax.plot([], [], [], 'o', markerfacecolor='none', markeredgecolor='palegoldenrod', markersize=28, markeredgewidth=2, zorder=6)

rp=np.random.uniform(500,502,1000)
t1=np.random.uniform(0,2*np.pi,1000)
t2=np.random.uniform(0,2*np.pi,1000)
ax.plot(rp*np.cos(t1),rp*np.sin(t2)*np.sin(t1),rp*np.sin(t2)*np.cos(t1),'.',color='white',alpha=0.9,markersize=0.4)
rp=np.random.uniform(500,502,1000)
t1=np.random.uniform(0,2*np.pi,1000)
t2=np.random.uniform(0,2*np.pi,1000)
ax.plot(rp*np.cos(t1),rp*np.sin(t2)*np.sin(t1),rp*np.sin(t2)*np.cos(t1),'*',color='yellow',alpha=0.9,markersize=0.6)

k=np.pi/9
for t in np.linspace(0,8*np.pi,5000):
    w=5
    xsun=0
    ysun=0
    zsun=10*t*w #for sun
    xsun_list.append(xsun)
    ysun_list.append(ysun)
    zsun_list.append(zsun)
    trailsun.set_data(xsun_list,ysun_list)
    trailsun.set_3d_properties(zsun_list)
    dotsun.set_3d_properties([zsun])
    dotsun.set_data([xsun], [xsun])
    labelsun.set_3d_properties((zsun+1))
    labelsun.set_position((xsun, ysun))
   


    x=xsun+10*np.sin(w*t)#for Earth
    r1=10*np.cos(k)
    y=xsun+r1*np.cos(w*t)
    z=zsun+r1*np.sin(w*t)
    x_list.append(x)
    y_list.append(y)
    z_list.append(z)
    traile.set_data(x_list,y_list)
    traile.set_3d_properties(z_list)
    dote.set_data([x],[y])
    dote.set_3d_properties([z])
    labele.set_position((x + 1, y + 1))
    labele.set_3d_properties((z+0.5))
   
    xm=xsun+x+2*np.sin(w*15*t)
    rm=2*np.sin(w*15*t)
    ym=xsun+y+rm*np.cos(w*15*t)
    zm=z+rm*np.sin(w*15*t)
    xm_list.append(xm)#for moon
    ym_list.append(ym)
    zm_list.append(zm)
    dotm.set_data([xm],[ym])
    dotm.set_3d_properties([zm])
    labelm.set_position((xm + 0.5, ym + 0.5))
    labelm.set_3d_properties((zm+0.5))
    

    xma=xsun+15.2*np.sin(w*1.62*t)
    r2=15.2*np.cos(k)
    yma=ysun+r2*np.cos(w*1.62*t)
    zma=zsun+r2*np.sin(w*1.62*t)
    xma_list.append(xma)#for mars
    yma_list.append(yma)
    zma_list.append(zma)
    dotma.set_data([xma],[yma])
    dotma.set_3d_properties([zma])
    trailma.set_data(xma_list,yma_list)
    trailma.set_3d_properties(zma_list)
    labelma.set_position((xma + 0.5, yma + 0.5))
    labelma.set_3d_properties((zma+0.5))
     

    xj=xsun+48*np.sin(w*0.88*t)#for Jupiter
    r3=48*np.cos(np.pi/6)
    yj=ysun+r3*np.cos(w*0.88*t)
    zj=zsun+r3*np.sin(0.88*t*w)/5
    xj_list.append(xj)
    yj_list.append(yj)
    zj_list.append(zj)
    dotj.set_data([xj],[yj])
    dotj.set_3d_properties([zj])
    trailj.set_data(xj_list,yj_list)
    trailj.set_3d_properties(zj_list)
    labelj.set_position((xj + 0.5, yj + 0.5))
    labelj.set_3d_properties((zj+0.5))
    

    xv=xsun+7.2*np.sin(1.5*t*w)#for Venus
    r4=7.2*np.cos(k)
    yv=xsun+r4*np.cos(1.5*t*w)
    zv=zsun+r4*np.sin(1.5*t*w)
    xv_list.append(xv)
    yv_list.append(yv)
    zv_list.append(zv)
    dotv.set_data([xv],[yv])
    dotv.set_3d_properties([zv])
    trailv.set_data(xv_list,yv_list)
    trailv.set_3d_properties(zv_list)
    labelv.set_position((xv + 0.5, yv + 0.5))
    labelv.set_3d_properties((zv+0.5))
    

    xme=xsun+3.9*np.sin(0.88*t*w)#for Mercury
    r5=3.9*np.cos(k)
    yme=ysun+r5*np.cos(0.88*t*w)
    zme=zsun+r5*np.sin(0.88*t*w)/5
    xme_list.append(xme)
    yme_list.append(yme)
    zme_list.append(zme)
    dotme.set_data([xme],[yme])
    dotme.set_3d_properties([zme])
    trailme.set_data(xme_list,yme_list)
    trailme.set_3d_properties(zme_list)
    labelme.set_position((xme + 0.5, yme + 0.5))
    labelme.set_3d_properties((zme+0.5))

    xh=xsun+50+50*np.cos(t*w)                  #for halley's comet
    r6=np.cos(np.pi/9)
    yh=xsun+30+30*r6*np.cos(t*w)
    zh=zsun+30*r6*np.sin(t*w)
    xh_list.append(xh)
    yh_list.append(yh)
    zh_list.append(zh)
    doth.set_data([xh],[yh])
    doth.set_3d_properties([zh])
    labelh.set_position((xh + 1, yh + 1))
    labelh.set_3d_properties((zh+1))

    xs=xsun+75*np.sin(0.7*t*w)#for Jupiter
    r7=75*np.cos(np.pi/6)
    ys=xsun+r7*np.cos(0.7*t*w)
    zs=zsun+r7*np.sin(0.7*t*w)/5
    xs_list.append(xs)
    ys_list.append(ys)
    zs_list.append(zs)
    doth.set_data([xs],[ys])
    doth.set_3d_properties([zs])
    labels.set_position((xs + 1, ys + 1))
    labels.set_3d_properties((zs+1))
    saturn_ring.set_data([xs],[ys])
    saturn_ring.set_3d_properties([zs])

    ang=angles+0.25*t 
    xb=xsun+radii*np.cos(ang*w)
    yb=ysun+radii*np.sin(ang*w)
    zb=zsun+astz_offset     
    belt_plot.set_data(xb,yb)
    belt_plot.set_3d_properties(zb)    
    
    xu=xsun+120*np.sin(0.88*t*w) #for Uranus
    r8=120*np.cos(np.pi/9)
    yu=ysun+r8*np.cos(0.88*t*w)
    zu=zsun+r8*np.sin(0.88*t*w)/5
    xu_list.append(xu)
    yu_list.append(yu)
    zu_list.append(zu)
    dotu.set_data([xu],[yu])
    dotu.set_3d_properties([zu])
    trailu.set_data(xu_list,yu_list)
    trailu.set_3d_properties(zu_list)
    labelu.set_position((xu + 0.5, yu + 0.5))
    labelu.set_3d_properties((zu+0.5))                                                                
   
    xn=xsun+170*np.sin(0.88*t*w) #for Neptune
    r9=170*np.cos(np.pi/12)
    yn=ysun+r8*np.cos(0.88*t*w)
    zn=zsun+r8*np.sin(0.88*t*w)/5
    xn_list.append(xn)
    yn_list.append(yn)
    zn_list.append(zn)
    dotn.set_data([xn],[yn])
    dotn.set_3d_properties([zn])
    trailn.set_data(xn_list,yn_list)
    trailn.set_3d_properties(zn_list)
    labeln.set_position((xn + 0.5, yn + 0.5))
    labeln.set_3d_properties((zn+0.5))                                                                
   

    if len(x_list)>40:
     for lk in (x_list,xv_list,xme_list,xma_list,xj_list,xm_list,xs_list,xu_list,xn_list,
                y_list,yv_list,yme_list,yma_list,yj_list,ym_list,ys_list,yu_list,yn_list,
                z_list,zv_list,zme_list,zma_list,zj_list,zm_list,zs_list,zu_list,zn_list):
       for b in(xsun_list,ysun_list,zsun_list):
         b and lk.pop(0)
    plt.pause(0.001)
    ax.set_zlim(zsun-100,zsun+100)
plt.show()