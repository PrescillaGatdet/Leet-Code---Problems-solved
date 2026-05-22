class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # Step 1: lengths must match
        if len(s) != len(t):
            return False

        # Step 2: count letters in s
        count = {}

        for ch in s:
            count[ch] = count.get(ch, 0) + 1

        # Step 3: remove counts using t
        for ch in t:

            # letter not found
            if ch not in count:
                return False

            count[ch] -= 1

            # too many of one letter
            if count[ch] < 0:
                return False

        # Step 4: everything matched
        return True
