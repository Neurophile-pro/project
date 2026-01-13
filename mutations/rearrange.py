import bpy
from mathutils import Vector
import random
import time
from pathlib import Path

folder = Path("outputs/exp6349")

path = folder / "objs.txt"

# -----------------------------
# CONFIG
# -----------------------------
TARGET_KEYWORDS = ["chair", "table", "sofa"]  # object name contains
MAX_TRANSLATION = 0.5  # meters
SEED = 123

random.seed(SEED)

# -----------------------------
# FIND TARGET OBJECTS
# -----------------------------
def is_real_object(name):
    return (
        "spawn_asset" in name
        and "placeholder" not in name
        and "bbox" not in name
    )

targets = []
names = []
for obj in bpy.data.objects:
    lname = obj.name.lower()
    if obj.type == 'MESH' and is_real_object(lname):
        names.append(lname + " " + str(obj.location[0]) + " " + str(obj.location[1]) + " " + str(obj.location[2]) + "\n")
        print(lname)
        print(obj.location)
        time.sleep(1.25)
        continue
        if any(k in lname for k in TARGET_KEYWORDS):
            targets.append(obj)
#with open(path, 'w') as f:
#    f.writelines(names)

print(f"[INFO] Found {len(targets)=} target objects")

# -----------------------------
# MOVE OBJECTS
# -----------------------------
for obj in targets:
    delta = Vector((
        random.uniform(-MAX_TRANSLATION, MAX_TRANSLATION),
        random.uniform(-MAX_TRANSLATION, MAX_TRANSLATION),
        0.0  # keep on floor
    ))
    obj.location += delta

    print(f"[MOVED] {obj.name} -> {obj.location}")


python -m infinigen.datagen.manage_jobs --output_folder outputs/dataset --overwrite --num_scenes 200 \
--cleanup big_files --pipeline_configs local_64GB.gin monocular.gin indoor_background_configs.gin \
--configs singleroom.gin fast_solve.gin --pipeline_overrides get_cmd.driver_script='infinigen_examples.generate_indoors' \
manage_datagen_jobs.num_concurrent=4 --overrides compose_indoors.restrict_single_supported_roomtype=True
