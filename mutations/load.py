import bpy
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from odg import ObjectDependencyGraph
from utils import is_obj, is_movable, get_pov_objects
from remove import remove_objects
from move import move_objects
from add import add_objects

if __name__=='__main__':

    movable_objects = [obj for obj in bpy.data.objects if is_obj(obj) and is_movable(obj)]

    scene = bpy.context.scene
    depsgraph = bpy.context.evaluated_depsgraph_get()

    pov_objects = get_pov_objects(movable_objects, scene)

    odg = ObjectDependencyGraph(pov_objects, scene, depsgraph)
    odg.print_graph()
    N = len(pov_objects)
    print(f"total objects: {N}")

    argv = sys.argv[sys.argv.index("--") + 1:]
    op = argv[0] # remove, move, add
    variant = argv[1] # low, high, extreme
    out_scene = argv[2]

    if op == "remove":
        remove_objects(variant, pov_objects, odg)
    elif op == "move":
        move_objects(variant, pov_objects, odg, scene)
    elif op == "add":
        add_objects(variant, pov_objects, odg)
    else:
        raise NotImplementedError("will implement more variants later")

    bpy.ops.wm.save_as_mainfile(filepath=str(Path(out_scene) / "coarse" /  "scene.blend"))
