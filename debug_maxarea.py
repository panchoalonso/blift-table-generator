class Solution(object):
    def maxArea(self, height):
        def area(l, r):
            return (r - l)*min(height[l], height[r])
        L, R = 0, len(height)-1
        L1, R1 = L, R
        while True:
            if L1 == R1:
                return area(L, R)
            if height(L) > height(R):
                L1 += 1
            else:
                R1 -= 1
            if area(L1, R1) > area(L, R):
                L, R = L1, R1

sol = Solution()
print(sol.maxArea([1,8,6,2,5,4,8,3,7, 1]))
