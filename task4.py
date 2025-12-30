import uuid

import networkx as nx
import matplotlib.pyplot as plt
import heapq


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color # Додатковий аргумент для зберігання кольору вузла
        self.id = str(uuid.uuid4()) # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
        if node is not None:
                graph.add_node(node.id, color=node.color, label=node.val) # Використання id та збереження значення вузла
                if node.left:
                    graph.add_edge(node.id, node.left.id)
                    l = x - 1 / 2 ** layer
                    pos[node.left.id] = (l, y - 1)
                    l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
                if node.right:
                    graph.add_edge(node.id, node.right.id)
                    r = x + 1 / 2 ** layer
                    pos[node.right.id] = (r, y - 1)
                    r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
        return graph


def draw_tree(tree_root):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)} # Використовуйте значення вузла для міток

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


# Створення дерева
heap_tree = [0,4,5,10,1,3]

def create_heap_trea(values):
    heap_list = values[:]
    heapq.heapify(heap_list)
    nodes = [Node(v) for v in heap_list]
    for i in range(len(nodes)):
        left_i = 2 * i + 1
        right_i = 2 * i + 2
        if left_i < len(nodes):
            nodes[i].left = nodes[left_i]
        if right_i < len(nodes):
            nodes[i].right = nodes[right_i]
    return nodes[0] if nodes else None


root = create_heap_trea(heap_tree)
#root = Node(0)
#root.left = Node(4)
#root.left.left = Node(5)
#root.left.right = Node(10)
#root.right = Node(1)
#root.right.left = Node(3)

def dfs_iterative(graph, start_vertex):
    visited = set()
    # Використовуємо стек для зберігання вершин
    stack = [start_vertex]
    while stack:
        # Вилучаємо вершину зі стеку
        vertex = stack.pop()
        if vertex not in visited:
            print(vertex, end=' ')
            # Відвідуємо вершину
            visited.add(vertex)
            # Додаємо сусідні вершини до стеку
            stack.extend(reversed(graph[vertex]))

# Представлення графа за допомогою списку суміжності
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Виклик функції DFS
dfs_iterative(graph, 'A')

# Відображення дерева
draw_tree(root)
