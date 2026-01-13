from support import find_support_under_object

class ObjectDependencyGraph:
    '''
    Graph with supporting objects as parents and objects on the support as children
    '''

    def __init__(self, objects, scene, depsgraph):
        self.parent = {}
        self.children = {}

        self.objects = objects

        self.scene = scene
        self.depsgraph = depsgraph

        for obj in objects:
            self.parent[obj] = None
            self.children[obj] = set()
#            print(obj.name, obj.location)

        self.build()

    def build(self):
        for obj in self.objects:
            support = find_support_under_object(obj, self.scene, self.depsgraph)

            if support is None or support not in self.objects:
                continue
            else:
                self.parent[obj] = support
                self.children[support].add(obj)

    def get_subtree(self, obj):
        subtree = [obj]
        stack = [obj]

        while stack:
            root = stack.pop()
            for child in self.children[root]:
                subtree.append(child)
                stack.append(child)
        return subtree

    def is_parent(self, obj):
        return len(self.children[obj]) > 0

    def print_graph(self):
        visited = {}
        for obj in self.objects:
            visited[obj.name] = False

        for obj in self.objects:
            if not visited[obj.name] and self.parent[obj] is None:
                visited[obj.name] = True
                print(f"Parent: {obj.name.split('.')[0]}")
                print("children:", end = ' ')
                for child in self.children[obj]:
                    visited[child.name] = self.is_parent(child)
                    print(child.name.split('.')[0], end = '   ')
                print("\n")

