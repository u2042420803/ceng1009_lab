# myList = [76, 92.3, "hello", True, 4, 76]
#
# print(myList)
# myList.append("apple")
# myList.append(76)
# print(myList)
#
# myList.insert(3, "cat")
# print(myList)
# myList.insert(0,99)
# print(myList)
#
# print(myList.index("hello"))
#
# print(myList.count(76))
#
# myList.remove(76)
# print(myList)
#
# myList.pop(myList.index(True))
# print(myList)

# def sum_of_squares(numbers):
#     sum = 0
#     for number in numbers:
#         sum += number ** 2
#     return sum
#
# my_list = [3,4,5]
# print(sum_of_squares(my_list))

# def sum_evens(num_list):
#     sum = 0
#     for num in num_list:
#         if num % 2 == 0:
#             sum += num
#     return sum
#
# print(sum_evens([1,2,3,4,5,6,7,8,9,10]))

# def count_five_letter(words):
#     counter = 0
#     for word in words:
#         if len(word) == 5:
#             counter += 1
#     return counter
#
# print(count_five_letter(["hello", "world",
#                          "world", "world", "world", "ali"]))


# def sum_until_even(num_list):
#     total = 0
#     for num in num_list:
#         if num % 2 == 0:
#             break
#         total += num
#     return total
#
# print(sum_until_even([1, 3, 3, 7, 5, 6, 7]))

# def count_until_sam(words):
#     count = 0
#     for word in words:
#         count += 1
#         if word == 'sam':
#             break
#     return count
#
# my_list = ["ali,", "ahmet",
#            "mehmet", "john", "sam", "süleyman"]
#
# print(count_until_sam(my_list))

# def replace(s, old, new):
#     pieces = s.split(old)
#     print(pieces)
#     print(new.join(pieces))
#     return new.join(pieces)
#
# def test(actual, expected):
#     if actual == expected:
#         print("PASSED")
#     else:
#         print("FAILED")
#
# test(replace('Mississippi', "i", "I"),
#      'MIssIssIppI')

# def find_max_val_in_list(num_list):
#     max_val = num_list[0]
#     for num in num_list:
#         if num > max_val:
#             max_val = num
#     return max_val
#
# my_list= [3,2,1,0,5,7,8,10,2]
# new_list = [-34, -48, -42, -1907, -2]
# print(find_max_val_in_list(my_list))
# print(find_max_val_in_list(new_list))

# def interleaveStrings(s1, s2):
#     """İki metni harf harf birleştirir."""
#     result = ""
#     for i in range(len(s1)):
#         result = result + s1[i] + s2[i]
#     return result
#
#
# print(interleaveStrings("ABC", "123"))
# print(interleaveStrings("CAT", "DOG"))


# def factorial(n):
#     """n! değerini döndürür."""
#     result = 1
#     for i in range(1, n + 1):
#         result = result * i
#     return result
#
#
# def isStrong(n):
#     """Strong Number ise True döndürür."""
#     total = 0
#     for digit in str(n):
#         total = total + factorial(int(digit))
#     return total == n
#
# print(isStrong(145))
# print(isStrong(123))
#
# n = int(input("Pozitif bir tam sayı giriniz: "))
#
# print(isStrong(n))

