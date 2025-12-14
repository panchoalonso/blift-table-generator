class Solution(object):
    def maxArea(self, height):
        """
        Only syntax error fixed - still has logic issues
        """
        def area(l, r):
            return (r - l)*min(height[l], height[r])
        L, R = 0, len(height)-1
        L1, R1 = L, R
        while True:
            if L1 == R1:
                return area(L, R)
            if height[L] > height[R]:  # Fixed syntax but logic is still wrong
                L1 += 1
            else:
                R1 -= 1
            if area(L1, R1) > area(L, R):
                L, R = L1, R1

sol = Solution()
result = sol.maxArea([1,8,6,2,5,4,8,3,7, 1])
print(f"Result with syntax-only fix: {result}")
print(f"Expected correct answer: 49")
print(f"This gives wrong answer because of logic bug!")
