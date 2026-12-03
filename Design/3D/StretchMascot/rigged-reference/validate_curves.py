"""Check eased quaternion motion for single-frame jumps and discontinuities at the loop seam."""
import bpy,sys,json,math
from pathlib import Path
from mathutils import Quaternion
root=Path(sys.argv[sys.argv.index('--')+1]).resolve()
bpy.ops.wm.open_mainfile(filepath=str(root/'stretch-reference-exercise-rig.blend'))
rig=bpy.data.objects['Stretch_Exercise_Rig'];action=rig.animation_data.action
curves=[fc for layer in action.layers for strip in layer.strips for bag in strip.channelbags for fc in bag.fcurves] if action.layers else list(action.fcurves)
groups={}
for fc in curves:groups.setdefault(fc.data_path,{})[fc.array_index]=fc
maximum=0.;seam=0.;slope_error=0.
for path,channels in groups.items():
 assert len(channels)==4
 def quat(frame):return Quaternion([channels[i].evaluate(frame) for i in range(4)]).normalized()
 q0=quat(1);seam=max(seam,q0.rotation_difference(quat(97)).angle)
 old=q0
 for frame in range(2,98):
  q=quat(frame);angle=old.rotation_difference(q).angle
  maximum=max(maximum,min(angle,2*math.pi-angle));old=q
 for fc in channels.values():
  step=.01
  left=(fc.evaluate(97)-fc.evaluate(97-step))/step
  right=(fc.evaluate(1+step)-fc.evaluate(1))/step
  slope_error=max(slope_error,abs(right-left))
assert math.degrees(maximum)<3,'Unexpected single-frame joint rotation jump'
assert seam<1e-5,'Loop rotation mismatch'
assert slope_error<.003,'Loop velocity discontinuity'
result={'quaternion_tracks':len(groups),'fps':24,'frames':96,'max_joint_degrees_per_frame':math.degrees(maximum),
        'loop_rotation_error_radians':seam,'maximum_component_velocity_seam_error':slope_error,'passed':True}
(root/'motion-continuity.json').write_text(json.dumps(result,indent=2)+'\n')
print('MOTION_CONTINUITY',json.dumps(result))
