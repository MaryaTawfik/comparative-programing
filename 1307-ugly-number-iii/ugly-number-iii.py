class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def count_(num):
            return (num//a + num//b + num//c -num//math.lcm(a,b) - num//math.lcm(b,c) - num//math.lcm(a,c) + num//math.lcm(a,b,c))
        left,right=0,10**18

        while left < right:
            mid = (left + right)//2
            print(count_(mid),mid)
            if count_(mid) >= n:
                right = mid 
            else:
                left = mid + 1
        return left
            

