class Solution(object):
    def evenFirst(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        # evenIndex - позиция, куда должен встать следующий четный элемент
        evenIndex = 0

        # i идет по всему массиву слева направо
        for i in range(len(nums)):

            # если текущий элемент четный — переносим его в начало
            if nums[i] % 2 == 0:

                # ставим текущий четный на evenIndex,
                # а то что было на evenIndex уедет на место i
                nums[i], nums[evenIndex] = nums[evenIndex], nums[i]

                # увеличиваем границу четных, так что следующий четный встанет правее
                evenIndex += 1



