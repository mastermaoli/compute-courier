"""Headless diagnostic pass. Run on the assembled scene. Does not save the blend."""
import bpy as b
from pathlib import Path
import json, collections
s=b.context.scene
s.frame_set(589)
cam=s.camera
stats=dict(frame=s.frame_current, camera=cam.name, lens_mm=cam.data.lens,
           matrix=[list(row) for row in cam.matrix_world],
           engine=s.render.engine, fps=s.render.fps, frames=[s.frame_start,s.frame_end],
           objects=dict(collections.Counter(o.type for o in s.objects)),
           markers=sorted([m.frame for m in s.timeline_markers]),
           libraries=len(b.data.libraries),external_images=sum(i.source=="FILE" for i in b.data.images))
print("SCENE_INFO",json.dumps(stats))
s.render.engine='CYCLES'
s.cycles.device='CPU'
s.cycles.samples=16
s.cycles.use_denoising=False
s.render.use_compositing=False
cam.data.dof.use_dof=False
s.view_settings.view_transform='Standard'
s.view_settings.look='None'
s.world=b.data.worlds.new('Diagnostic')
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.002,.006,.014,1)
mat=b.data.materials.new('Evaluated triangle edges')
mat.use_nodes=True
nodes=mat.node_tree.nodes
nodes.clear()
wire=nodes.new('ShaderNodeWireframe')
wire.use_pixel_size=True
wire.inputs['Size'].default_value=.39
color=nodes.new('ShaderNodeMixRGB')
color.inputs[1].default_value=(.002,.009,.022,1)
color.inputs[2].default_value=(.24,.74,.92,1)
emit=nodes.new('ShaderNodeEmission')
out=nodes.new('ShaderNodeOutputMaterial')
link=mat.node_tree.links.new
link(wire.outputs[0],color.inputs[0])
link(color.outputs[0],emit.inputs[0])
link(emit.outputs[0],out.inputs[0])
b.context.view_layer.material_override=mat
s.render.filepath=str(Path.cwd()/'wire-0589.png')
b.ops.render.render(write_still=True)
