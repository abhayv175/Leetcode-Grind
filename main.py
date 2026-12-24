




# import sys

# small = 42
# big = 10**5000

# print(small.bit_length(), sys.getsizeof(small) , id(small))
# print(big.bit_length(), sys.getsizeof(big), id(small))

# 1. length of the list 
# 2. elements of a list in single line

# # List: Ordered, changeable, allows duplicates
# fruits = ["apple", "banana", "apple"]
# fruits.append("cherry")

# for i in range(len(fruits)):
#     print(fruits.pop(0))
#     print(fruits)




# # Tuple: Ordered, unchangeable, allows duplicates
# coordinates = (10.0, 20.5)

# # Set: Unordered, unique items only
# unique_ids = {101, 102, 101}  # Evaluates to {101, 102}

# # Dictionary: Key-value pairs, unique keys
# user = {"name": "Aarav", "role": "Admin"}
# # print(user["role"])  # Output: Aarav






# find the factorial of n. (n is the parameter of the function)

# def factorial(n):
#     value_right_now = 1
#     for i in range(1, n + 1):
    
#         value_right_now *= i
#     return value_right_now
# print(factorial(int(input("Enter a number to find its factorial: ")))) 


# ==============================================================================
# 100 PYTHON LOGIC PROBLEMS (DSA PREREQUISITES — UP TO FUNCTIONS)
# ==============================================================================
# How to practice:
#   1. Comment out line 28 above so running main.py doesn't pause for input().
#   2. Read each problem's goal, examples, and edge cases carefully before coding.
#   3. Write a function under the problem, test it with `print(...)`, then check
#      edge cases (empty input, 0, negative numbers, duplicates, single element).
# ==============================================================================


# ==============================================================================
# SECTION 1: Variables, Operators & Conditionals (1 - 10)
# DSA skill: Boundary checks, integer division (//), modulo (%), clean branching.
# ==============================================================================



# 1. Swap Two Values Without a Third Variable
#    Write `swap_values(a, b)` that returns `(b, a)` without creating a temporary variable.
#    Why: Trains value manipulation and Python's tuple unpacking / arithmetic swaps.
#    Example: swap_values(5, 9) -> (9, 5) | swap_values(-3, 7) -> (7, -3)

# def swap_values(a,b):
#     return b, a
# print(swap_values(5,6))






# 2. Sign and Parity Classifier
#    Write `classify_number(n)` that returns one of:
#    "Zero", "Positive Even", "Positive Odd", "Negative Even", or "Negative Odd".
#    Why: Trains mutually exclusive `if / elif / else` ordering (check 0 first!).
#    Example: classify_number(0) -> "Zero" | classify_number(-4) -> "Negative Even"

# def classify_number(n):
#     if n == 0:
#         return "Zero"
#     if n>0:
#         return "Positive Even" if n % 2 ==0 else "Positive Odd"
#     if n<0:
#         if n % 2 == 0:
#             return "Negative Even"
#         else:
#             return "Negative Odd"

# print(classify_number(5))








# 3. Even or Odd Without Using %
#    Write `is_even(n)` returning True/False WITHOUT using the `%` operator.
#    Hint: Think about integer division `(n // 2) * 2 == n` or bitwise `(n & 1) == 0`.
#    Example: is_even(14) -> True | is_even(-7) -> False

# def is_even(n):
#     if (n//2) * 2 == n:
#         return "True"
#     return "false"
    

# print(is_even(int((input("enter a number: ")))))



# 4. Smallest and Largest of Three Numbers (No min/max)
#    Write `min_max_of_three(a, b, c)` returning `(smallest, largest)` using only comparisons.
#    Edge case: What if two or all three numbers are equal (e.g., 5, 5, 2)?
#    Example: min_max_of_three(12, 4, 9) -> (4, 12)


# def min_max_of_three(a,b,c):
#     smallest = a
#     if b < a:
#         smallest = b
#     if c < a:
#         smallest = c

#     largest = a
#     if b>a:
#         largest = b
#     if c>a:
#         largest = c
    
#     return smallest, largest

# print(
#     min_max_of_three( 
#     int(input("enter first number: ")), 
#     int(input("enter 2nd number: ")), 
#     int(input("enter 3rd number: "))))



# 5. Leap Year Checker
#    Write `is_leap_year(year)` returning True if `year` is a leap year, else False.
#    Rule: Divisible by 4, EXCEPT century years (divisible by 100) unless also divisible by 400.
#    Example: is_leap_year(2000) -> True | is_leap_year(1900) -> False | is_leap_year(2024) -> True

# def is_leap_year(year):
#     if year % 400 == 0:
#         return "true"
#     if year % 100 == 0:
#         return "false"
#     if year % 4 == 0:
#         return "True"
#     return "false"

# print(is_leap_year(int(input("enter the number: "))))



# 6. Triangle Validator and Classifier
#    Write `triangle_type(a, b, c)` that checks whether sides a, b, c can form a triangle
#    (all sides > 0 and sum of any two > third). Return "Invalid", "Equilateral",
#    "Isosceles", or "Scalene".
#    Example: triangle_type(1, 2, 3) -> "Invalid" | triangle_type(5, 5, 8) -> "Isosceles"




# def triangle_type(a, b, c):
#    if (a <= 0 or b <= 0 or c <=0 ) or ( a + b <= c or a + c <= b or b + c <= a ):
#       return "invalid"
#    if a == b == c:
#       return "Equilateral"
#    if a == b or b == c or c == a:
#       return "Isoceles"
#    return "Scalene"


 



