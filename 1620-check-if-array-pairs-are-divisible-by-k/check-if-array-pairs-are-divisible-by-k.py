class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        my_dict = defaultdict(int)

        for i in arr:
            r = i % k
            my_dict[r] += 1

        for key in my_dict:
            if key == 0:
                if my_dict[key] % 2 != 0:
                    return False

            elif key == k - key:
                if my_dict[key] % 2 != 0:
                    return False

            elif my_dict[key] != my_dict[k - key]:
                return False

        return True