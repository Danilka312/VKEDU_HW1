class Solution(object):
    def sortColors(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        # low - граница для 0 (все что левее low уже точно 0)
        low = 0

        # mid - текущая позиция, которую мы сейчас проверяем
        mid = 0

        # high - граница для 2 (все что правее high уже точно 2)
        high = len(nums) - 1

        # пока mid не пересек high, у нас есть "неразобранная" часть массива
        while mid <= high:

            # если встретили 0, то отправляем его в начало на позицию low
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]  # swap 0 на левую границу
                low += 1   # расширяем зону нулей
                mid += 1   # двигаемся дальше позиция mid уже разобрана

            # если 1 -она должна быть в середине, просто двигаем mid
            elif nums[mid] == 1:
                mid += 1

            # если 2 -отправляем ее в конец на позицию high
            else:  # nums[mid] == 2
                nums[mid], nums[high] = nums[high], nums[mid]  # swap 2 на правую границу
                high -= 1  # расширяем зону двоек


# Проверил на leetcode, все тесты прошло https://leetcode.com/problems/sort-colors/submissions/1939105854