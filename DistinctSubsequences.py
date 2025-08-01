class Solution(object):
    def numDistinct(self, s, t):
        # Find out how long each string is
        s_len = len(s)  # Length of first string
        t_len = len(t)  # Length of second string
        
        # Make a table to store our answers
        # The table is like a grid with (s_len + 1) rows and (t_len + 1) columns
        # We need +1 because we also consider the empty string
        table = []
        for i in range(s_len + 1):  # Make enough rows
            row = []  # Start a new row
            for j in range(t_len + 1):  # Make enough columns
                row.append(0)  # Put 0 in each spot
            table.append(row)  # Add this row to our table
        
        # Fill the first column with 1's
        # This means there's always 1 way to make an empty string
        for i in range(s_len + 1):
            table[i][0] = 1
        
        # Now we fill the rest of the table
        for i in range(1, s_len + 1):  # Go through each row
            for j in range(1, t_len + 1):  # Go through each column
                # Copy the value from above (skip current letter)
                table[i][j] = table[i-1][j]
                # If the letters match, add more ways
                if s[i-1] == t[j-1]:
                    table[i][j] = table[i][j] + table[i-1][j-1]
        
        # The answer is in the bottom right corner
        return table[s_len][t_len]