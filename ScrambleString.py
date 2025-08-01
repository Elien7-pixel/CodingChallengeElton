class Solution(object):
    def isScramble(self, s1, s2):
        # First check if they are the same length
        if len(s1) != len(s2):
            return False
        
        # If they are exactly the same, then yes it's scrambled
        if s1 == s2:
            return True
        
        # Count how many of each letter we have in both strings
        letters1 = {}  # Dictionary to count letters in s1
        letters2 = {}  # Dictionary to count letters in s2
        
        # Count letters in first string
        for char in s1:
            letters1[char] = letters1.get(char, 0) + 1
        # Count letters in second string  
        for char in s2:
            letters2[char] = letters2.get(char, 0) + 1
        
        # If they don't have the same letters, it can't be scrambled
        if letters1 != letters2:
            return False
        
        # If string is very small, just check if they're equal
        if len(s1) <= 1:
            return s1 == s2
        
        # Try splitting the strings at different positions
        for i in range(1, len(s1)):
            # Split first string into left and right parts
            left1 = s1[:i]    # First part of s1
            right1 = s1[i:]   # Second part of s1
            
            # Try splitting s2 in the same position
            left2_option1 = s2[:i]    # First part of s2
            right2_option1 = s2[i:]   # Second part of s2
            
            # Try splitting s2 in the opposite way (swapped)
            left2_option2 = s2[-i:]   # Last part of s2
            right2_option2 = s2[:-i]  # First part of s2
            
            # Check if either way of splitting works
            if (self.isScramble(left1, left2_option1) and self.isScramble(right1, right2_option1)) or                (self.isScramble(left1, left2_option2) and self.isScramble(right1, right2_option2)):
                return True
        
        # If no way of splitting worked, it's not scrambled
        return False