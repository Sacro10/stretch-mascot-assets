"""Rig the unchanged reference reconstruction in its original raised-arm pose.
Blender 4.5: blender -b --python-exit-code 1 --python rig_model.py -- source.blend joints.json output_dir
A temporary voxel proxy is used only for solving/transferring weights. It is deleted.
"""
import bpy, sys, math, json, hashlib
from pathlib import Path
import numpy as np
from mathutils import Vector, Matrix, Quaternion
args=sys.argv[sys.argv.index('--')+1:]
source,joint_file,out=Path(args[0]),Path(args[1]),Path(args[2]);out.mkdir(parents=True,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=str(source))
scene=bpy.context.scene
mesh=next(o for o in bpy.data.objects if o.type=='MESH')
mesh.name='Stretch_Original_Textured_Mesh'
J={k:Vector(v) for k,v in json.loads(joint_file.read_text()).items()}
def digest_mesh(obj):
 h=hashlib.sha256();a=np.empty(len(obj.data.vertices)*3,np.float32);obj.data.vertices.foreach_get('co',a);h.update(a.tobytes())
 b=np.empty(len(obj.data.loops),np.int32);obj.data.loops.foreach_get('vertex_index',b);h.update(b.tobytes())
 for layer in obj.data.uv_layers:
  a=np.empty(len(layer.data)*2,np.float32);layer.data.foreach_get('uv',a);h.update(a.tobytes())
 return h.hexdigest()
def texture_hashes():
 return {im.name:hashlib.sha256(im.packed_file.data).hexdigest() for im in bpy.data.images if im.packed_file}
original_hash=digest_mesh(mesh);original_textures=texture_hashes();original_materials=[m.name for m in mesh.data.materials]
world_matrix=mesh.matrix_world.copy()
rig_data=bpy.data.armatures.new('Stretch_Human_Joints')
rig=bpy.data.objects.new('Stretch_Exercise_Rig',rig_data);scene.collection.objects.link(rig)
rig.show_in_front=True;rig_data.display_type='OCTAHEDRAL'
# Keep the existing normalization hierarchy, without changing the visible model transform.
rig.parent=mesh.parent
if rig.parent:rig.matrix_parent_inverse=rig.parent.matrix_world.inverted()
rig.matrix_world=Matrix.Identity(4)
head_base=J['neck'].lerp(J['head'],.26)
sternum=J['chest'].lerp(J['neck'],.43)
defs=[('CTRL_root',Vector((0,0,0)),Vector((0,0,.12)),None,False),
 ('DEF_pelvis',J['pelvis'],J['waist'],'CTRL_root',True),
 ('DEF_spine',J['waist'],J['chest'],'DEF_pelvis',True),
 ('DEF_chest',J['chest'],J['neck'],'DEF_spine',True),
 ('DEF_neck',J['neck'],head_base,'DEF_chest',True),
 ('DEF_head',head_base,J['head_top'],'DEF_neck',True)]
for side in ['L','R']:
 hand_tail=J['wrist.'+side].lerp(J['hand.'+side],1.0)
 toe=J['toe.'+side];d=toe-J['ankle.'+side];d.z=0
 toe_tip=toe+d.normalized()*.075;toe_tip.z=toe.z
 defs.extend([
 ('DEF_clavicle.'+side,sternum,J['shoulder.'+side],'DEF_chest',True),
 ('DEF_upper_arm.'+side,J['shoulder.'+side],J['elbow.'+side],'DEF_clavicle.'+side,True),
 ('DEF_forearm.'+side,J['elbow.'+side],J['wrist.'+side],'DEF_upper_arm.'+side,True),
 ('DEF_hand.'+side,J['wrist.'+side],hand_tail,'DEF_forearm.'+side,True),
 ('DEF_thigh.'+side,J['hip.'+side],J['knee.'+side],'DEF_pelvis',True),
 ('DEF_shin.'+side,J['knee.'+side],J['ankle.'+side],'DEF_thigh.'+side,True),
 ('DEF_foot.'+side,J['ankle.'+side],toe,'DEF_shin.'+side,True),
 ('DEF_toe.'+side,toe,toe_tip,'DEF_foot.'+side,True)])
 def pole(a,b,c):
  line=c-a;project=a+line*(b-a).dot(line)/line.length_squared
  v=b-project
  if v.length<.01:v=Vector((1,0,0))
  return b+v.normalized()*.35
 arm_pole=pole(J['shoulder.'+side],J['elbow.'+side],J['wrist.'+side])
 leg_pole=pole(J['hip.'+side],J['knee.'+side],J['ankle.'+side])
 defs.extend([
 ('CTRL_hand_ik.'+side,J['wrist.'+side],hand_tail,'CTRL_root',False),
 ('CTRL_arm_pole.'+side,arm_pole,arm_pole+Vector((0,0,.08)),'CTRL_root',False),
 ('CTRL_ball_roll.'+side,toe,toe+Vector((0,0,.10)),'CTRL_root',False),
 ('CTRL_foot_ik.'+side,J['ankle.'+side],toe,'CTRL_ball_roll.'+side,False),
 ('CTRL_leg_pole.'+side,leg_pole,leg_pole+Vector((0,0,.08)),'CTRL_root',False)])
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='EDIT')
for name,head,tail,parent,deform in defs:
 b=rig_data.edit_bones.new(name);b.head=head;b.tail=tail;b.use_deform=deform
 if parent:b.parent=rig_data.edit_bones[parent]
 b.use_connect=False;b.align_roll(Vector((1,0,0)))
