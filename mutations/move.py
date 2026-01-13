import bpy
import random
import numpy as np
from mathutils import Vector, Matrix

from utils import on_support, in_pov


def move_objects(type:str, objects, odg, scene):
    num_loc = 0
    num_orient = 0

    if type=="loc_low":
        num_loc = int(random.uniform(0.1, 0.2)*len(objects))

    elif type=="loc_high":
        num_loc = int(random.uniform(0.5, 0.7)*len(objects))

    elif type=="orient_low":
        num_orient = int(random.uniform(0.2, 0.3)*len(objects))

    elif type=="orient_high":
        num_orient = int(random.uniform(0.6, 0.8)*len(objects))

    elif type=="loc_orient_low_high":
        num_loc = int(random.uniform(0.1, 0.2)*len(objects))
        num_orient = int(random.uniform(0.6, 0.8)*len(objects))

    elif type=="loc_orient_high_low":
        num_loc = int(random.uniform(0.5, 0.7)*len(objects))
        num_orient = int(random.uniform(0.2, 0.3)*len(objects))

    elif type=="loc_orient_high_high":
        num_loc = int(random.uniform(0.5, 0.7)*len(objects))
        num_orient = int(random.uniform(0.6, 0.8)*len(objects))

    else:
        raise NotImplementedError("Not Implemented / Typo in name")

    sampled_objects_loc = sample(num_loc, objects, odg)
    print(f"{sampled_objects_loc=}")
    sampled_objects_orient = sample(num_orient, objects, odg)
    print(f"{sampled_objects_orient=}")

    move_loc(sampled_objects_loc, objects, scene, odg)
    move_orient(sampled_objects_orient, objects, scene, odg)

    print("Done")


def move_loc(sampled_objs, objs, scene, odg, max_move = 10, min_move = 5):
    for obj in sampled_objs:
        print("moved", obj.name, "from", obj.location)

        loc = obj.location.copy()
        move_pov(obj, loc, min_move, max_move, odg.parent[obj], scene)

        print("to", obj.location)

        delta = obj.location - loc

        if odg.is_parent(obj):
            print("children:")
            for child in odg.get_subtree(obj):
                if child == obj:
                    continue
                print("moved", child.name, "from", child.location)

                child_loc = child.location.copy()
                child.location += delta

                print("to", child.location)


def move_orient(sampled_objs, objs, scene, odg):
    for obj in sampled_objs:
        print("rotated", obj.name, "from", obj.rotation_quaternion)

        R = Matrix.Rotation(random.uniform(-3, 3), 3, 'Z')
        obj.rotation_mode = 'QUATERNION'
        obj.rotation_quaternion = R.to_quaternion()

        print("to", obj.rotation_quaternion)


def sample(num, objects, odg):
    num = min(num, len(objects))
    n = 0

    sampled_objects = []

    while n<num:
        cand = np.random.choice(objects, 1)[0]

        if cand in sampled_objects:
            continue

        n += 1
        sampled_objects.append(cand)

        if odg.is_parent(cand):
            for child in odg.get_subtree(cand):
                if child in sampled_objects:
                    continue
                n += 1
                sampled_objects.append(child)

#    for obj in sampled_objects:
#        if odg.is_parent(obj):
#            for child in odg.get_subtree(obj):
#                try:
#                    sampled_objects.remove(child)
#                except:
#                    continue

    return sampled_objects


def move_pov(object, loc, min_move, max_move, parent, scene):
    move(object, min_move, max_move, parent, loc, 0)
    tried = 1
    while not in_pov(object, scene):
        move(object, min_move, max_move, parent, loc, tried)
        tried+=1

    print("pov: passed")

    if parent and not on_support(object, parent):
        object.location = loc
        print("skipped")

def move(object, min_move, max_move, parent, loc, tried):
    # TODO: change min_move acc to support else it may go into infinite loop
    object.location = loc + Vector((
        random.uniform(min_move, max_move)*np.random.choice([-1,1]),
        random.uniform(min_move, max_move)*np.random.choice([-1,1]),
        0
    ))

    tries = 1

    while min_move>=0.5 and parent and not on_support(object, parent):
#        print(f"trying again, {object.name=}")
        object.location = loc + Vector((
            random.uniform(min_move, max_move)*np.random.choice([-1,1]),
            random.uniform(min_move, max_move)*np.random.choice([-1,1]),
            0
        ))
        tries += 1
        if tries%500==0:
            min_move-=0.25
#            max_move = min_move

    if parent and not on_support(object, parent):
        if tried % 100 == 0:
            print("support: failed")
    else:
        print("support: passed")
