# def combine_lists(list1, list2):
#     combined = list1 + list2
#     print(combined)
#
# a = [1, 2, 3]
# b = [4, 5, 6]
# combine_lists(a, b)

# def print_common_elements(list1, list2):
#     for element in list1:
#         if element in list2:
#             print(element)
#
# a = [1,2,3,4,5,6]
# b = [5,6,7,8,9,10]
# print_common_elements(a,b)

# def check_palindrome(lst):
#     reversed_lst = []
#     for i in lst:
#         reversed_lst.insert(0, i)
#     if lst == reversed_lst:
#         print("Palindrome")
#     else:
#         print("Not Palindrome")
#
# a = [1,2,3,2,1]
# check_palindrome(a)

# def second_largest(arr):
#     largest = max(arr)
#     second = None
#     for number in arr:
#         if number != largest:
#             if second is None or number > second:
#                 second = number
#     return second

# a = [10,3,8,10,2,8]
# print(second_largest(a))

# def filter_range(a_list):
#     result = []
#     for item in a_list:
#         if 10 <= item <= 50:
#             result.append(item)
#     return result
#
# a = [5,10,25,50,51,33,8]
# print(filter_range(a))

# def interleaveString(s1, s2):
#     result = ""
#     for i in range(len(s1)):
#         result += s1[i] + s2[i]
#     return result
#
# print(interleaveString("CAT", "DOG"))


# def factorial(n):
#     result = 1
#     for i in range(1, n+1):
#         result *= i
#     return result
#
# def isStrong(n):
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))

# passed = 0
# failed = 0
# total = 0
# count = 0
#
# score = int(input("Enter score: "))
# while score != -1:
#     if score >= 60:
#         passed = passed + 1
#     else:
#         failed = failed + 1
#     total = total + score
#     count = count + 1
#     score = int(input("Enter score: "))
#
#
# print("Passed: ", passed)
# print("Failed: ", failed)
# if count == 0:
#     print("No scores entered")
# else:
#     print("Average", total / count)

