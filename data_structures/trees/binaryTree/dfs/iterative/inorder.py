from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees


def inorder_iterative_traversal(node: TreeNode | None) -> list[int] | None:
    res = []
    if not node:
        return
    stack = [node]
    while stack:
        curr = stack[-1]
        while curr.left:
            curr = curr.left
            stack.append(curr)
        curr = stack.pop()
        res.append(curr.data)
        if curr.right:
            stack.append(curr.right)

        


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    print(inorder_iterative_traversal(root))
