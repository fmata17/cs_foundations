from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees


def postorder_traversal(node: TreeNode | None) -> None:
    if not node:
        return
    postorder_traversal(node.left)
    postorder_traversal(node.right)
    print(node.data)


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    postorder_traversal(root)