bpy.ops.object.mode_set(mode='OBJECT')
deform_names=[d[0] for d in defs if d[4]]
for pb in rig.pose.bones:pb.rotation_mode='QUATERNION';pb.ik_stretch=0
fk_collection=rig_data.collections.new('Exercise joints | FK')
ik_collection=rig_data.collections.new('Hand and foot targets | IK')
for b in rig_data.bones:
 (fk_collection if b.use_deform else ik_collection).assign(b)
 b.color.palette='THEME04' if b.use_deform else 'THEME03'
# IK/FK switches default to FK so the bind pose is exactly preserved on opening.
# Enabling IK pins hands/feet to their target controls for chair/counter and floor contact.
ik_report={}
for side in ['L','R']:
 for chain,end,middle,target,pole_name in [
  ('arm','DEF_forearm.','elbow.','CTRL_hand_ik.','CTRL_arm_pole.'),
  ('leg','DEF_shin.','knee.','CTRL_foot_ik.','CTRL_leg_pole.')]:
  prop=chain+'_ik_'+side;rig[prop]=0.0
  rig.id_properties_ui(prop).update(min=0,max=1,description='0 = direct joint rotations (FK); 1 = pinned target controls (IK)')
  pb=rig.pose.bones[end+side];c=pb.constraints.new('IK');c.name='Pinned '+chain+' target'
  c.target=rig;c.subtarget=target+side;c.pole_target=rig;c.pole_subtarget=pole_name+side
  c.chain_count=2;c.use_stretch=False;c.iterations=128
  driver=c.driver_add('influence').driver;driver.expression='blend'
  v=driver.variables.new();v.name='blend';v.type='SINGLE_PROP';v.targets[0].id=rig;v.targets[0].data_path='["'+prop+'"]'
  # Calibrate pole rotation while the expensive mesh has no armature modifier yet.
  rig[prop]=1.0;rig.update_tag();best=(1e9,0)
  for angle in np.linspace(-math.pi,math.pi,49):
   c.pole_angle=float(angle);bpy.context.view_layer.update()
   error=(pb.head-J[middle+side]).length+(pb.tail-J[('wrist.' if chain=='arm' else 'ankle.')+side]).length
   if error<best[0]:best=(error,float(angle))
  for angle in np.linspace(best[1]-.14,best[1]+.14,25):
   c.pole_angle=float(angle);bpy.context.view_layer.update()
   error=(pb.head-J[middle+side]).length+(pb.tail-J[('wrist.' if chain=='arm' else 'ankle.')+side]).length
   if error<best[0]:best=(error,float(angle))
  c.pole_angle=best[1];ik_report[prop]={'bind_joint_error_m':best[0],'pole_angle':best[1]}
  rig[prop]=0.0;rig.update_tag();bpy.context.view_layer.update()
  terminal=rig.pose.bones[('DEF_hand.' if chain=='arm' else 'DEF_foot.')+side]
  rot=terminal.constraints.new('COPY_ROTATION');rot.name='Target orientation in IK'
  rot.target=rig;rot.subtarget=target+side;rot.target_space='WORLD';rot.owner_space='WORLD'
  dr=rot.driver_add('influence').driver;dr.expression='blend';v=dr.variables.new();v.name='blend';v.type='SINGLE_PROP';v.targets[0].id=rig;v.targets[0].data_path='["'+prop+'"]'
