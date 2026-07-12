from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees


def preorder_traversal(node: TreeNode | None) -> None:
    if not node:
        return
    print(node.data)
    preorder_traversal(node.left)
    preorder_traversal(node.right)


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    preorder_traversal(root)
