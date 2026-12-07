class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        arr = list(hamsters)
        buckets = 0

        for i in range(n):
            if arr[i] != 'H':
                continue

            # Already fed by the left bucket
            if i > 0 and arr[i - 1] == 'B':
                continue

            # Place bucket on the right
            if i + 1 < n and arr[i + 1] == '.':
                arr[i + 1] = 'B'
                buckets += 1

            # Otherwise, place bucket on the left
            elif i > 0 and arr[i - 1] == '.':
                arr[i - 1] = 'B'
                buckets += 1

            # Cannot feed this hamster
            else:
                return -1

        return buckets