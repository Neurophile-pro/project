import bpy
from mathutils import Vector

def find_support_under_object(obj, scene, depsgraph, z_offset=0.05):
    """
    Returns the supporting object under `obj`, or None if floor / no support.
    """

    # Use bounding box bottom center (world space)
    bbox_world = [obj.matrix_world @ Vector(c) for c in obj.bound_box]
    bottom_z = min(v.z for v in bbox_world)
    center_xy = sum((Vector((v.x, v.y, 0)) for v in bbox_world), Vector()) / 8.0

    origin = Vector((center_xy.x, center_xy.y, bottom_z + z_offset))
    direction = Vector((0, 0, -1))

    support = None

    for _ in range(5):
        hit, location, normal, face_index, hit_obj, matrix = scene.ray_cast(
            depsgraph, origin, direction
        )

        if not hit:
            break

        # Ignore self-hit
        if hit_obj == obj:
            origin = location + Vector((0, 0, -0.01))
            continue

        support = hit_obj
        break

    if support is None:
#        print(f"[SUPPORT] None for {obj.name}")
        return None

 #   print(f"[SUPPORT] {obj.name} -> {support.name}")
    return support
