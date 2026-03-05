class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        # write - позиция, куда нужно поставить следующий не ноль
        write = 0

        # идем по массиву один раз слева направо
        for i in range(len(nums)):

            # если элемент не 0 - переносим его вперед
            if nums[i] != 0:
                nums[write], nums[i] = nums[i], nums[write]  # ставим ненулевой на write
                write += 1  # следующий ненулевой должен встать правее



# def check(arr):
#     before = arr[:]  
#     Solution().moveZeroes(arr)

#     seen_zero = False
#     for x in arr:
#         if x == 0:
#             seen_zero = True
#         else:
#             assert not seen_zero, arr

#     nz_before = [x for x in before if x != 0]
#     nz_after  = [x for x in arr if x != 0]
#     assert nz_before == nz_after, (before, arr)

#     assert before.count(0) == arr.count(0), (before, arr)


# check([0, 1, 0, 3, 12])      #  [1,3,12,0,0]
# check([1, 2, 3])             # нулей нет
# check([0, 0, 0])             # все нули
# check([1, 0, 0, 2, 0, 3, 0]) # много нулей
# check([])                    # пустой
# print("OK")