# 7. Seconds to Hours, Minutes, Seconds
#    Write `format_duration(total_seconds)` returning a formatted string `"Xh Ym Zs"`.
#    Hint: Use `//` and `%` with 3600 and 60 (same math used in base conversion).
#    Example: format_duration(3665) -> "1h 1m 5s" | format_duration(45) -> "0h 0m 45s"


# def format_duration(total_seconds):
#     hours = total_seconds //3600
#     remaining = total_seconds % 3600
#     minutes = remaining // 60
#     seconds = remaining % 60
#     return f"{hours}h {minutes}m {seconds}s"

# print((format_duration(3665)))








# 8. Single Character Classifier (No Regex)
#    Write `classify_char(ch)` taking a 1-character string and returning
#    "Vowel", "Consonant", "Digit", or "Special". Handle uppercase and lowercase letters.
#    Example: classify_char('A') -> "Vowel" | classify_char('7') -> "Digit" | classify_char('#') -> "Special"

# def classify_char(ch: str) -> str:
#     if len(ch) != 1:
#         raise ValueError("Expected a single character")

#     if ch.isalpha() and ch.isascii():
#         if ch.lower() in {"a", "e", "i", "o", "u"}:
#             return "Vowel"
#         return "Consonant"

#     if ch.isdigit():
#         return "Digit"

#     return "Special"


# print(classify_char(input("enter character: ")))




# 9. Slab-Based Electricity Bill Calculator
#    Write `calc_bill(units)` where:
#      - First 100 units cost 5/unit
#      - Next 100 units (101..200) cost 7/unit
#      - Any units above 200 cost 10/unit
#    Guard against negative units (return 0 or raise/return None).
#    Example: calc_bill(250) -> 100*5 + 100*7 + 50*10 = 1700

# def calc_bill(units):
#     if units <= 0:
#         return 0
#     if units <= 100:
#         return units * 5 

    
#     if (units > 100) and (units <= 200):
#         slab2_units = units-100
#         return 500 + (slab2_units*7)
#     if units > 200:
#         slab3_units = units-200
#         return 500 + 700 + (slab3_units*10) 

# print(calc_bill(int(input("enter units: "))))






# 10. 2D Coordinate Location Finder
#     Write `locate_point(x, y)` returning "Origin", "X-axis", "Y-axis",
#     "Quadrant I", "Quadrant II", "Quadrant III", or "Quadrant IV".
#     Example: locate_point(0, 5) -> "Y-axis" | locate_point(-2, -3) -> "Quadrant III"

# def locate_point(x, y):
#     if x == 0 and y == 0:
#         return "Origin"
#     if y == 0:
#         return "X-axis"
#     if x == 0:
#         return "Y-axis"
#     if x > 0 and y > 0:
#         return "Quadrant I"
#     if x < 0 and y > 0:
#         return "Quadrant II"
#     if x < 0 and y < 0:
#         return "Quadrant III"
#     return "Quadrant IV"








# ==============================================================================
# SECTION 2: `while` Loops & Digit Manipulation (11 - 22)
# DSA skill: Extracting digits with % 10 and // 10, handling 0 and negatives.
# ==============================================================================

# 11. Count Digits Without Converting to String
#     Write `count_digits(n)` that counts how many digits integer `n` has using a loop.
#     Edge cases: `0` has 1 digit; negative numbers like `-456` have 3 digits.
#     Example: count_digits(0) -> 1 | count_digits(-9081) -> 4

# def count_digits(n):
#     if n == 0:
#         return 1
#     num = abs(n)
#     digits = 0

#     while num > 0:
#         num //= 10
#         digit +=1

#     return digits 


# 12. Sum and Product of Digits
#     Write `digit_sum_and_product(n)` returning `(sum_of_digits, product_of_digits)`
#     for a non-negative integer `n` without converting `n` to a string.
#     Edge case: For `n = 0`, return `(0, 0)`.
#     Example: digit_sum_and_product(234) -> (9, 24)

# def digit_sum_and_product(n):
#     if n < 0:
#         raise ValueError("NEGATIVE MT DAAL GANDU")
#     if n == 0:
#         return (0,0)

#     total_sum = 0
#     total_product = 1

#     while n > 0:
#         total_sum = total_sum + (n % 10)
#         total_product = total_product * (n % 10)
#         n = n // 10
#     return total_sum, total_product
        
# print(digit_sum_and_product(234))






# 13. Smallest and Largest Digit in an Integer
#     Write `min_max_digit(n)` returning `(min_digit, max_digit)` of integer `n`.
#     Hint: Take `abs(n)` first, handle `n == 0` -> `(0, 0)`, and peel digits with `% 10`.
#     Example: min_max_digit(58291) -> (1, 9) | min_max_digit(777) -> (7, 7)

# def min_max_digit(n):
#     num = abs(n)
#     if num == 0:
#         return (0, 0)

#     min_digit = 9
#     max_digit = 0

#     while num > 0:
#         digit = num % 10
#         if digit < min_digit:
#             min_digit = digit
#         if digit > max_digit:
#             max_digit = digit
#         num //= 10

#     return (min_digit, max_digit)


# print(min_max_digit(58291))  



# 14. Reverse an Integer Mathematically (No Strings)
#     Write `reverse_int(n)` that reverses the digits of `n` using math (`res = res * 10 + d`).
#     Preserve the sign for negative integers; trailing zeros naturally drop.
#     Example: reverse_int(1234) -> 4321 | reverse_int(1200) -> 21 | reverse_int(-405) -> -504



