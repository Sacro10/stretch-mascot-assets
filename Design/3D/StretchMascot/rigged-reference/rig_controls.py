"""Optional Blender-console utilities for switching between direct joints and pinned targets.
Run this text in Blender, then call pin_current_pose('L', 'arm') or release_to_fk('L', 'arm').
Works in the existing pose; it never changes the rest mesh or the bind pose.
"""
import bpy,math
from mathutils import Vector

def pin_current_pose(side='L',chain='arm'):
    rig=bpy.data.objects['Stretch_Exercise_Rig']
    upper='DEF_upper_arm.' if chain=='arm' else 'DEF_thigh.'
    lower='DEF_forearm.' if chain=='arm' else 'DEF_shin.'
    terminal='DEF_hand.' if chain=='arm' else 'DEF_foot.'
    control='CTRL_hand_ik.' if chain=='arm' else 'CTRL_foot_ik.'
    pole='CTRL_arm_pole.' if chain=='arm' else 'CTRL_leg_pole.'
    prop=chain+'_ik_'+side
    bpy.context.view_layer.update()
    a=rig.pose.bones[upper+side].head.copy();b=rig.pose.bones[lower+side].head.copy();c=rig.pose.bones[lower+side].tail.copy()
    terminal_matrix=rig.pose.bones[terminal+side].matrix.copy()
    if chain=='leg':
        roll=rig.pose.bones['CTRL_ball_roll.'+side]
        matrix=roll.matrix.copy();matrix.translation=rig.pose.bones[terminal+side].tail.copy();roll.matrix=matrix
        bpy.context.view_layer.update()
    rig.pose.bones[control+side].matrix=terminal_matrix
    line=c-a;v=b-(a+line*(b-a).dot(line)/line.length_squared)
    if v.length<.005:v=Vector((1,0,0))
    matrix=rig.pose.bones[pole+side].matrix.copy();matrix.translation=b+v.normalized()*.35;rig.pose.bones[pole+side].matrix=matrix
    constraint=next(con for con in rig.pose.bones[lower+side].constraints if con.type=='IK')
    flags=[]
    for obj in bpy.data.objects:
        for mod in obj.modifiers:
            if mod.type=='ARMATURE' and mod.object==rig:flags.append((mod,mod.show_viewport));mod.show_viewport=False
    old=rig[prop];old_angle=constraint.pole_angle
    try:
        rig[prop]=1.;rig.update_tag();best=(1e9,old_angle)
        for i in range(73):
            constraint.pole_angle=-math.pi+2*math.pi*i/72;bpy.context.view_layer.update()
            error=(rig.pose.bones[lower+side].head-b).length+(rig.pose.bones[lower+side].tail-c).length
            if error<best[0]:best=(error,constraint.pole_angle)
        for i in range(31):
            constraint.pole_angle=best[1]+.06*(i/30-.5);bpy.context.view_layer.update()
            error=(rig.pose.bones[lower+side].head-b).length+(rig.pose.bones[lower+side].tail-c).length
            if error<best[0]:best=(error,constraint.pole_angle)
        constraint.pole_angle=best[1]
        if best[0]>.003:raise RuntimeError('Could not pin this pose without a visible shift')
    except Exception:
        rig[prop]=old;constraint.pole_angle=old_angle;rig.update_tag();raise
    finally:
        for mod,visible in flags:mod.show_viewport=visible
        bpy.context.view_layer.update()
    return best[0]

def release_to_fk(side='L',chain='arm'):
    rig=bpy.data.objects['Stretch_Exercise_Rig']
    names=(['DEF_upper_arm.','DEF_forearm.','DEF_hand.'] if chain=='arm' else ['DEF_thigh.','DEF_shin.','DEF_foot.'])
    bpy.context.view_layer.update();matrices=[rig.pose.bones[name+side].matrix.copy() for name in names]
    rig[chain+'_ik_'+side]=0.;rig.update_tag();bpy.context.view_layer.update()
    for name,matrix in zip(names,matrices):rig.pose.bones[name+side].matrix=matrix;bpy.context.view_layer.update()
