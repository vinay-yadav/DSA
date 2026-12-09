"""
Construct Binary Tree from Preorder and Inorder Traversal
"""

from Utilities.tree import TreeNode, preOrderTraversal

# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        n = len(preorder)

        inorder_dict = {}
        for idx, val in enumerate(inorder):
            inorder_dict[val] = idx

        def build_tree(preroot_index, s, e) -> TreeNode | None:
            root = preorder[preroot_index]
            inorder_root_index = inorder_dict[root]

            node = TreeNode(root)

            if s == e:
                return node

            left_count = inorder_root_index - s
            if left_count != 0:
                left_preorder_root = preroot_index + 1
                node.left = build_tree(left_preorder_root, s, inorder_root_index - 1)

            right_count = e - inorder_root_index
            if right_count != 0:
                right_preorder_root = preroot_index + left_count + 1
                node.right = build_tree(right_preorder_root, inorder_root_index + 1, e)

            return node

        return build_tree(0, 0, n - 1)


if __name__ == "__main__":
    testCases = [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
        ([-1], [-1], [-1]),
    ]

    for idx, (*inputs, expected) in enumerate(testCases):
        result = Solution().buildTree(*inputs)  # type: ignore
        result = preOrderTraversal(result)
        status = "Pass" if result == expected else "Fail"
        print(f"Input {idx}: {{{status} -> {result}}}")