# def reverse_int(n):
#     sign = -1 if n < 0 else 1
#     num = abs(n)
#     res = 0

#     while num > 0:
#         digit = num % 10
#         res = res * 10 + digit
#         num //= 10

#     return sign * res


# print(reverse_int(1234))  # 4321





# 15. Palindrome Number Check (No Strings)
#     Write `is_palindrome_number(n)` returning True if `n` reads the same forward and backward.
#     Rule: Negative numbers are NOT palindromes (`-121` reversed is `121-`).
#     Example: is_palindrome_number(1221) -> True | is_palindrome_number(10) -> False


# def is_palindrome_number(n):
#     if n < 0:
#         return False

#     original = n
#     res = 0
#     while n > 0:
#         digit = n % 10
#         res = res * 10 + digit
#         n //= 10

#     return res == original

# print(is_palindrome_number(1221))

    

# 16. Armstrong (Narcissistic) Number Check
#     Write `is_armstrong(n)` returning True if the sum of each digit raised to the power
#     of total digits equals `n`.
#     Example: 153 -> 1^3 + 5^3 + 3^3 = 153 (True) | 9474 -> 9^4 + 4^4 + 7^4 + 4^4 = 9474 (True)

def is_armstrong(n):
    if n < 0:
        return False
    if n == 0:
        return True

    
    num = n
    total_sum = 0
    total_digits = 0
    while num > 0:
        total_digits +=1
        num //= 10

    
    num = n
    while num > 0:
        total_sum = total_sum + (num%10)**total_digits
        num//= 10
    return n == total_sum


 




# 17. Strong Number Check (Using a Factorial Helper)
#     Write a helper `fact(d)` and use it inside `is_strong(n)`: a number is Strong
#     if the sum of factorials of its digits equals `n`. (Note: 0! = 1)
#     Example: 145 -> 1! + 4! + 5! = 1 + 24 + 120 = 145 (True) | 123 -> False

# 18. Count Occurrences of Digit `d` in Integer `n`
#     Write `count_digit_freq(n, d)` returning how many times digit `d` (0..9) appears in `n`.
#     Edge case: `count_digit_freq(0, 0)` should return `1`!
#     Example: count_digit_freq(100205, 0) -> 3

# 19. Digital Root (Repeated Digit Sum)
#     Write `digital_root(n)` that repeatedly sums the digits of `n` until a single digit remains.
#     Use a nested `while` loop (outer loop while `n >= 10`, inner loop sums digits).
#     Example: 9875 -> 9+8+7+5=29 -> 2+9=11 -> 1+1=2 -> returns 2

# 20. Power a^b Without ** or pow()
#     Write `power(a, b)` for integer exponent `b >= 0` using a loop.
#     Edge cases: `b == 0` always returns `1` (even when `a == 0` here); handle negative `a`.
#     Example: power(2, 5) -> 32 | power(-3, 3) -> -27 | power(7, 0) -> 1

# 21. Multiply Two Integers Using Only Addition/Subtraction
#     Write `multiply(a, b)` WITHOUT using `*`. Handle 0 and negative numbers properly.
#     Hint: Multiply `abs(a)` and `abs(b)` via loop, then apply the sign at the end.
#     Example: multiply(4, -3) -> -12 | multiply(-5, -2) -> 10

# 22. Manual Integer Division & Remainder (No // or %)
#     Write `div_mod(a, b)` for `a >= 0, b > 0` returning `(quotient, remainder)` using subtraction.
#     Why: Builds the core intuition behind quotient-remainder loops.
#     Example: div_mod(17, 5) -> (3, 2) | div_mod(4, 9) -> (0, 4)


# ==============================================================================
# SECTION 3: `for` Loops, Divisors, Primes & Number Theory Basics (23 - 34)
# DSA skill: Loop bounds, sqrt(n) optimization, helper reuse, Euclid's GCD.
# ==============================================================================

# 23. Find All Divisors of `n` in Ascending Order
#     Write `get_divisors(n)` returning a sorted list of all positive divisors of `n`.
#     Challenge: First do it with `range(1, n + 1)`, then optimize to loop only up to `sqrt(n)`.
#     Example: get_divisors(12) -> [1, 2, 3, 4, 6, 12]

# 24. Perfect Number Checker
#     Write `is_perfect(n)` returning True if the sum of all proper divisors (< n) equals `n`.
#     Edge case: Numbers `<= 1` are not perfect.
#     Example: 6 -> 1 + 2 + 3 = 6 (True) | 28 -> True | 12 -> False

# 25. Prime Number Checker (`is_prime`)
#     Write `is_prime(n)` returning True if `n` is prime, else False.
#     Optimization: Check `n <= 1` -> False, then test divisors `i` only while `i * i <= n`.
#     Example: is_prime(1) -> False | is_prime(2) -> True | is_prime(29) -> True

# 26. All Primes in a Range [start, end]
#     Write `primes_in_range(start, end)` calling your `is_prime(x)` helper inside a loop.
#     Why: Demonstrates breaking a loop task into a clean reusable helper function.
#     Example: primes_in_range(10, 25) -> [11, 13, 17, 19, 23]

# 27. Next Prime After `n`
#     Write `next_prime(n)` that finds and returns the smallest prime strictly greater than `n`.
#     Hint: Start at `candidate = n + 1` and loop until `is_prime(candidate)` is True.
#     Example: next_prime(14) -> 17 | next_prime(1) -> 2

