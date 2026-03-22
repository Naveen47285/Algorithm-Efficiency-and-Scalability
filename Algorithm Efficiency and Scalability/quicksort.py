import random

class QuickSortAlgorithms:

    def randomized_sort(self, data):
        if len(data) == 0:
            return data
        self._rand_qs(data, 0, len(data) - 1)
        return data

    def _rand_qs(self, data, low, high):
        if low >= high:
            return

        pivot_index = self._random_partition(data, low, high)

        self._rand_qs(data, low, pivot_index - 1)
        self._rand_qs(data, pivot_index + 1, high)

    def _random_partition(self, data, low, high):
        rand_idx = random.randint(low, high)
        data[rand_idx], data[high] = data[high], data[rand_idx]

        pivot = data[high]
        i = low

        for j in range(low, high):
            if data[j] <= pivot:
                data[i], data[j] = data[j], data[i]
                i += 1

        data[i], data[high] = data[high], data[i]
        return i

    def deterministic_sort(self, data):
        if len(data) == 0:
            return data
        self._det_qs(data, 0, len(data) - 1)
        return data

    def _det_qs(self, data, low, high):
        if low >= high:
            return

        pivot_index = self._fixed_partition(data, low, high)

        self._det_qs(data, low, pivot_index - 1)
        self._det_qs(data, pivot_index + 1, high)

    def _fixed_partition(self, data, low, high):
        pivot = data[low]
        left = low + 1

        for i in range(low + 1, high + 1):
            if data[i] < pivot:
                data[i], data[left] = data[left], data[i]
                left += 1

        data[low], data[left - 1] = data[left - 1], data[low]
        return left - 1