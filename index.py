list_of_numbers = list(map(int, input().split(",")))

sum_of_numbers = sum(list_of_numbers)
count_of_numbers = len(list_of_numbers)
print(sum_of_numbers/count_of_numbers)

# This code takes a list of numbers as input,
# calculates the sum and count of the numbers,
# and then prints the average.
# The input should be provided in a comma-separated format.
# For example, if the input is "1,2,3,4,5", the output will be "3.0".