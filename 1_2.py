class Solution(object):
    def mergeTwoSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """

        n = len(nums1)
        m = len(nums2)

        # создаем результирующий массив который будет с размером n + m
        c = []

        # создаем два указателя, f для первого массива и s - для второго
        f = 0
        s = 0

        # двигаемся пока не дошли до конца в одном из массивов
        while f < n and s < m:
            if nums1[f] <= nums2[s]:  # добавляем в результирующий массив тот элемент который меньше чем у оппонента
                c.append(nums1[f])
                f += 1
            else:
                c.append(nums2[s])
                s += 1

        while f < n:  # если дошли до конца то просто дописываем хвост другого массива 
            c.append(nums1[f]); f += 1

        while s < m:
            c.append(nums2[s]); s += 1

        return c
    


# if __name__ == "__main__":
#     sol = Solution()
#     print(sol.mergeTwoSortedArrays([1,3,10], [2,2,7,11]))  # [1,2,2,3,7,10,11]