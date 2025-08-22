"""
Problem-4: Get the total count of number listed in the dictionary which is multiple of [1,2,3,4,5,6,7,8,9]
(examples)
input: [1,2,8,9,12,46,76,82,15,20,30]
Output: {1: 11, 2: 8, 3: 4, 4: 4, 5: 3, 6: 2, 7: 0, 8: 1, 9: 1}
"""


def count_multiples(input_list, divisors):
    result = {d: 0 for d in divisors}

    for num in input_list:
        for d in divisors:
            if num % d == 0:
                result[d] += 1

    return result


def main():
    input_list = list(map(int, input("Enter numbers (space-separated): ").split()))
    divisors = list(map(int, input("Enter divisors (space-separated): ").split()))
    output = count_multiples(input_list, divisors)
    print("Output: ", output)


if __name__ == "__main__":
    main()
