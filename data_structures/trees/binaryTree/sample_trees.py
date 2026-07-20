from data_structures.trees.binaryTree.tree_node import TreeNode


def balanced_tree():
    r"""Creates a balanced binary tree with the following structure:
            1
           / \
          2   3
         / \ / \
        4  5 6  7
    """
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)
    root.right.left = TreeNode(6)
    root.right.right = TreeNode(7)
    return root


def unleveled_tree():
    r"""Creates an unbalanced binary tree with the following structure:
            3
           /  \
          5    1
         / \  / \
        6   2 9  8
           / \
          7   4
    """
    root = TreeNode(3)
    root.left = TreeNode(5)
    root.right = TreeNode(1)
    root.left.left = TreeNode(6)
    root.left.right = TreeNode(2)
    root.left.right.left = TreeNode(7)
    root.left.right.right = TreeNode(4)
    root.right.left = TreeNode(9)
    root.right.right = TreeNode(8)
    return root
