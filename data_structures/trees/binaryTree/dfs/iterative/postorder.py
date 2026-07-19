from data_structures.trees.binaryTree.tree_node import TreeNode
from data_structures.trees.binaryTree import sample_trees

r"""
            1
           / \
          2   3
         / \ / \
        4  5 6  7

    postorder = [4, 5, 2, 6, 7, 3, 1]
    pre     =   root -> left -> right
    post    =   left -> right -> root
    post <- =   root -> right -> left
"""


# 2 stacks solution
def postorder_iterative_traversal(root: TreeNode | None) -> list[int]:
    if not root:
        return []
    res, reversed_res = [], []
    stack = [root]
    while stack:
        curr = stack.pop()
        reversed_res.append(curr.data)
        if curr.left:
            stack.append(curr.left)
        if curr.right:
            stack.append(curr.right)
    while reversed_res:
        res.append(reversed_res.pop())
    return res


# 1 stack solution
def postorder_iterative_traversal_pro(root: TreeNode | None) -> list[int]:
    res = []
    stack = []
    curr = root
    last_processed = None
    while curr or stack:
        # go all the way left
        while curr:
            stack.append(curr)
            curr = curr.left

        # peek at the next processing candidate node
        peek = stack[-1]

        # if unprocessed right subtree, explore it
        if peek.right and last_processed is not peek.right:
            curr = peek.right
        # otherwise, node is ready to be processed
        else:
            last_processed = stack.pop()
            res.append(last_processed.data)
    return res


if __name__ == "__main__":
    root = sample_trees.balanced_tree()
    print(postorder_iterative_traversal(root))
    print(postorder_iterative_traversal_pro(root))
