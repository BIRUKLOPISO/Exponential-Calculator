# Exponential calculation
base = int(input("Enter the base: "))
raised = int(input("Enter the power: "))


def exp_calc(b, r):
    answer = 1

    for result in range(r):
        answer = b * answer

    print(answer)


exp_calc(base, raised)


