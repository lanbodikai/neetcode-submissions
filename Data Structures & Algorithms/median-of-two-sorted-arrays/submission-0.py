class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        low = 0
        high = len(nums1)

        target = (len(nums1) + len(nums2) + 1) // 2

        while low <= high:

            mid = (low + high) // 2
            remain = target - mid

            left1 = nums1[mid - 1] if mid > 0 else float("-inf")
            right1 = nums1[mid] if mid < len(nums1) else float("inf")

            left2 = nums2[remain - 1] if remain > 0 else float("-inf")
            right2 = nums2[remain] if remain < len(nums2) else float("inf")

            if left1 <= right2 and left2 <= right1:
                total = len(nums1) + len(nums2)

                if total % 2 == 1:
                    return max(left1, left2)

                else:
                    left_max = max(left1, left2)
                    right_min = min(right1, right2)

                    return (left_max + right_min) / 2

            elif left1 > right2:
                high = mid - 1

            elif left2 > right1:
                low = mid + 1