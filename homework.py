# 1
# gen1 = (char.upper() for char in "hello world")
# print(list(gen1))

# 2
# text = "HeLlo wORID"
# upper_letters = [c for c in text if c.isupper()]
# lower_letters = [c for c in text if c.islower()]
# print("Katta harflar:", upper_letters)
# print("Kichik harflar:", lower_letters)

# 3
# gen3 = (n**3 for n in range(1, 21))
# print(list(gen3))

# 4
# gen4 = (n / 2 for n in range(1, 21) if n % 2 == 0)
# print(list(gen4))

# 5
# dict_gen5 = {n: n**2 for n in range(1, 11)}
# print(dict_gen5)

# 6
# text6 = "salom dunyo"
# dict_gen6 = {c: c.upper() for c in text6 if c.islower()}
# print(dict_gen6)

# ----------------------------------------------------------------------------------------------------------------------

from multiprocessing import Process, Queue

# 1
# def sum_numbers(numbers):
#     total = 0
#     i = 0
#     while i < len(numbers):
#         total += numbers[i]
#         i += 1
#     print(total)
#
# p1 = Process(target=sum_numbers, args=([1,2,3,4,5],))
# p2 = Process(target=sum_numbers, args=([6,7,8,9,10],))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()

# 2
# def rotate_list(lst):
#     rotated = lst[1:] + lst[:1]
#     print(rotated)
#
# p1 = Process(target=rotate_list, args=([1,2,3,4,5],))
# p2 = Process(target=rotate_list, args=([6,7,8,9,10],))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()

# 3
# def min_max(lst):
#     print((min(lst), max(lst)))
#
# p1 = Process(target=min_max, args=([1,2,3,4,5],))
# p2 = Process(target=min_max, args=([6,7,8,9,10],))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()

# 4
# def find_element(lst, element):
#     print(element in lst)
#
# p1 = Process(target=find_element, args=([1,2,3,4,5],3))
# p2 = Process(target=find_element, args=([6,7,8,9,10],7))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()

# 5
# def remove_duplicates(lst):
#     print(list(set(lst)))
#
# p1 = Process(target=remove_duplicates, args=([1,2,3,2,3],))
# p2 = Process(target=remove_duplicates, args=([6,7,8,7,8],))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()

# 6
# def reverse_words(words):
#     print([w[::-1] for w in words])
#
# p1 = Process(target=reverse_words, args=(["Hello", "Python"],))
# p2 = Process(target=reverse_words, args=(["World", "Programming"],))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()

# 7
# def find_longest_word(words):
#     print(max(words, key=len))
#
# p1 = Process(target=find_longest_word, args=(["Hello", "Python"],))
# p2 = Process(target=find_longest_word, args=(["World", "Programming"],))
#
# p1.start()
# p2.start()
#
# p1.join()
# p2.join()