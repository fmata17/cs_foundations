from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees
from collections import deque


def level_order_traversal(root: TreeNode | None) -> list[int]:
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        curr = q.popleft()
        res.append(curr.data)  # visit current node
        if curr.left:
            q.append(curr.left)
        if curr.right:
            q.append(curr.right)
    return res


def level_order_listed_traversal(root: TreeNode | None) -> list[list[int]]:
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        level = []
        level_length = len(q)
        for _ in range(level_length):
            curr = q.popleft()
            level.append(curr.data)  # visit current node
            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)
        res.append(level)
    return res


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    print(level_order_traversal(root))
    print(level_order_listed_traversal(root))