# A small pose proxy is temporary: only its vertex-group weights are transferred back.
print('STAGE proxy',flush=True)
proxy=mesh.copy();proxy.data=mesh.data.copy();scene.collection.objects.link(proxy);proxy.name='TEMP_weight_proxy'
proxy.matrix_world=mesh.matrix_world;proxy.parent=None;proxy.matrix_world=world_matrix
bpy.ops.object.select_all(action='DESELECT');proxy.select_set(True);bpy.context.view_layer.objects.active=proxy
bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
proxy.data.materials.clear()
voxel=proxy.modifiers.new('Temporary closed solver surface','REMESH');voxel.mode='VOXEL';voxel.voxel_size=.014
bpy.ops.object.modifier_apply(modifier=voxel.name)
sm=proxy.modifiers.new('Smooth solver weights surface','SMOOTH');sm.factor=.5;sm.iterations=5;bpy.ops.object.modifier_apply(modifier=sm.name)
dec=proxy.modifiers.new('Weight solver density','DECIMATE');dec.ratio=min(1,50000/max(1,len(proxy.data.polygons)));bpy.ops.object.modifier_apply(modifier=dec.name)
print('STAGE heat',len(proxy.data.vertices),flush=True)
bpy.ops.object.select_all(action='DESELECT');proxy.select_set(True);rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.parent_set(type='ARMATURE_AUTO')
# If the solver rejects a bone, do not silently leave unweighted original geometry.
unweighted=sum(not any(g.weight>1e-7 for g in v.groups) for v in proxy.data.vertices)
if unweighted:
 raise RuntimeError('Bone heat left unweighted proxy vertices: '+str(unweighted))
print('STAGE transfer',flush=True)
bpy.ops.object.select_all(action='DESELECT');mesh.select_set(True);bpy.context.view_layer.objects.active=mesh
for name in deform_names:
 if mesh.vertex_groups.get(name) is None:mesh.vertex_groups.new(name=name)
transfer=mesh.modifiers.new('Temporary weights only transfer','DATA_TRANSFER');transfer.object=proxy
transfer.use_vert_data=True;transfer.data_types_verts={'VGROUP_WEIGHTS'};transfer.vert_mapping='POLYINTERP_NEAREST'
transfer.layers_vgroup_select_src='ALL';transfer.layers_vgroup_select_dst='NAME'
bpy.ops.object.modifier_apply(modifier=transfer.name)
bpy.ops.object.vertex_group_limit_total(group_select_mode='ALL',limit=4)
bpy.ops.object.vertex_group_normalize_all(group_select_mode='ALL',lock_active=False)
proxy_mesh=proxy.data;bpy.data.objects.remove(proxy,do_unlink=True);bpy.data.meshes.remove(proxy_mesh)
mod=mesh.modifiers.new('Exercise skeleton | preserve volume','ARMATURE');mod.object=rig;mod.use_deform_preserve_volume=True
assert digest_mesh(mesh)==original_hash,'Original geometry, topology or UVs changed'
assert texture_hashes()==original_textures,'Original texture images changed'
assert [m.name for m in mesh.data.materials]==original_materials
bad=0;max_error=0
for v in mesh.data.vertices:
 total=sum(g.weight for g in v.groups);max_error=max(max_error,abs(total-1))
 if total<.999 or total>1.001:bad+=1
