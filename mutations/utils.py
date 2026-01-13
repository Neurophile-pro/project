from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

STATIC_FACTORIES = {
    "WindowFactory",
    "PanelDoorFactory",
    "GlassPanelDoorFactory",
    "CeilingLightFactory",
    "WallArtFactory",
}

INF = 10000

def is_obj(object):
    return ('spawn_asset' in object.name)

def is_movable(object):
    if any(f in object.name for f in STATIC_FACTORIES):
        return False
    else:
        return True

def get_pov_objects(objects, scene, offset=0.0001):
    cam = scene.camera

    pov_objects = []

    for obj in objects:
        co = world_to_camera_view(scene, cam, obj.location)

        if 0+offset <= co.x <= 1-offset and 0+offset <= co.y <= 1-offset and co.z >= 0:
            pov_objects.append(obj)

    return pov_objects

def on_support(object, support) -> bool:
    bbox_obj = [object.matrix_world @ Vector(c) for c in object.bound_box]
    bbox_support = [support.matrix_world @ Vector(c) for c in support.bound_box]

    obj_bounds = [INF, -INF]*3
    support_bounds = [INF, -INF]*3

    for v_o, v_s in zip(bbox_obj, bbox_support):
        obj_bounds[0] = min(v_o.x, obj_bounds[0])
        obj_bounds[1] = max(v_o.x, obj_bounds[1])
        obj_bounds[2] = min(v_o.y, obj_bounds[2])
        obj_bounds[3] = max(v_o.y, obj_bounds[3])
        obj_bounds[4] = min(v_o.z, obj_bounds[4])
        obj_bounds[5] = max(v_o.z, obj_bounds[5])

        support_bounds[0] = min(v_s.x, support_bounds[0])
        support_bounds[1] = max(v_s.x, support_bounds[1])
        support_bounds[2] = min(v_s.y, support_bounds[2])
        support_bounds[3] = max(v_s.y, support_bounds[3])
        support_bounds[4] = min(v_s.z, support_bounds[4])
        support_bounds[5] = max(v_s.z, support_bounds[5])

    for i in range(1,6,2):
        obj_bounds[i] *= -1
        support_bounds[i] *= -1

    return all([b_o > b_s for b_o, b_s in zip(obj_bounds, support_bounds)])

def in_pov(object, scene, offset = 0.0001) -> bool:
    cam = scene.camera
    co = world_to_camera_view(scene, cam, object.location)
#    print(f"{co=}")
    return 0+offset <= co.x <= 1-offset and 0+offset <= co.y <= 1-offset and co.z >= 0
