"""
Problem-3: With a single integer as the input,
generate the following until a = x [series of numbers as shown in below examples]

 Output: (examples)
    1) input a = 1, then output : 1
    2) input a = 2, then output : 1
    3) input a = 3, then output : 1, 3, 5
    4) input a = 4, then output : 1, 3, 5
    5) input a = 5, then output : 1, 3, 5, 7, 9
    6) input a = 6, then output : 1, 3, 5, 7, 9
    7) input a = x, then output : 1, 3, 5, 7, .......
"""


def generateSeries(x):
    if x <= 0:
        print("Series will not be generated for negative numbers")
        return

    upper_limit = x if (x % 2 == 1) else x - 1
    series = []

    for i in range(1, upper_limit * 2, 2):
        series.append(i)

    if series:
        print(", ".join(map(str, series)))


def main():
    x = int(input("Enter limit to print the series: "))
    generateSeries(x)

if __name__ == "__main__":
    main()
