# 231. Power of Two
def isPowerOfTwo(n):
    return n > 0 and (n & (n - 1)) == 0


# 342. Power of Four
def isPowerOfFour(n):
    while n > 1:
        if n % 4 != 0:
            return False
        n //= 4

    return n == 1


# 693. Binary Number with Alternating Bits
def hasAlternatingBits(n):
    prev = n & 1
    n >>= 1

    while n:
        cur = n & 1

        if cur == prev:
            return False

        prev = cur
        n >>= 1

    return True


# 191. Number of 1 Bits
def hammingWeight(n):
    count = 0

    while n:
        count += n & 1
        n >>= 1

    return count


# Faster version of Number of 1 Bits
def hammingWeightFast(n):
    count = 0

    while n:
        n = n & (n - 1)
        count += 1

    return count


# 338. Counting Bits
def countBits(n):
    dp = [0] * (n + 1)

    for i in range(1, n + 1):
        dp[i] = dp[i // 2] + (i % 2)

    return dp


# 136. Single Number
def singleNumber(nums):
    ans = 0

    for num in nums:
        ans ^= num

    return ans


# 268. Missing Number (Sum Method)
def missingNumber(nums):
    n = len(nums)

    return n * (n + 1) // 2 - sum(nums)


# Missing Number (XOR Method)
def missingNumberXOR(nums):
    ans = len(nums)

    for i in range(len(nums)):
        ans ^= i ^ nums[i]

    return ans


# 476. Number Complement
def findComplement(num):
    mask = 1

    while mask <= num:
        mask <<= 1

    return (mask - 1) ^ num


# 190. Reverse Bits
def reverseBits(n):
    ans = 0

    for _ in range(32):
        ans <<= 1
        ans |= (n & 1)
        n >>= 1

    return ans


# ---------------- TEST CASES ----------------

print("Power of Two:")
print(isPowerOfTwo(16))   # True
print(isPowerOfTwo(18))   # False

print("\nPower of Four:")
print(isPowerOfFour(16))  # True
print(isPowerOfFour(8))   # False

print("\nAlternating Bits:")
print(hasAlternatingBits(5))   # True
print(hasAlternatingBits(7))   # False

print("\nNumber of 1 Bits:")
print(hammingWeight(11))       # 3
print(hammingWeightFast(11))   # 3

print("\nCounting Bits:")
print(countBits(5))            # [0,1,1,2,1,2]

print("\nSingle Number:")
print(singleNumber([2, 2, 1])) # 1

print("\nMissing Number:")
print(missingNumber([3, 0, 1]))      # 2
print(missingNumberXOR([3, 0, 1]))   # 2

print("\nNumber Complement:")
print(findComplement(5))       # 2

print("\nReverse Bits:")
print(reverseBits(43261596))