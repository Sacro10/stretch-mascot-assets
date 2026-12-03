"""Validate motion/contact controls and render diagnostic poses without changing source geometry."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Matrix,Vector,Quaternion
root=Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.wm.open_mainfile(filepath=str(root/'stretch-reference-exercise-rig.blend'))
s=bpy.context.scene;rig=bpy.data.objects['Stretch_Exercise_Rig'];mesh=bpy.data.objects['Stretch_Original_Textured_Mesh']
bpy.ops.object.mode_set(mode='OBJECT')
main=rig.animation_data.action;main.use_fake_user=True
# Confirm eased rotation channels and exact loop closure.
curves=[fc for layer in main.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves] if main.layers else list(main.fcurves)
assert curves and all(k.interpolation=='BEZIER' for fc in curves for k in fc.keyframe_points)
assert all(any(m.type=='CYCLES' for m in fc.modifiers) for fc in curves)
s.frame_set(1);first={b.name:b.matrix.copy() for b in rig.pose.bones}
s.frame_set(97)
loop_error=max(abs(rig.pose.bones[name].matrix[i][j]-mat[i][j]) for name,mat in first.items() for i in range(4) for j in range(4))
assert loop_error<1e-5
# Custom wire shapes make the IK targets easy to select in Blender; not rendered.
shapes=bpy.data.collections.new('Rig control shapes | hidden in render');s.collection.children.link(shapes)
def shape(name,kind):
 points=[]
 if kind=='circle':points=[(math.cos(i*2*math.pi/32),math.sin(i*2*math.pi/32),0) for i in range(32)]
 else:points=[(0,0,1),(1,0,0),(0,0,-1),(-1,0,0)]
 edges=[(i,(i+1)%len(points)) for i in range(len(points))]
 data=bpy.data.meshes.new(name);data.from_pydata(points,edges,[])
 o=bpy.data.objects.new(name,data);shapes.objects.link(o);o.hide_render=True;o.hide_set(True)
 return o
circle=shape('IK target circle','circle');diamond=shape('Pole target diamond','diamond')
for pb in rig.pose.bones:
 if pb.name.startswith('CTRL_'):
  pb.custom_shape=diamond if 'pole' in pb.name else circle
  pb.use_custom_shape_bone_size=False
  scale=.065 if 'pole' in pb.name else .10
  if pb.name=='CTRL_root':scale=.32
  pb.custom_shape_scale_xyz=(scale,)*3
# Contact test with pelvis lowered slightly: endpoints should stay pinned.
rig.animation_data.action=None
def reset():
 for b in rig.pose.bones:b.matrix_basis=Matrix.Identity(4)
 for side in ['L','R']:rig['arm_ik_'+side]=0.;rig['leg_ik_'+side]=0.
 rig.update_tag();bpy.context.view_layer.update()
def rotate(name,axis,degrees):
 pb=rig.pose.bones[name];local=rig.data.bones[name].matrix_local.to_3x3().inverted()@Vector(axis)
 pb.rotation_quaternion=Quaternion(local.normalized(),math.radians(degrees))
reset()
# The raised bind arms are nearly straight. Bring each target 5 cm inward first,
# so lowering the torso does not ask an unstretchable arm to exceed its reach.
for side in ['L','R']:
 control=rig.pose.bones['CTRL_hand_ik.'+side]
 m=control.matrix.copy()
 toward=rig.pose.bones['DEF_upper_arm.'+side].head-control.head
 m.translation+=toward.normalized()*.05
 control.matrix=m
for side in ['L','R']:rig['arm_ik_'+side]=1.;rig['leg_ik_'+side]=1.
rig.update_tag();bpy.context.view_layer.update()
pb=rig.pose.bones['DEF_pelvis'];m=pb.matrix.copy();m.translation.z-=.025;pb.matrix=m
bpy.context.view_layer.update()
contact={}
for side in ['L','R']:
 for name,control in [('DEF_forearm.','CTRL_hand_ik.'),('DEF_shin.','CTRL_foot_ik.')]:
  error=(rig.pose.bones[name+side].tail-rig.pose.bones[control+side].head).length
  contact[name+side]=error
  assert error<.001,('Contact drift',name+side,error)
reset()
# Actual source geometry renders for visual joint checks, not replacement illustrations.
s.render.resolution_x=500;s.render.resolution_y=750;s.cycles.samples=16;s.render.threads_mode='FIXED';s.render.threads=4
cam=s.camera;original_camera=cam.matrix_world.copy()
def render(name):
 bpy.context.view_layer.update();s.render.filepath=str(root/name);bpy.ops.render.render(write_still=True)
def save_pose(name):
 rig.animation_data.action=None
 for b in rig.pose.bones:
  if b.name.startswith('DEF_'):
   b.keyframe_insert('rotation_quaternion',frame=1,group=b.name)
   b.keyframe_insert('location',frame=1,group=b.name)
 rig.animation_data.action.name=name;rig.animation_data.action.use_fake_user=True
 rig.animation_data.action=None
render('check-bind.png')
for side,sign in [('L',-1),('R',1)]:
 rotate('DEF_upper_arm.'+side,(1,0,0),sign*100)
 rotate('DEF_forearm.'+side,(1,0,0),-sign*10)
save_pose('Stretch | Arms lowered pose check')
render('check-arms-lowered.png')
# Sit/stand joint-range check. No chair or clinical movement claim is implied.
for side in ['L','R']:
 rotate('DEF_thigh.'+side,(0,-1,0),75)
 rotate('DEF_shin.'+side,(0,1,0),90)
bpy.context.view_layer.update()
eval_mesh=mesh.evaluated_get(bpy.context.evaluated_depsgraph_get())
# Use geometry bounds for camera placement only; no geometry is changed.
points=[eval_mesh.matrix_world@Vector(v) for v in eval_mesh.bound_box]
lo=min(p.z for p in points)
pb=rig.pose.bones['DEF_pelvis'];m=pb.matrix.copy();m.translation.z-=lo;pb.matrix=m
bpy.context.view_layer.update()
points=[mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()).matrix_world@Vector(v) for v in mesh.evaluated_get(bpy.context.evaluated_depsgraph_get()).bound_box]
center=Vector((sum(p.x for p in points)/8,sum(p.y for p in points)/8,sum(p.z for p in points)/8))
cam.location=center+Vector((3.8,-2.0,.22));cam.rotation_euler=(center-cam.location).to_track_quat('-Z','Y').to_euler()
save_pose('Stretch | Seated joint range check')
render('check-seated-range.png')
reset();cam.matrix_world=original_camera
rotate('DEF_thigh.L',(0,-1,0),35);rotate('DEF_shin.L',(0,1,0),55)
rotate('DEF_foot.L',(0,1,0),-15);rotate('DEF_toe.L',(0,1,0),8)
rotate('DEF_neck',(0,0,1),20);rotate('DEF_spine',(0,0,1),8)
render('check-march-neck.png')
# Restore the unchanged starting pose and main cyclic action for delivery.
reset();rig.animation_data.action=main;s.frame_set(1);cam.matrix_world=original_camera
s.frame_start=1;s.frame_end=96;s.render.fps=24
s.render.resolution_x=480;s.render.resolution_y=720;s.cycles.samples=8
s.render.filepath=str(root/'frames'/'motion-')
(root/'frames').mkdir(exist_ok=True)
bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig;bpy.ops.object.mode_set(mode='POSE')
bpy.ops.wm.save_as_mainfile(filepath=str(root/'stretch-reference-exercise-rig.blend'),compress=True)
report=json.loads((root/'rig-validation.json').read_text())
report['motion_checks']={'bezier_quaternion_curves':len(curves),'cyclic_loop_matrix_error':loop_error,'ik_contact_errors_m':contact,'fps':24,'loop_frames':96,'pose_checks':['bind','arms lowered','seated range','march/neck']}
(root/'rig-validation.json').write_text(json.dumps(report,indent=2)+'\n')
print('MOTION_VALIDATION',json.dumps(report['motion_checks']),flush=True)