# 28. Prime Factorization List
#     Write `prime_factors(n)` returning the prime factors of `n > 1` in non-decreasing order.
#     Hint: Divide out `2` while even, then test odd divisors `d = 3, 5, ...` while `d * d <= n`.
#     Example: prime_factors(60) -> [2, 2, 3, 5] | prime_factors(13) -> [13]

# 29. Greatest Common Divisor (GCD / HCF) via Euclid's Algorithm
#     Write `gcd(a, b)` using Euclid's method (`while b != 0: a, b = b, a % b`).
#     Edge cases: Handle `abs(a)`, `abs(b)` and cases where one input is `0` (`gcd(0, 7) -> 7`).
#     Example: gcd(48, 18) -> 6 | gcd(17, 5) -> 1

# 30. Least Common Multiple (LCM) Using GCD
#     Write `lcm(a, b)` reusing `gcd(a, b)` via `(abs(a * b)) // gcd(a, b)`.
#     Edge case: If `a == 0` or `b == 0`, return `0` (avoid dividing by zero!).
#     Example: lcm(12, 18) -> 36 | lcm(0, 5) -> 0

# 31. Co-Prime Checker
#     Write `are_coprime(a, b)` returning True if `a` and `b` share no common factor > 1.
#     Hint: Two numbers are co-prime when `gcd(a, b) == 1`.
#     Example: are_coprime(8, 15) -> True | are_coprime(12, 18) -> False

# 32. First `n` Fibonacci Numbers
#     Write `fibonacci_list(n)` returning a list of the first `n` Fibonacci numbers starting [0, 1, ...].
#     Edge cases: `n <= 0` -> `[]`, `n == 1` -> `[0]`, `n == 2` -> `[0, 1]`.
#     Example: fibonacci_list(7) -> [0, 1, 1, 2, 3, 5, 8]

# 33. Alternating Series & Harmonic Series
#     Write two functions:
#       - `alternating_sum(n)`: returns `1 - 2 + 3 - 4 + ... +/- n` (loop first, then notice the O(1) pattern!).
#       - `harmonic_sum(n)`: returns `1 + 1/2 + 1/3 + ... + 1/n` rounded to 4 decimals.
#     Example: alternating_sum(5) -> 3 | harmonic_sum(3) -> 1.8333

# 34. Decimal <-> Binary Conversion Manually
#     Write `to_binary(n)` (returns binary string like `"1011"`) and `to_decimal(bin_str)` (returns int)
#     WITHOUT using `bin()` or `int(s, 2)`.
#     Hint: Repeatedly record `n % 2` and `n //= 2`; reverse the bits at the end.
#     Example: to_binary(13) -> "1101" | to_decimal("1101") -> 13 | to_binary(0) -> "0"


# ==============================================================================
# SECTION 4: Nested Loops & Index-Boundary Patterns (35 - 44)
# DSA skill: Controlling row (i) vs column (j) indices and boundary conditions.
# ==============================================================================

# 35. Right-Angled Star Triangle
#     Write `print_right_triangle(n)` printing `n` rows where row `i` (1..n) has `i` stars.
#     Example (n=4):
#     *
#     **
#     ***
#     ****

# 36. Inverted Right-Angled Star Triangle
#     Write `print_inverted_triangle(n)` printing `n` rows where row 1 has `n` stars down to 1 star.
#     Hint: Notice how `stars = n - row` (for 0-based `row`) relates row index to column count.

# 37. Centered Star Pyramid
#     Write `print_pyramid(n)` printing `n` centered rows of `*`.
#     Hint: On 1-based row `i`, print `(n - i)` spaces followed by `(2 * i - 1)` stars.
#     Example (n=3):
#       *
#      ***
#     *****

# 38. Hollow Rectangle of Stars
#     Write `print_hollow_box(rows, cols)` printing `*` ONLY on the outer border and `' '` inside.
#     Hint: Print `'*'` when `r == 0 or r == rows - 1 or c == 0 or c == cols - 1`, else `' '`.
#     Why: Exact same boundary check appears in DSA grid traversal problems!

# 39. Solid Star Diamond
#     Write `print_diamond(n)` where the upper pyramid has `n` rows and the lower inverted
#     pyramid mirrors the remaining `n - 1` rows.
#     Example (n=3): 1, 3, 5, 3, 1 stars centered.

# 40. Hollow Star Diamond
#     Write `print_hollow_diamond(n)` printing only the outline `*` of a diamond of half-height `n`.
#     Hint: Track outer spaces before the first `*` and inner spaces between the two `*`s.

# 41. Floyd's Number Triangle
#     Write `print_floyds_triangle(n)` printing consecutive integers starting from 1 across `n` rows.
#     Example (n=4):
#     1
#     2 3
#     4 5 6
#     7 8 9 10

# 42. Palindromic Number Pyramid
#     Write `print_number_palindrome(n)` where row `i` counts down or up symmetrically around `1` or `i`.
#     Example (n=4):
#        1
#       121
#      12321
#     1234321

# 43. Checkerboard Grid Pattern (n x n)
#     Write `print_checkerboard(n)` alternating `'X'` and `'O'` so no two horizontal or vertical neighbors match.
#     Hint: Check `(row + col) % 2 == 0` — classic 2D parity trick used in chess/grid DSA problems.
#     Example (n=3):
#     X O X
#     O X O
#     X O X

# 44. Multiplication Table Grid (n x n)
#     Write `print_mult_grid(n)` printing an `n x n` table where cell `(r, c)` is `r * c` aligned cleanly.
#     Hint: Use f-strings like `f"{val:4}"` inside a nested loop over `r` in `1..n` and `c` in `1..n`.


