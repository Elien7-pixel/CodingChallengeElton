class Solution(object):
    def maxPathSum(self, root):
        # Keep track of the best path 
        self.answer = root.val
        
        def helper(node):
            # If there is no node here, return 0
            if not node:
                return 0
            
            # Check the left side of this node
            left_sum = helper(node.left)
            # Check the right side of this node  
            right_sum = helper(node.right)
            
            # If left side gives us negative numbers, ignore it
            if left_sum < 0:
                left_sum = 0
            # If right side gives us negative numbers, ignore it
            if right_sum < 0:
                right_sum = 0
            
            # Calculate the best path that goes through this node
            # This includes this node + left side + right side
            current_max = node.val + left_sum + right_sum
            # If this is better than the path we had before, we update it
            if current_max > self.answer:
                self.answer = current_max
            
            # Return the best we can give to the parent node
            # We can only go one direction (left Or right, not both)
            return node.val + max(left_sum, right_sum)
        
        # Start checking from the top of the tree
        helper(root)
        return self.answer