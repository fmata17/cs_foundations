from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees


def preorder_iterative_traversal(node: TreeNode | None) -> list[int] | None:
    res = []
    if not node:
        return
    stack = [node]
    while stack:
        curr = stack.pop()
        res.append(curr.data)
        if curr.right:
            stack.append(curr.right)
        if curr.left:
            stack.append(curr.left)
    return res


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    print(preorder_iterative_traversal(root))
