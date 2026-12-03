"""Place joint centers from the approved preview and actual mesh depth.
blender -b -P measure_joints.py -- master.blend joint_landmarks.json joint-positions.json
"""
import bpy,sys,json,numpy as np
from pathlib import Path
from mathutils import Vector
source,landmark_file,result=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=source)
s=bpy.context.scene;o=next(o for o in bpy.data.objects if o.type=='MESH');cam=s.camera
spec=json.loads(Path(landmark_file).read_text());width,height=spec['image_size']
a=np.empty(len(o.data.vertices)*3,np.float64);o.data.vertices.foreach_get('co',a);a=a.reshape(-1,3)
m=np.array(o.matrix_world);world=a@m[:3,:3].T+m[:3,3]
m=np.array(cam.matrix_world.inverted());view=world@m[:3,:3].T+m[:3,3]
frame=cam.data.view_frame(scene=s)
xmin,xmax=min(p.x for p in frame),max(p.x for p in frame)
ymin,ymax=min(p.y for p in frame),max(p.y for p in frame)
px=(view[:,0]-xmin)/(xmax-xmin)*width;py=(ymax-view[:,1])/(ymax-ymin)*height
joints={}
for name,(x,y) in spec['landmarks'].items():
 mask=(px-x)**2+(py-y)**2<20**2
 if not mask.any():raise ValueError('No mesh under landmark: '+name)
 depth=float((np.quantile(view[mask,2],.05)+np.quantile(view[mask,2],.95))*.5)
 p=cam.matrix_world@Vector((xmin+x/width*(xmax-xmin),ymax-y/height*(ymax-ymin),depth))
 joints[name]=[round(float(v),5) for v in p]
Path(result).write_text(json.dumps(joints,indent=2)+'\n')
