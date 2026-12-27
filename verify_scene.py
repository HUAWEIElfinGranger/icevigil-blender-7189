"""Validate IceVigil 1.0 with Blender 5.0.0. This check does not write files."""
from pathlib import Path
import bpy,math
from mathutils import Vector
src=Path(__file__).resolve().parent/'IceVigil'/'01_project'/'IceVigil.blend'
bpy.ops.wm.open_mainfile(filepath=str(src),use_scripts=False)
s=bpy.context.scene
marks=sorted(s.timeline_markers,key=lambda m:m.frame)
assert not bpy.data.libraries
assert not [i for i in bpy.data.images if i.source=='FILE' and not i.packed_file]
assert not [m for m in bpy.data.objects if m.type=='FONT']
assert not [o for o in s.objects if any(m.type in ('FLUID','CLOTH','SOFT_BODY')for m in o.modifiers)]
assert not s.rigidbody_world and not bpy.data.sounds
assert s.unit_settings.system=='METRIC' and s.unit_settings.scale_length==1 and s.render.fps==24 and s.render.fps_base==1 and s.render.filepath.startswith('//')
assert (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage,s.cycles.samples,s.render.image_settings.color_depth)==(1024,576,100,24,'16')
assert all(m.camera and m.frame==1+i*s.frame_end//len(marks) for i,m in enumerate(marks))
rigs=[o for o in s.objects if o.type=='ARMATURE']
print('PROJECT',bpy.app.version_string,len(s.objects),'OBJECTS',len(bpy.data.materials),'MATERIALS',len(marks),'SHOTS',[(r.name,len(r.pose.bones)) for r in rigs],flush=True)
maximum={};dist={}
def mat(n,b=''):
 o=s.objects[n];return o.matrix_world@o.pose.bones[b].matrix if b else o.matrix_world
def P(n,b='',local=(0,0,0)):return mat(n,b)@Vector(local)
def test(k,v):
 if k not in maximum or maximum[k][0]<v:maximum[k]=[round(v,6),f]
from bpy_extras.object_utils import world_to_camera_view
assert s.frame_end==288 and len(marks)==4 and len(rigs)==1
cloak=s.objects['Sila | skinned mantle']
assert cloak.modifiers['Weighted mantle'].object==rigs[0]
weights=[sum(g.weight for g in v.groups) for v in cloak.data.vertices]
assert all(abs(w-1)<.00001 for w in weights)
mixed=sum(len(v.groups)>1 for v in cloak.data.vertices)
assert mixed>100
ctl=s.objects['Spell.Cues'];sock=s.objects['Socket.Cast']
assert sock.parent==rigs[0] and sock.parent_bone=='Staff'
shards=s.objects['Icefall | 31 sockets']
tree=shards.modifiers['Impact needles'].node_group
assert len(tree.nodes)==6 and len(tree.links)==5 and len(shards.data.vertices)==31
groups=[s.objects[n] for n in ['Shatter','Glyph.Seal','Charge at socket']+['Frost.%02d'%j for j in range(25)]]
for o in groups:
 assert len(o.animation_data.drivers)==3 and all(fc.driver.type=='AVERAGE' for fc in o.animation_data.drivers)
print("CAST_RIG",len(weights),mixed,"NODES",len(tree.nodes),len(tree.links),"DRIVEN",len(groups))
def xy(obj):
 p=world_to_camera_view(s,s.camera,P(obj))
 return (p.x,p.y)
theta=0;prev=None;sockerror=0;camera=[];turn=[]
for f in range(1,289):
 s.frame_set(f)
 m=next(m for m in reversed(marks) if m.frame<=f)
 assert s.camera==m.camera
 p=s.camera.location.copy()
 if f==m.frame:dist[m.name]=0
 else:dist[m.name]+=(p-last).length
 last=p
 for b in rigs[0].pose.bones:
  if b.name.startswith(('Sleeve','Forearm')):test(b.name[:-1],b.scale.y)
 for o,tag in zip(groups,['Break','Seal','Charge']+['Coil']*25): assert abs(o.scale.x-ctl[tag])<.00001
 staff=mat('Sila','Staff')
 sockerror=max(sockerror,(P('Socket.Cast')-staff@Vector((0,0,.971))).length)
 h=P('Wyrm.00')
 if 82<=f<=209:
  a=math.atan2(h.y,h.x)
  if prev!=None:theta+=(a-prev+math.pi)%(math.pi*2)-math.pi
  prev=a
 if 62<=f<=238:camera.append((f,xy("Wyrm.00")))
 if f==209:top=h.z
 if f==239:low=h.z
 if f in (1,44,66,102,170,209,233,239,250,288):
  print('SPELL',f,'HEAD_Z',round(h.z,4),'CHARGE_COIL_BREAK',*[round(ctl[t],3)for t in ['Charge','Coil','Break']])
for f in (1,44,73,236,244,288):
 s.frame_set(f);ctx=bpy.context.evaluated_depsgraph_get()
 a=cloak.evaluated_get(ctx)
 box=tuple(round(max(v.co.z for v in a.data.vertices),4) for _ in [0])
 turn.append(box)
assert len(set(turn))>3
bad=[(f,[round(v,3) for v in pt])for f,pt in camera if min(pt)<.002 or max(pt)>.998]
print("DRAGON",round(theta/(2*math.pi),5),"TURNS","FALL",round(top-low,5),"SOCKET_ERR",round(sockerror,7),"OUTSIDE",len(bad),bad[:4])
print("TRAVEL_METRES",{k:round(v,3)for k,v in dist.items()},"MAX_LENGTH_RATIO",maximum)
assert min(dist.values())>.5 and min(weights)>.999 and top-low>5 and theta>math.pi*2 and sockerror<.00001
assert not bad and all(a[0]<1.11 for a in maximum.values())
print("PASS",src.stem,s.frame_end,"FRAMES",s.render.fps,"FPS")
