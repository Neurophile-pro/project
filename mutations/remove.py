import bpy
import numpy as np
import random

def remove(objects):
    for obj in objects:
        print(f"removed {obj.name}")
        bpy.data.objects.remove(obj, do_unlink=True)

def remove_objects(type:str, objects, odg):
    if type=="low":
        num = int(random.uniform(0.2, 0.3)*len(objects))
    elif type=="high":
        num = int(random.uniform(0.6, 0.8)*len(objects))
    elif type=="extreme":
        num = len(objects)
    else:
        raise ValueError(f"type: {type} not defined")

    sampled_objects = sample(objects, odg, num)
    remove(sampled_objects)

def sample(objects, odg, num):
    num = min(num, len(objects))

    n = 0
    sampled_objects = []
    while n<num:
        obj = np.random.choice(objects, 1)[0]
        if obj in sampled_objects:
            continue
        n += 1
        sampled_objects.append(obj)
        if odg.is_parent(obj):
            for child in odg.get_subtree(obj):
                if child not in sampled_objects:
                    n += 1
                    sampled_objects.append(child)

    return sampled_objects


