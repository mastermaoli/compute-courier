# The Compute Courier

Build the editable 52-second Blender scene from Python and render frame 589, when Maoli points at the route with enough capacity. The city's branching bridges, light trails, office, characters, materials, rig and camera moves are generated locally. No model download, API key or network connection is needed.

## Run

Use Blender 5.3.1 with EEVEE support and Python 3. The launcher uses the Python standard library. Blender supplies bpy and mathutils. Run from the directory containing this README with blender on PATH, or set BLENDER to its executable. Use a new empty output directory outside the source tree.

```sh
mkdir ../courier-output
cd ../courier-output
python3 ../compute-courier/rebuild.py --wire
```

Keep the extracted folder name `compute-courier` for these commands. Omit `--wire` to skip the optional Cycles CPU diagnostic. Generated files stay in the output directory. Open `Courier-v6.blend`, switch to the scene camera and scrub the timeline. Frame 589 is 24.500 seconds into the movie. The two PNGs are `beauty-0589.png` and, with the flag, `wire-0589.png`.

## Follow the build

1. v2/build.py runs the four scripts in v2/src. A fixed seed places the city details. The temporary character carries the original 12 fps blocking.
2. v3/build.py builds two looks. v4/motion.py rigs look B and animates the gaze, arms and hands. v5/neck.py reshapes the transition into the collar.
3. base.py retimes the camera and set animation to 24 fps. courier.py replaces the temporary courier, extends the performance and solves the wrist targets around the hinged box.
4. wire.py shows evaluated triangles with a material override. It turns off depth of field and compositing in memory. The beauty pass keeps the original lens effects.

The scene has 16 camera markers over 1,248 frames. This example renders one frame. To render more, use Blender’s normal animation controls. The final film also has a separate caption, counter, title and audio pass. Those layers and the film itself are excluded. Floating-point differences across devices can change pixels. Other Blender versions are untested.

The Python source code is MIT-licensed. See [LICENSE](LICENSE) and [RIGHTS.md](RIGHTS.md) for the distinction between code, branding, and audiovisual assets.

Production notes: [PRODUCTION.md](PRODUCTION.md).