# ==============================================================================
# SECTION 5: List Fundamentals & Single-Pass Logic (45 - 56)
# DSA skill: Linear scans, tracking running state, prefix sums, avoiding off-by-one errors.
# ==============================================================================

# 45. Manual Length, Sum, and Average (No len/sum)
#     Write `list_stats(nums)` returning `(count, total, avg)` using a loop without `len()` or `sum()`.
#     Edge case: If `nums` is empty `[]`, return `(0, 0, 0)` instead of dividing by zero.
#     Example: list_stats([10, 20, 30]) -> (3, 60, 20.0)

# 46. Minimum and Maximum in a Single Pass (No min/max)
#     Write `find_min_max(nums)` returning `(minimum, maximum)` in one loop.
#     Edge case: Never initialize `best = 0` (fails on all-negative lists like `[-5, -2, -9]`)!
#     Initialize using `nums[0]`, and return `None` if `nums` is empty.

# 47. Linear Search: First and Last Occurrence
#     Write `first_and_last(nums, target)` returning `(first_idx, last_idx)` of `target` in `nums`,
#     or `(-1, -1)` if `target` is absent.
#     Example: first_and_last([4, 2, 7, 2, 9], 2) -> (1, 3) | first_and_last([1, 3], 5) -> (-1, -1)

# 48. Count Elements Strictly Greater Than the Average
#     Write `count_above_average(nums)` returning how many numbers in `nums` exceed the list average.
#     Edge case: Empty list `[]` -> `0`.
#     Example: count_above_average([2, 4, 6, 8]) -> 2 (avg is 5.0; 6 and 8 are above)

# 49. Check If List Is Sorted (Non-Decreasing)
#     Write `is_sorted(nums)` returning True if `nums[i] <= nums[i + 1]` for every adjacent pair.
#     Edge cases: Empty `[]` and single-element `[42]` lists are considered sorted (`True`).
#     Example: is_sorted([1, 2, 2, 5]) -> True | is_sorted([1, 3, 2]) -> False

# 50. Second Largest Distinct Element in One Pass
#     Write `second_largest(nums)` returning the second largest UNIQUE value in `nums`,
#     or `None` if fewer than 2 distinct values exist.
#     Edge case: `[5, 5, 3]` -> `3` (NOT `5`); `[5, 5]` -> `None`; `[-10, -2, -5]` -> `-5`.

# 51. Split List into Negatives, Zeros, and Positives (Keep Order)
#     Write `split_by_sign(nums)` returning three lists `(negatives, zeros, positives)`.
#     Example: split_by_sign([3, -1, 0, -4, 2, 0]) -> ([-1, -4], [0, 0], [3, 2])

# 52. Build a Running Sum (Prefix Sum) List
#     Write `prefix_sums(nums)` returning a new list where index `i` holds the sum of `nums[0..i]`.
#     Why: Prefix sum is one of the highest-leverage DSA array techniques!
#     Example: prefix_sums([2, 5, 1, 4]) -> [2, 7, 8, 12]

# 53. Answer Range Sum Query [L, R] Using Prefix Sums
#     Write `range_sum(nums, left, right)` that builds a prefix sum list (or takes one)
#     and computes the sum from index `left` to `right` (inclusive) without looping from `left` to `right`.
#     Hint: If `left == 0`, answer is `prefix[right]`; else `prefix[right] - prefix[left - 1]`.
#     Example: range_sum([2, 5, 1, 4], 1, 3) -> 5 + 1 + 4 = 10

# 54. Find All "Leaders" in a List
#     An element is a Leader if it is strictly greater than ALL elements to its right
#     (the last element is always a leader). Write `find_leaders(nums)` scanning right-to-left!
#     Example: find_leaders([16, 17, 4, 3, 5, 2]) -> [17, 5, 2]

# 55. Find the Single Missing Number in 0..n
#     Given a list `nums` of length `n` containing `n` distinct numbers taken from `0, 1, ..., n`,
#     write `missing_number(nums)` to find the missing one in one pass.
#     Hint: Compare expected sum `n * (n + 1) // 2` with actual sum of `nums`.
#     Example: missing_number([3, 0, 1]) -> 2 (n=3, numbers from 0..3)

# 56. Find Equilibrium (Pivot) Index
#     Write `pivot_index(nums)` returning the first index `i` where the sum of elements strictly
#     to its left equals the sum of elements strictly to its right (or `-1` if none exists).
#     Hint: Track `left_sum` as you iterate and notice `right_sum = total_sum - left_sum - nums[i]`.
#     Example: pivot_index([1, 7, 3, 6, 5, 6]) -> 3 (left sum 1+7+3=11, right sum 5+6=11)


# ==============================================================================
# SECTION 6: Two-Index, In-Place List & Subarray Logic (57 - 70)
# DSA skill: Two pointers (left/right, slow/fast), sliding window, in-place mutation.
# ==============================================================================

# 57. Reverse a List In-Place (Two Pointers)
#     Write `reverse_in_place(nums)` that mutates `nums` directly using `left` and `right` indices
#     and swaps until `left >= right` (do NOT use `nums.reverse()` or `nums[::-1]`).
#     Example: a = [1, 2, 3, 4]; reverse_in_place(a) -> a becomes [4, 3, 2, 1]

# 58. Check If a List Is a Palindrome (Two Pointers)
#     Write `is_list_palindrome(nums)` comparing `nums[left]` and `nums[right]` moving inward.
#     Example: is_list_palindrome([1, 2, 3, 2, 1]) -> True | is_list_palindrome([1, 2, 3]) -> False

