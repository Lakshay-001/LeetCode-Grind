# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def preorderTraversal(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        arr=[]
        def trav(arr,root):
            if root is None:
                return
            arr.append(root.val)
            trav(arr,root.left)
            trav(arr,root.right)
        trav(arr,root)
        return arr
        
        