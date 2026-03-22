class ChainedHashMap:

    def __init__(self, size=10):
        self.size = size
        self.buckets = [[] for _ in range(size)]
        self.total_items = 0

    def _hash(self, key):
        return abs(hash(key)) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self.total_items += 1

        # Resize if load factor too high
        if self.total_items / self.size > 0.7:
            self._resize()

    def search(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v

        return None

    def delete(self, key):
        index = self._hash(key)
        bucket = self.buckets[index]

        for i in range(len(bucket)):
            if bucket[i][0] == key:
                bucket.pop(i)
                self.total_items -= 1
                return True

        return False

    def _resize(self):
        old_data = self.buckets
        self.size *= 2
        self.buckets = [[] for _ in range(self.size)]
        self.total_items = 0

        for bucket in old_data:
            for key, value in bucket:
                self.insert(key, value)