# 59. Remove Duplicates Preserving Original Order
#     Write `unique_ordered(nums)` returning a new list with duplicates removed in first-seen order.
#     Constraint: Do NOT do `list(set(nums))` because sets do not preserve order.
#     Example: unique_ordered([3, 1, 3, 2, 1, 4]) -> [3, 1, 2, 4]

# 60. Deduplicate an Already-Sorted List In-Place (Slow/Fast Index)
#     Given sorted `nums`, write `dedupe_sorted(nums)` that moves unique values to the front
#     of `nums` using a `write` index and returns the new count `k` of unique elements.
#     Why: Classic DSA slow-fast two-pointer pattern!
#     Example: nums = [1, 1, 2, 2, 2, 3] -> returns 3, and nums[:3] == [1, 2, 3]

# 61. Move All Zeros to the End In-Place (Preserve Non-Zero Order)
#     Write `move_zeros(nums)` modifying `nums` in-place so all non-zero numbers stay in order
#     at the front and all `0`s move to the back.
#     Hint: Keep a `write` pointer for the next non-zero slot and swap whenever `nums[read] != 0`.
#     Example: [0, 1, 0, 3, 12] -> [1, 3, 12, 0, 0]

# 62. Rotate a List Right by `k` Steps
#     Write `rotate_right(nums, k)` returning (or mutating) `nums` rotated right by `k` positions.
#     Edge cases: Empty list, `k == 0`, and `k > len(nums)` (use `k = k % len(nums)`).
#     Bonus: Try doing it in-place by reversing the whole list, first `k`, then remaining `n - k`!
#     Example: rotate_right([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]

# 63. Merge Two Sorted Lists Without sort()
#     Write `merge_sorted(a, b)` given two ascending sorted lists `a` and `b`, returning one sorted list.
#     Hint: Maintain index `i` for `a` and `j` for `b`, appending whichever element is smaller,
#     then append any leftover tail from `a` or `b`.
#     Example: merge_sorted([1, 4, 7], [2, 3, 7, 9]) -> [1, 2, 3, 4, 7, 7, 9]

# 64. Intersection and Union of Two Lists (Unique Elements)
#     Write `list_intersection(a, b)` and `list_union(a, b)` returning unique elements
#     without using set operators `&` or `|` (preserve first-seen order).
#     Example: a = [1, 2, 2, 3], b = [2, 3, 4] -> intersection: [2, 3], union: [1, 2, 3, 4]

# 65. Three-Way Partition Around a Pivot `x`
#     Write `partition_pivot(nums, x)` returning a list with all elements `< x` first,
#     followed by all elements `== x`, followed by all elements `> x`.
#     Example: partition_pivot([9, 3, 5, 2, 5, 8, 1], 5) -> [3, 2, 1, 5, 5, 9, 8]

# 66. Pair Sum on a Sorted List (Two Pointers)
#     Given a SORTED list `nums` and `target`, write `has_pair_sum_sorted(nums, target)`
#     returning True if two distinct indices add up to `target`.
#     Hint: Start `left = 0, right = len(nums) - 1`; if sum < target move `left += 1`, else `right -= 1`.
#     Example: has_pair_sum_sorted([1, 2, 4, 6, 10], 8) -> True (2 + 6)

# 67. Find All Unique Pairs Summing to `target` (Loop Practice)
#     Write `all_pairs_with_sum(nums, target)` returning pairs `(nums[i], nums[j])` with `i < j`
#     whose sum equals `target`. Avoid duplicate value pairs like `(2, 4)` twice.
#     Example: all_pairs_with_sum([1, 2, 3, 4, 3], 6) -> [(2, 4), (3, 3)]

# 68. Maximum Sum of Any Subarray of Size `k` (Fixed Sliding Window)
#     Write `max_window_sum(nums, k)` returning the largest sum of `k` consecutive elements.
#     Hint: Compute the first `k` sum, then slide by `+ nums[i] - nums[i - k]` instead of re-summing!
#     Edge case: Return `None` if `k <= 0` or `k > len(nums)`.
#     Example: max_window_sum([2, 1, 5, 1, 3, 2], 3) -> 9 (subarray [5, 1, 3])

# 69. Longest Strictly Increasing Contiguous Subarray
#     Write `longest_increasing_run(nums)` returning the length of the longest contiguous run
#     where each element is strictly greater than the previous one.
#     Example: longest_increasing_run([1, 3, 5, 4, 7, 8, 9, 2]) -> 4 (run [4, 7, 8, 9])

# 70. Maximum Contiguous Subarray Sum
#     Write `max_subarray_sum(nums)` returning the largest sum of any non-empty contiguous subarray.
#     Step 1: Solve with nested loops checking all `(start, end)` pairs.
#     Step 2: Optimize to a single loop keeping `curr_sum = max(x, curr_sum + x)`!
#     Example: max_subarray_sum([-2, 1, -3, 4, -1, 2, 1, -5, 4]) -> 6 ([4, -1, 2, 1])


# ==============================================================================
# SECTION 7: Strings & Character Logic (71 - 82)
# DSA skill: String traversal, character math, building strings cleanly, two-pointer strings.
# ==============================================================================

# 71. Reverse a String Manually
#     Write `reverse_str(s)` without using slicing `s[::-1]` or `reversed()`.
#     Hint: Collect characters from back to front into a list, then `"".join(chars)`.
#     Example: reverse_str("python") -> "nohtyp"

