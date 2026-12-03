"""Render the actual rig's 4-second, 24 fps joint check; no interpolated/faked frames."""
import bpy,sys
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:]
root=Path(args[0]).resolve()
threads=int(args[1]) if len(args)>1 else 4
bpy.ops.wm.open_mainfile(filepath=str(root/'stretch-reference-exercise-rig.blend'))
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=8;s.cycles.use_denoising=True
s.render.threads_mode='FIXED';s.render.threads=threads
s.render.use_persistent_data=True
s.render.resolution_x=480;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.filepath=str(root/'frames'/'motion-')
s.frame_start=1;s.frame_end=96;s.render.fps=24
(root/'frames').mkdir(exist_ok=True)
for frame in range(1,97):
    target=root/'frames'/('motion-%04d.png'%frame)
    if target.exists(): continue
    s.frame_set(frame);s.render.filepath=str(target)
    bpy.ops.render.render(write_still=True)
    print('MOTION_FRAME',frame,flush=True)
