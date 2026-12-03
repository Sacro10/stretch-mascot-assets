"""Exercise the FK/IK snap helpers and foot-roll pivots on both sides of the saved rig."""
import bpy,sys,json
from pathlib import Path
from mathutils import Matrix,Quaternion,Vector
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rig_controls import pin_current_pose,release_to_fk
root=Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.wm.open_mainfile(filepath=str(root/'stretch-reference-exercise-rig.blend'))
rig=bpy.data.objects['Stretch_Exercise_Rig'];rig.animation_data.action=None
for obj in bpy.data.objects:
 for mod in obj.modifiers:
  if mod.type=='ARMATURE':mod.show_viewport=False
results={}
for side in ['L','R']:
 for chain in ['arm','leg']:
  for pb in rig.pose.bones:pb.matrix_basis=Matrix.Identity(4)
  for suffix in ['L','R']:rig['arm_ik_'+suffix]=0.;rig['leg_ik_'+suffix]=0.
  mid='DEF_forearm.' if chain=='arm' else 'DEF_shin.'
  terminal='DEF_hand.' if chain=='arm' else 'DEF_foot.'
  rig.pose.bones[mid+side].rotation_quaternion=Quaternion((1,0,0),.3)
  rig.update_tag();bpy.context.view_layer.update();before=rig.pose.bones[terminal+side].matrix.copy()
  snap=pin_current_pose(side,chain);after=rig.pose.bones[terminal+side].matrix.copy()
  error=(after.translation-before.translation).length
  assert error<.003,(side,chain,error)
  if chain=='leg':
   ball=rig.pose.bones['CTRL_ball_roll.'+side]
   axis=rig.data.bones[ball.name].matrix_local.to_3x3().inverted()@Vector((0,1,0))
   ball.rotation_quaternion=Quaternion(axis,.08);bpy.context.view_layer.update()
   toe_error=(rig.pose.bones['DEF_foot.'+side].tail-ball.head).length
   assert toe_error<.001,('heel-roll pivot drift',toe_error)
   results['toe_pivot_'+side]=toe_error
  posed=rig.pose.bones[terminal+side].matrix.copy();release_to_fk(side,chain)
  release=(rig.pose.bones[terminal+side].matrix.translation-posed.translation).length
  assert release<.003,(side,chain,release)
  results[chain+'_'+side]={'snap_error_m':error,'solver_error_m':snap,'release_error_m':release}
(root/'control-validation.json').write_text(json.dumps(results,indent=2)+'\n')
print('CONTROL_HELPERS_VALIDATED',json.dumps(results))