# 72. Clean Palindrome String Checker
#     Write `is_clean_palindrome(s)` ignoring case, spaces, and punctuation (keep only letters/digits).
#     Hint: Use `.isalnum()` and `.lower()`, then check with two pointers `left` and `right`.
#     Example: is_clean_palindrome("A man, a plan, a canal: Panama") -> True

# 73. Count Vowels, Consonants, Digits, and Spaces
#     Write `analyze_text(s)` returning a tuple `(vowels, consonants, digits, spaces)`.
#     Note: Ignore punctuation when counting consonants; treat both upper & lower vowels.
#     Example: analyze_text("Hi 2026!") -> (1, 1, 4, 1)

# 74. Remove a Target Character Manually (No .replace)
#     Write `remove_char(s, ch)` returning a new string with every occurrence of `ch` removed.
#     Why: Practises string immutability — building a new result character by character.
#     Example: remove_char("banana", "a") -> "bnn"

# 75. Manual Case Toggle Using ASCII (ord / chr)
#     Write `toggle_case(s)` turning `'a'..'z'` into `'A'..'Z'` and vice versa WITHOUT `.swapcase()`.
#     Leave spaces, digits, and punctuation unchanged.
#     Hint: Check `'a' <= ch <= 'z'` or `'A' <= ch <= 'Z'` and shift by `32` with `ord`/`chr`.
#     Example: toggle_case("PyThon 3!") -> "pYtHON 3!"

# 76. Manual Word Split & Longest Word Finder
#     Write `longest_word(sentence)` WITHOUT using `.split()`. Walk character by character,
#     track the current word, ignore extra spaces/punctuation, and return the longest word.
#     Example: longest_word("  I   love   algorithms! ") -> "algorithms"

# 77. Reverse Word Order in a Sentence
#     Write `reverse_words(sentence)` reversing the order of words while collapsing multiple spaces
#     into single spaces and stripping leading/trailing spaces.
#     Example: reverse_words("  hello   world  python ") -> "python world hello"

# 78. Run-Length String Compression
#     Write `compress_string(s)` replacing consecutive repeating characters with `<char><count>`.
#     Edge case: Empty string `""` -> `""`.
#     Example: compress_string("aaabbc") -> "a3b2c1" | compress_string("abcd") -> "a1b1c1d1"

# 79. Index of First Non-Repeating Character
#     Write `first_unique_char(s)` returning the index of the first character appearing only once,
#     or `-1` if every character repeats (or string is empty).
#     Hint: Pass 1 counts every character; Pass 2 finds the first index whose count == 1.
#     Example: first_unique_char("leetcode") -> 0 ('l') | first_unique_char("aabb") -> -1

# 80. Anagram Checker (Without sorted())
#     Write `are_anagrams(s1, s2)` returning True if `s1` and `s2` contain the exact same
#     characters with the same counts (ignore spaces and case if desired, or exact match).
#     Hint: Early check `len(s1) != len(s2)` -> False, then count chars!
#     Example: are_anagrams("listen", "silent") -> True | are_anagrams("rat", "car") -> False

# 81. Check If One String Is a Rotation of Another
#     Write `is_rotation(s1, s2)` returning True if `s2` can be formed by shifting `s1` cyclically.
#     Hint: First verify `len(s1) == len(s2)`. Notice every rotation of `s1` lives inside `s1 + s1`!
#     Example: is_rotation("waterbottle", "erbottlewat") -> True | is_rotation("ab", "aba") -> False

# 82. Longest Common Prefix
#     Write `longest_common_prefix(words)` returning the longest prefix shared by ALL strings in `words`.
#     Edge case: Empty list `[]` -> `""`. Compare column by column up to the shortest word length.
#     Example: longest_common_prefix(["flower", "flow", "flight"]) -> "fl"


# ==============================================================================
# SECTION 8: Tuples, Sets & Dictionaries — Lookup Logic (83 - 90)
# DSA skill: O(1) membership & frequency mapping (foundation for hashing in DSA).
# ==============================================================================

# 83. Frequency Dictionary From Scratch
#     Write `count_frequencies(items)` returning `{item: count}` without importing `Counter`.
#     Hint: Use `counts[x] = counts.get(x, 0) + 1`.
#     Example: count_frequencies(["a", "b", "a", "c", "a"]) -> {"a": 3, "b": 1, "c": 1}

# 84. Most Frequent Element and All Duplicate Elements
#     Write `duplicates_and_mode(nums)` using a frequency dictionary to return:
#     `(duplicates_list, most_frequent_element)`.
#     Example: duplicates_and_mode([1, 3, 2, 3, 4, 1, 3]) -> ([1, 3], 3)

# 85. Group Words by Length
#     Write `group_by_length(words)` returning `{length: [words_of_that_length]}`.
#     Example: group_by_length(["hi", "cat", "go", "tree"]) -> {2: ["hi", "go"], 3: ["cat"], 4: ["tree"]}

# 86. Invert a Dictionary Safely (Without Losing Duplicate Values)
#     Write `invert_dict(d)` transforming `{k: v}` into `{v: [all keys with value v]}`.
#     Why: Plain `{v: k for k, v in d.items()}` silently drops colliding keys!
#     Example: invert_dict({"a": 1, "b": 2, "c": 1}) -> {1: ["a", "c"], 2: ["b"]}

# 87. Two Sum Using a Lookup Dictionary
#     Write `two_sum(nums, target)` returning `[i, j]` (indices of two numbers adding to `target`)
#     in a single pass using `seen = {}` mapping `value -> index`. Return `None` if no pair exists.
#     Hint: For each `(i, x)`, check if `target - x` is already in `seen` BEFORE storing `seen[x] = i`.
#     Example: two_sum([2, 7, 11, 15], 9) -> [0, 1]

