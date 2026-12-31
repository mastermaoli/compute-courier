import bpy as b
from pathlib import Path
D=Path(__file__).resolve().parent
s=b.context.scene
s.name='Compute Courier | V6 • 24'
s.frame_start=1;s.frame_end=1248;s.render.fps=24
s.render.resolution_x=1280;s.render.resolution_y=720;s.render.resolution_percentage=100
s.render.filepath='//frames/C_';s.eevee.taa_render_samples=10;s.eevee.use_overscan=True;s.eevee.overscan_size=3.0
s.render.image_settings.compression=12
b.context.preferences.filepaths.save_version=0
for m in s.timeline_markers:m.frame=2*m.frame-1
ends={m.frame-2 for m in s.timeline_markers}
def curves(action):
 for lay in action.layers:
  for strip in lay.strips:
   for bag in strip.channelbags:
    yield from bag.fcurves
for action in b.data.actions:
 for fc in curves(action):
  pts=fc.keyframe_points
  for j,k in enumerate(pts):
   f=k.co.x;g=2*f-1
   step=j+1<len(pts) and pts[j+1].co.x==f+1
   for p in (k.handle_left,k.handle_right,k.co):p.x=2*p.x-1
   if (step and fc.data_path in ('scale','energy')) or (g in ends and fc.data_path in ('location','rotation_euler','lens','dof.focus_distance','dof.aperture_fstop') and ('Macro dolly' in action.name or 'Shift' in action.name)):k.interpolation='CONSTANT'
   if fc.data_path in ('location','rotation_euler','lens','dof.focus_distance','dof.aperture_fstop') and ('Macro dolly' in action.name or 'Shift' in action.name) and g not in ends:k.interpolation='LINEAR'
  fc.update()
s.frame_set(1)