assert bad==0,('Unnormalized or unweighted source vertices',bad,max_error)
# Verify the evaluated neutral mesh has not changed, not just its stored base cage.
bpy.context.view_layer.update()
base=np.empty(len(mesh.data.vertices)*3,np.float32);mesh.data.vertices.foreach_get('co',base)
evaluated=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
rest=np.empty(len(evaluated.data.vertices)*3,np.float32);evaluated.data.vertices.foreach_get('co',rest)
rest_error=float(np.max(np.abs(base-rest)))
assert rest_error<1e-5,('Rest-pose drift',rest_error)
# Readable animator properties and bone organization.
rig['source_geometry_preserved']=True;rig['source_pose_preserved']=True
rig['joint_controls']='DEF_ bones: FK rotations. CTRL_*_ik + pole targets: pin contact when *_ik switch = 1.'
rig['animation_note']='Quaternion rotations, no stretching, volume-preserving skin, eased cyclic motion check.'
rig['source_geometry_uv_sha256']=original_hash
rig['motion_check_is_exercise_instruction']=False
# Store source checks before any sample poses are applied.
report={'source_vertices':len(mesh.data.vertices),'source_polygons':len(mesh.data.polygons),
 'source_geometry_uv_sha256':original_hash,'geometry_topology_uv_preserved':True,'textures_preserved':True,
 'original_pose_preserved':True,'evaluated_rest_max_error':rest_error,'deform_bones':len(deform_names),'total_bones':len(rig_data.bones),
 'normalized_weights':True,'maximum_weight_sum_error':max_error,'ik_calibration':ik_report,
 'deformation_method':'bone heat on temporary proxy; interpolated weights transferred to original; preserve volume',
 'limitations':['No individual finger or facial controls','Demo is a technical joint-motion check, not an exercise tutorial']}
# Save a recoverable bind checkpoint before adding action data.
bpy.ops.wm.save_as_mainfile(filepath=str(out/'stretch-rig-bind-checkpoint.blend'),compress=True)
(out/'rig-validation.json').write_text(json.dumps(report,indent=2)+'\n')
# Smooth, cyclic FK joint-motion action. Quaternion keys avoid Euler flips.
def set_world_axis(name,axis,angle):
 pb=rig.pose.bones[name];local=rig_data.bones[name].matrix_local.to_3x3().inverted()@Vector(axis)
 pb.rotation_quaternion=Quaternion(local.normalized(),math.radians(angle))
def reset():
 for pb in rig.pose.bones:pb.matrix_basis=Matrix.Identity(4)
 for side in ['L','R']:
  rig['arm_ik_'+side]=0.0;rig['leg_ik_'+side]=0.0
 rig.update_tag();bpy.context.view_layer.update()
rig.animation_data_create()
for frame,phase in [(1,0),(25,1),(49,0),(73,-1),(97,0)]:
 reset()
 set_world_axis('DEF_neck',(0,0,1),phase*10)
 set_world_axis('DEF_head',(0,1,0),abs(phase)*-3)
 set_world_axis('DEF_spine',(1,0,0),phase*2.5)
 set_world_axis('DEF_clavicle.L',(1,0,0),phase*3)
 set_world_axis('DEF_clavicle.R',(1,0,0),-phase*3)
 for side,sign in [('L',1),('R',-1)]:
  bend=max(0,phase*sign)
  set_world_axis('DEF_forearm.'+side,(1,0,0),sign*bend*15)
  set_world_axis('DEF_hand.'+side,(0,0,1),phase*5)
  set_world_axis('DEF_thigh.'+side,(0,-1,0),bend*9)
  set_world_axis('DEF_shin.'+side,(0,1,0),bend*15)
  set_world_axis('DEF_foot.'+side,(0,1,0),bend*-6)
  set_world_axis('DEF_toe.'+side,(0,1,0),bend*3)
 for name in deform_names:rig.pose.bones[name].keyframe_insert('rotation_quaternion',frame=frame,group=name)
action=rig.animation_data.action
if action.layers:
 curves=[fc for layer in action.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves]
else:curves=list(action.fcurves)
for fc in curves:
 for key in fc.keyframe_points:key.interpolation='BEZIER';key.handle_left_type='AUTO_CLAMPED';key.handle_right_type='AUTO_CLAMPED'
 fc.modifiers.new('CYCLES')
rig.animation_data.action.name='Stretch | Fluid joint check (not exercise instruction)'
scene.frame_start=1;scene.frame_end=96;scene.render.fps=24;scene.frame_set(1)
# Keep only the rig selected. Open in Pose Mode with all control collections available.
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
bpy.ops.object.mode_set(mode='POSE')
bpy.ops.wm.save_as_mainfile(filepath=str(out/'stretch-reference-exercise-rig.blend'),compress=True)
(out/'rig-validation.json').write_text(json.dumps(report,indent=2)+'\n')
(out/'joint-positions.json').write_text(joint_file.read_text())
print('RIG_COMPLETE',json.dumps(report),flush=True)
