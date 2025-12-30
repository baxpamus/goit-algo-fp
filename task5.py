import uuid
import heapq
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title="", pause=0.6):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}

    plt.clf()
    if title:
        plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.pause(pause)


def create_heap_tree(values):
    heap_list = values[:]
    heapq.heapify(heap_list)

    nodes = [Node(v) for v in heap_list]
    for i in range(len(nodes)):
        li = 2 * i + 1
        ri = 2 * i + 2
        if li < len(nodes):
            nodes[i].left = nodes[li]
        if ri < len(nodes):
            nodes[i].right = nodes[ri]

    return nodes[0] if nodes else None


COLORS = [
    "#1A237E",
    "#283593",
    "#303F9F",
    "#3949AB",
    "#5C6BC0",
    "#7986CB",
    "#9FA8DA",
    "#C5CAE9",
]


def reset_colors(root, color="skyblue"):
    if not root:
        return
    q = deque([root])
    seen = set()
    while q:
        n = q.popleft()
        if n.id in seen:
            continue
        seen.add(n.id)
        n.color = color
        if n.left:
            q.append(n.left)
        if n.right:
            q.append(n.right)


def dfs_visual(root, pause=0.6):
    step = 0
    def dfs(node):
        nonlocal step
        if not node:
            return
        node.color = COLORS[step % len(COLORS)]
        step += 1
        draw_tree(root, title=f"DFS: крок {step}, вузол {node.val}", pause=pause)
        dfs(node.left)
        dfs(node.right)
    dfs(root)


def bfs_visual(root, pause=0.6):
    q = deque([root])
    step = 0
    seen = set()
    while q:
        node = q.popleft()
        if node.id in seen:
            continue
        seen.add(node.id)
        node.color = COLORS[step % len(COLORS)]
        step += 1
        draw_tree(root, title=f"BFS: крок {step}, вузол {node.val}", pause=pause)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)


if __name__ == "__main__":
    heap_tree = [0, 4, 5, 10, 1, 3]
    root = create_heap_tree(heap_tree)

    plt.ion()
    plt.figure(figsize=(8, 5))

    # DFS
    reset_colors(root)
    draw_tree(root, title="DFS: старт", pause=0.8)
    dfs_visual(root, pause=0.8)
    draw_tree(root, title="DFS: завершено", pause=1.0)

    # BFS
    reset_colors(root)
    draw_tree(root, title="BFS: старт", pause=0.8)
    bfs_visual(root, pause=0.8)
    draw_tree(root, title="BFS: завершено", pause=1.0)

    plt.ioff()
    plt.show()