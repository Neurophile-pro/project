import bpy
import sys
import random
from mathutils import Vector, Matrix
from pathlib import Path

# ----------------------------
# Args
# ----------------------------
argv = sys.argv[sys.argv.index("--") + 1:]
variant = argv[0]
seed = int(argv[1], 16)
out_scene = argv[2]

random.seed(seed)

# ----------------------------
# Helpers
# ----------------------------
def is_real_object(obj):
    n = obj.name.lower()
    return (
        obj.type == "MESH"
        and "spawn_asset" in n
        and "placeholder" not in n
        and "bbox" not in n
    )

objects = [o for o in bpy.data.objects if is_real_object(o)]

def delete_objects(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        o.select_set(True)
    bpy.ops.object.delete()

def move_objects(objs, max_delta=3.0):
    for o in objs:
        print("MOVED:", o.name, o.location, o.rotation_quaternion, "to", end=' ')
        o.location += Vector((
            random.uniform(-max_delta, max_delta),
            random.uniform(-max_delta, max_delta),
            0.0
        ))
        scale = o.scale.copy()

        R = Matrix.Rotation(random.uniform(-0.5, 0.5), 4, 'Z')
        o.rotation_mode = 'QUATERNION'
        o.rotation_quaternion = R.to_quaternion()

        o.scale = scale

        print(o.location, o.rotation_quaternion)

def add_objects(n):
    # IMPORTANT: using finalized assets (append)
    # assumes you prepared assets via generate_individual_assets.py
    asset_blend = "assets/chair.blend"
    obj_name = "Chair"

    for _ in range(n):
        with bpy.data.libraries.load(asset_blend, link=False) as (df, dt):
            dt.objects = [obj_name]
        o = dt.objects[0]
        bpy.context.scene.collection.objects.link(o)
        o.location = Vector((
            random.uniform(1, 10),
            random.uniform(1, 10),
            0.15
        ))

# ----------------------------
# Variant logic
# ----------------------------
N = len(objects)

if variant == "v01":
    pass

elif variant == "v02":
    delete_objects(objects)

elif variant == "v03":
    delete_objects(random.sample(objects, min(random.randint(1,5), N)))

elif variant == "v04":
    delete_objects(random.sample(objects, min(random.randint(6,10), N)))

elif variant == "v05":
    k = min(random.randint(10,15), max(1, N-2))
    delete_objects(random.sample(objects, k))

elif variant == "v06":
    move_objects(random.sample(objects, min(random.randint(1,5), N)))

elif variant == "v07":
    add_objects(random.randint(1,3))

elif variant == "v08":
    add_objects(random.randint(4,6))

elif variant == "v09":
    delete_objects(random.sample(objects, min(random.randint(3,6), N)))
    add_objects(random.randint(7,10))

elif variant == "v10":
    delete_objects(objects)
    add_objects(random.randint(1,5))

elif variant == "v11":
    delete_objects(objects)
    add_objects(random.randint(5,10))

elif variant == "v12":
    delete_objects(objects)
    add_objects(random.randint(11,15))

elif variant == "v13":
    move_objects(
        random.sample(objects, min(random.randint(6,10), N)),
        max_delta=5.0
    )

else:
    raise ValueError("Unknown variant")

# ----------------------------
# Save
# ----------------------------

scene = bpy.context.scene
world = scene.world

# Lock color management
scene.view_settings.view_transform = 'Standard'
scene.view_settings.look = 'None'
scene.view_settings.exposure = 0.0
scene.view_settings.gamma = 1.0

# Make renders deterministic
scene.cycles.use_denoising = False
scene.cycles.seed = 0
scene.cycles.use_animated_seed = False

if world and world.use_nodes:
    for node in world.node_tree.nodes:
        # Background node controls HDRI strength
        if node.type == 'BACKGROUND':
            node.inputs['Strength'].default_value = 1.0


bpy.ops.wm.save_as_mainfile(filepath=str(Path(out_scene) / "coarse" /  "scene.blend"))
