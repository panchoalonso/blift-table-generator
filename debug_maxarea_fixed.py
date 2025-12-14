class Solution(object):
    def maxArea(self, height):
        """
        Corrected solution using two-pointer approach
        """
        def area(l, r):
            return (r - l) * min(height[l], height[r])

        L, R = 0, len(height) - 1
        max_area = area(L, R)

        while L < R:
            # Move the pointer with smaller height inward
            if height[L] < height[R]:  # Fixed: brackets instead of parentheses
                L += 1
            else:
                R -= 1

            # Update max area if current area is larger
            current_area = area(L, R)
            if current_area > max_area:
                max_area = current_area

        return max_area


# Test
sol = Solution()
result = sol.maxArea([1,8,6,2,5,4,8,3,7,1])
print(f"Result: {result}")
print(f"Expected: 49 (indices 1 and 8: min(8,7) * (8-1) = 7 * 7 = 49)")
