from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees
from collections import deque


def level_order_traversal(node: TreeNode | None) -> None:
    if not node:
        return
    # enque root
    q = deque([node])
    while q:
        curr = q.popleft()
        print(curr.data)  # visit current node
        if curr.left:
            q.append(curr.left)
        if curr.right:
            q.append(curr.right)


def level_order_listed_traversal(node: TreeNode | None) -> None:
    if not node:
        return
    # enque root
    q = deque([node])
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
        print(level)


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    level_order_traversal(root)
    level_order_listed_traversal(root)