# 88. First Repeating Element Using a Set
#     Write `first_duplicate(nums)` returning the first number that appears a second time
#     as you scan left to right (or `None` if all elements are unique).
#     Hint: Maintain a `seen = set()` and check `if x in seen: return x`.
#     Example: first_duplicate([4, 2, 7, 2, 4]) -> 2 (even though 4 appeared earlier, 2 repeats first!)

# 89. Count Distinct Elements Manually (Then Verify With Set)
#     Write `count_distinct(nums)` using only a loop + helper check (or list of seen items),
#     and compare its answer with `len(set(nums))`.
#     Example: count_distinct([5, 1, 5, 2, 1, 9]) -> 4

# 90. Find Top and Bottom Scorer From a List of Tuples (No max/min key)
#     Given `records` like `[("Asha", 85), ("Rohan", 92), ("Meera", 78)]`,
#     write `top_and_bottom(records)` using tuple unpacking `for name, score in records:`
#     to return `(top_name, bottom_name)`. Return `None` if `records` is empty.


# ==============================================================================
# SECTION 9: Mastering Functions, Scope & DSA Thinking (91 - 100)
# DSA skill: return vs print, helper decomposition, mutability safety, binary search.
# ==============================================================================

# 91. Function Composition: Combinations nCr
#     Write `fact(n)` that RETURNS `n!`, then write `nCr(n, r)` that calls `fact` to compute
#     `n! // (r! * (n - r)!)`.
#     Edge cases: If `r < 0` or `r > n`, return `0`. Note why `fact` MUST `return`, not `print`!
#     Example: nCr(5, 2) -> 10 | nCr(5, 0) -> 1

# 92. Default & Keyword Parameters: Flexible Range Filter
#     Write `filter_range(nums, low=0, high=None, inclusive=True)`:
#       - Keep values `>= low` (or `> low` if `inclusive=False`)
#       - If `high is not None`, also enforce `<= high` (or `< high` if `inclusive=False`)
#     Example: filter_range([-2, 0, 3, 5, 8], low=0, high=5) -> [0, 3, 5]

# 93. Returning Multiple Values & Empty-Input Guard
#     Write `summary(nums)` that checks `if not nums: return None` at the top (early return!),
#     and otherwise returns `(count, total, avg, minimum, maximum)` using helper logic.
#     Why: Early returns keep DSA functions flat and bug-free on empty inputs.

# 94. Pure Function vs In-Place Mutation (Avoid List Aliasing Bugs)
#     Write `append_square_copy(nums, x)` that returns a NEW list with `x*x` appended
#     WITHOUT changing the caller's original `nums` list.
#     Test: `orig = [1, 2]; res = append_square_copy(orig, 3)` -> `orig` must STILL be `[1, 2]`!

# 95. Safe Input / Bounds Helper Functions
#     Write `safe_get(items, index, default=None)` returning `items[index]` if `index` is valid
#     (supporting both positive indices `0..len-1` and negative indices `-len..-1`), else `default`.
#     Why: Prevents `IndexError` crashes when checking neighbors `i - 1` or `i + 1` in loops!

# 96. Helper-Function Pipeline: Password Strength Validator
#     Break password validation into 4 small boolean helpers:
#       `has_upper(s)`, `has_lower(s)`, `has_digit(s)`, `has_special(s)`
#     Then write `is_strong_password(pwd)` requiring `len(pwd) >= 8` and all 4 helpers True.
#     Why: Mirrors how complex DSA checks are split into readable helper functions.

# 97. Helper-Function Pipeline: Caesar Cipher Encrypt & Decrypt
#     Write `shift_char(ch, k)` that shifts a single letter by `k` (wrapping `z -> a`, `Z -> A`)
#     using `% 26` wrap-around math, leaving non-letters unchanged.
#     Then write `caesar_encrypt(text, k)` and `caesar_decrypt(text, k)` using `shift_char`.
#     Example: caesar_encrypt("Abc-Z!", 2) -> "Cde-B!" | caesar_decrypt("Cde-B!", 2) -> "Abc-Z!"

# 98. Iterative Binary Search (Your First Classic DSA Function!)
#     Given a SORTED list `nums` and `target`, write `binary_search(nums, target)` using
#     `low = 0`, `high = len(nums) - 1`, and `mid = (low + high) // 2` inside a `while low <= high` loop.
#     Return the index if found, or `-1` if not found.
#     Example: binary_search([2, 5, 8, 12, 16, 23, 38], 16) -> 4 | binary_search([2, 5, 8], 7) -> -1

# 99. Modular Menu-Driven Calculator Using Functions
#     Write separate functions `add(a, b)`, `sub(a, b)`, `mul(a, b)`, `div(a, b)` (handle `/ 0`),
#     and a `run_calculator()` function that reads user choice in a `while` loop until `"quit"`.
#     Why: Practices separating pure computation functions from user I/O.

# 100. Bridge to What Comes Next (Optional Bonus After Functions): Simple Recursion
#      Once comfortable with functions calling functions, try a function calling ITSELF with
#      a base case (`if n == 0: return ...`) + smaller step:
#        - `rec_factorial(n)`
#        - `rec_sum_to_n(n)` (sum `1 + 2 + ... + n`)
#        - `rec_digit_sum(n)` (sum digits using `n % 10 + rec_digit_sum(n // 10)`)
#      Dry-run each on paper for `n = 4` (or `n = 123`) to see how the call stack returns!
