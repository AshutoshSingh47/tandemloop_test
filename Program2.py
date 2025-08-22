"""
Problem-2: With a single integer as the input,
generate the following until a = x [series of numbers as shown in below examples]

  Output: (examples)
    1) input a = 1, then output : 1
    2) input a = 2, then output : 1, 3
    3) input a = 3, then output : 1, 3, 5
    4) input a = 4, then output : 1, 3, 5, 7
    .
    .
    5) input a = x, then output : 1, 3, 5, 7, .......
"""


def generateSeries(x):
    if x <= 0:
        print("Series will not be generated for negative numbers")
        return

    series = []

    for i in range(1, x * 2, 2):
        series.append(i)

    if series:
        print(", ".join(map(str, series)))


def main():
    x = int(input("Enter limit to print the series: "))
    generateSeries(x)


if __name__ == "__main__":
    main()
