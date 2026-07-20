from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees
from collections import deque


def reverse_level_order_traversal(root: TreeNode) -> list[int]:
    if not root:
        return []
    res = []
    q = deque([root])
    while q:
        curr = q.popleft()
        res.append(curr.data)
        # enqueue right before left so reversing the traversal
        # preserves left-to-right order within each level.
        if curr.right:
            q.append(curr.right)
        if curr.left:
            q.append(curr.left)
    return list(reversed(res))


def reverse_level_order_listed_traversal(root: TreeNode) -> list[list[int]]:
    if not root:
        return []
    levels = []
    q = deque([root])
    while q:
        level_size = len(q)
        level = []
        for _ in range(level_size):
            curr = q.popleft()
            level.append(curr.data)
            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)
        levels.append(level)
    return levels[::-1]  # reverse order


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    print(reverse_level_order_traversal(root))
    print(reverse_level_order_listed_traversal(root))
