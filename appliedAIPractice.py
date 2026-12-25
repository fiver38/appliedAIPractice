## Practice Python Functions
print()
print("*********************")
print("    Practice Start!")
print("*********************")
print()

""" Find the minimum
Write a function
Write a function find_min(nums) that returns the smallest number in a list. Try to use a loop, not the built-in min() function.
Example: find_min([5, 1, 9, 2]) returns 1. You can assume the list always has at least one number.
Challenge (not checked): What should happen if the list is empty? How could your function handle that? """
def find_min(nums):
    min = nums[0]
    if len(nums) > 0:
        for n in nums:
            if n < min:
                min = n
    else:
        min = None
    return min
print("find_min([5, 1, 9, 2]) returns:", find_min([5, 1, 9, 2]))


""" Remove duplicates
Write a function
Write a function remove_duplicates(items) that returns a new list with the duplicates removed. A duplicate is an extra copy of a value. Keep only the first copy of each value, and keep the items in their original order.
Example: remove_duplicates([3, 1, 3, 2, 1]) returns [3, 1, 2].
If the list is empty, return an empty list. Do not change the list that was passed in. Try to solve it without set(), so you practice loops and if checks.
"""
def remove_duplicates(items):
    if len(items) == 0:
        return []
    else:   
        new_list = []
        for item in items:
            if item not in new_list:
                new_list.append(item)
    return new_list
print("remove_duplicates([3, 1, 3, 2, 1]) returns:", remove_duplicates([3, 1, 3, 2, 1]))


def remove_duplicates_with_set(items):
    return list(set(items))
print("remove_duplicates_with_set([3, 1, 3, 2, 1]) returns:", remove_duplicates_with_set([3, 1, 3, 2, 1]))


def function_test():
    nums = [1, 2, 3, 4]
    for i in range(len(nums)):
        nums[i] = nums[i] * 2
    return nums
print("function_test() returns:", function_test())


"""Count up to n
Fix the bug
This function should return a list of the numbers from 1 to n. For example, count_up(4) should return [1, 2, 3, 4], and count_up(0) should return an empty list. The function has a bug. Find it and fix it.
"""
def count_up(n):
    result = []
    for i in range(1, n + 1):
        result.append(i)
    return result
print("count_up(4) returns:", count_up(4))
print("count_up(0) returns:", count_up(0))  


"""Count the even numbers
Write a function
Write a function count_evens(nums) that returns how many numbers in the list are even. An even number can be divided by 2 with nothing left over, like 4, 0, or -2.
Example: count_evens([3, 4, 6, 7, 10]) returns 3. If the list is empty, return 0.
"""
def count_evens(nums):
    count = 0
    for n in nums:
        if n%2 == 0:
            count += 1
    return count
print("count_evens([3, 4, 6, 7, 10]) returns:", count_evens([3, 4, 6, 7, 10]))
print("count_evens([]) returns:", count_evens([]))


"""Break it into steps
Write two functions
Write two small functions.
average(scores) returns the average of a list of numbers: the total divided by how many numbers there are. You can assume the list is never empty.
get_letter_grade(avg) returns a letter grade as a string:
90 or more → "A"
80 or more, but less than 90 → "B"
70 or more, but less than 80 → "C"
60 or more, but less than 70 → "D"
less than 60 → "F"
The last two lines of the code show how to use both functions together, to print a line like Average: 84.0 → Grade: B. They start with #, so Python skips them here. The tests check your two functions directly
"""
def average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)

def get_letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"
print("average() returns:", average([80, 85, 87]), "→ get_letter_grade() returns:", get_letter_grade(average([80, 85, 87])))


"""Mystery function
Predict the result
Read the function. What does it do? Then answer: what does mystery([1, 2, 3, 4, 5, 6]) return?
"""
def mystery(nums):
    total = 0
    for n in nums:
        if n % 2 == 0:
            total += n
    return total // 2
print("mystery([1, 2, 3, 4, 5, 6]) returns:", mystery([1, 2, 3, 4, 5, 6]))

def progress():
    # print a sentence like: You are 20% through The Hobbit.
    progress = round(62 / 310 * 100)
    return f"You are {progress}% through The Hobbit."
print("progress() returns:", progress())


"""Find the imbalance
Write a function
Write a function imbalance(nums) that returns the imbalance of a list: the sum of the absolute differences between all adjacent pairs.
Example: imbalance([4, 1, 6, 3, 8]) returns 16, like your answer to question 1. A list with only one number has no pairs, so its imbalance is 0.
"""
def imbalance(nums):
    total = 0
    for i in range(len(nums) - 1):
        total += abs(nums[i] - nums[i + 1])
    return total
print("imbalance([4, 1, 6, 3, 8]) returns:", imbalance([4, 1, 6, 3, 8])) 


"""Remove one element
Write a function
Write a function imbalance_without(nums, i) that returns the imbalance of the list after you remove the element at index i.
Example: imbalance_without([4, 1, 6, 3, 8], 2) removes the 6. The new list is [4, 1, 3, 8], so the function returns 10.
Do not change the list that was passed in. Build a new list instead.
This code box does not know about your code from question 2. Copy your imbalance() function into it first, then use it.
"""
def imbalance_without(nums, i):
    new_nums = nums[:i] + nums[i+1:]
    #print(nums[:i], nums[i+1:])
    return imbalance(new_nums)
print("imbalance_without([4, 1, 6, 3, 8], 2) returns:", imbalance_without([4, 1, 6, 3, 8], 2))


"""Solve the full problem
Write a function
Now solve the problem from the candidate guide.
Write a function min_imbalance_after_removal(nums).
It removes exactly one element and returns the smallest imbalance that is possible.
Example: min_imbalance_after_removal([4, 1, 6, 3, 8]) returns 10. Removing 6 gives 10, and no removal gives less. Removing 1 or 3 also gives 10.
You can assume the list always has at least 2 numbers. Copy your two functions from questions 2 and 3 into this code box first.
"""
def min_imbalance_after_removal(nums):
    min_imbalance = float('inf')
    for i in range(len(nums)):
        current_imbalance = imbalance_without(nums, i)
        if current_imbalance < min_imbalance:
            min_imbalance = current_imbalance
    return min_imbalance




print()
print("*********************")
print("    Practice End!")
print("*********************")