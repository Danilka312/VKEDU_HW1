class Solution(object):
    def sortZeroOne(self, nums):

        # указатель z — позиция, куда должен встать следующий 0
        z = 0

        # идем по массиву слева направо ровно один раз
        for i in range(len(nums)):

            # если встретили 0 — ставим его в начало (на позицию z)
            # делаем swap, чтобы не создавать новый массив и работать in-place
            if nums[i] == 0:
                nums[i], nums[z] = nums[z], nums[i]
                z += 1  # теперь следующий 0 должен встать правее


# def check(arr):
#     Solution().sortZeroOne(arr)
#     ok = all(arr[i] <= arr[i+1] for i in range(len(arr)-1))
#     assert ok, arr

# check([1,0,1,0,0,1])
# check([0,0,1,1])
# check([1,1,1])
# check([0,0,0])
# check([])
# print("OK")