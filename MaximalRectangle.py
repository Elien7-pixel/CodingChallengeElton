class Solution(object):
    def maximalRectangle(self, matrix):
        # If there's no grid, return 0
        if not matrix:
            return 0
        
        # Start with 0 area
        max_area = 0
        rows = len(matrix)  
        cols = len(matrix[0])  
        
        # Look at every single spot in the grid
        for i in range(rows):
            for j in range(cols):
                # If we find a '1', let's see how big a rectangle we can make
                if matrix[i][j] == '1':
                    # First count how wide we can go from this spot
                    width = 0
                    for k in range(j, cols):
                        if matrix[i][k] == '1':
                            width += 1  # Keep going right
                        else:
                            break  # Stop if we hit a '0'
                    
                    # Now we go down and see how tall we can make it
                    height = 1
                    min_width = width  # update smallest width as we go down
                    
                    # Check each row below this one
                    for r in range(i + 1, rows):
                        if matrix[r][j] == '0':
                            break  # Stop if we hit a '0' going down
                        height += 1  # We can go one more row down
                        # Check how wide we can go in this new row
                        current_width = 0
                        for k in range(j, cols):
                            if matrix[r][k] == '1':
                                current_width += 1
                            else:
                                break
                        # The rectangle can only be as wide as the narrowest row
                        min_width = min(min_width, current_width)
                        # Calculate area and see if it's bigger than what we had
                        max_area = max(max_area, height * min_width)
                    
                    # Check the area for the rectangle we found that is only one row tall
                    # This is important because we might have a rectangle that is just one row

                    max_area = max(max_area, 1 * width)
        
        return max_area