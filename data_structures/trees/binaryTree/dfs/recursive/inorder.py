from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees


def inorder_traversal(node: TreeNode | None) -> None:
    if not node:
        return
    inorder_traversal(node.left)
    print(node.data)
    inorder_traversal(node.right)


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    inorder_traversal(root)
