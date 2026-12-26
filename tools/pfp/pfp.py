"""Channel profile picture, ray-traced in Blender (pip bpy): python pfp.py red|dark out.png [size] [samples]"""
import bpy,sys,math
from mathutils import Vector
kind,out=sys.argv[1:3]; size=int(sys.argv[3]) if len(sys.argv)>3 else 512; spp=int(sys.argv[4]) if len(sys.argv)>4 else 48
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
def mat(n,c,rough=.35,metal=0,emit=0,coat=0):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat
    if emit: b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=emit
    return m
def fin(o,m,bev,parent=None):
    o.data.materials.append(m)
    if bev: d=o.modifiers.new('b','BEVEL'); d.width=bev; d.segments=8; d.limit_method='ANGLE'
    for p in o.data.polygons: p.use_smooth=True
    d=o.modifiers.new('w','WEIGHTED_NORMAL')
    if parent: o.parent=parent
    return o
def box(loc,dim,m,bev=.1,parent=None,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=dim
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); return fin(o,m,bev,parent)
def cyl(loc,r,h,m,bev,parent,rot=(0,math.pi/2,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,vertices=96,location=loc,rotation=rot); return fin(bpy.context.object,m,bev,parent)
def area(loc,to,s,e,c):
    l=bpy.data.lights.new('a','AREA'); l.size=s; l.energy=e; l.color=c; o=bpy.data.objects.new('a',l); o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
root=bpy.data.objects.new('root',None); sc.collection.objects.link(root)
BG=(.5,.004,.012) if kind=='red' else (.012,.012,.02); shell=mat('shell',(.022,.022,.03),.28,.0,coat=.6); white=mat('white',(.85,.85,.88),.3,coat=.4); red=mat('red',(.85,.015,.025),.3,coat=.6)
glass=mat('glass',(.004,.004,.008),.06,coat=1); glow=mat('glow',(.03,.62,1),.3,emit=1.7)
box((0,0,0),(2.1,1.9,2.0),white,.3,root)
box((0,-.93,.1),(1.8,.3,1.02),shell,.24,root); box((0,-1.05,.1),(1.6,.2,.82),glass,.2,root)
for s in(-1,1): box((s*.38,-1.165,.1),(.25,.05,.54),glow,.045,root)
for s in(-1,1):
    cyl((s*1.16,0,0),.62,.34,shell,.1,root); cyl((s*1.36,0,0),.46,.16,red,.06,root)
# headband: half ring
cu=bpy.data.curves.new('c','CURVE'); cu.dimensions='3D'; sp=cu.splines.new('NURBS'); P=[(-1.2,.3),(-1.24,1.0),(-1.05,1.21),(0,1.21),(1.05,1.21),(1.24,1.0),(1.2,.3)]
sp.points.add(len(P)-1)
for p,(x,z) in zip(sp.points,P): p.co=(x,0,z,1)
sp.use_endpoint_u=True; sp.order_u=4; sp.resolution_u=24; cu.bevel_depth=.15; cu.bevel_resolution=10; o=bpy.data.objects.new('band',cu); o.data.materials.append(shell); o.parent=root; sc.collection.objects.link(o)
root.rotation_euler=(math.radians(4),0,math.radians(-24)); cam=(0,-9,1.0); aim=(.02,0,.1); lens=80
# backdrop: big emissive-free wall with a light pool behind the subject
bm=mat('bg',BG,.9); bpy.ops.mesh.primitive_plane_add(size=60,location=(0,7,0),rotation=(math.pi/2,0,0)); bpy.context.object.data.materials.append(bm)
area((0,3,0),(0,7,0),3,520 if kind=='red' else 1100,(1,.6,.55) if kind=='red' else (1,.05,.06))
area((-4,-6,5),(0,0,0),3,650,(1,.97,.95)); area((5,-4,1),(0,0,0),3,190,(1,.85,.8)); area((4,3.5,4),(0,0,.3),2,900,(1,.9,.85)); area((-4.5,3,1),(0,0,0),2,650,(.35,.75,1))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.05,.05,.07,1)
c=bpy.data.cameras.new('c'); c.lens=lens; co=bpy.data.objects.new('c',c); co.location=cam; co.rotation_euler=(Vector(aim)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=spp; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - High Contrast'
sc.render.resolution_x=sc.render.resolution_y=size; sc.render.resolution_percentage=100; sc.render.filepath=out; sc.render.image_settings.file_format='PNG'
bpy.ops.render.render(write_still=True)
