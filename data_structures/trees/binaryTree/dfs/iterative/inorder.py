from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees


def inorder_iterative_traversal(root: TreeNode | None) -> list[int]:
    """
    This algorithm has two pieces of state:
    - curr: the current node being explored
    - stack: the ancestors to return to after finishing their left subtree
    """
    res = []
    stack = []
    curr = root

    while curr or stack:
        # descend as far left as possible
        while curr:
            stack.append(curr)
            curr = curr.left

        # visit the next node whose left subtree is complete
        curr = stack.pop()
        res.append(curr.data)

        # begin exploring its right subtree
        curr = curr.right

    return res


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    print(inorder_iterative_traversal(root))
