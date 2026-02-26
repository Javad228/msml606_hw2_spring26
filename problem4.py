from HW2 import HomeWork2, Stack


def e_r(label, f, err):
    try:
        f()
        print(label, "FAIL")
    except err:
        print(label, "PASS")



def e_v(label, f, expected):
    if f() == expected:
        print(label, "PASS")
    else:
        print(label, "FAIL")



def main():
    hw = HomeWork2()

    e_r("Malformed postfix expressions (insufficient operands, too many operands)",lambda: hw.constructBinaryTree(["*"]),ValueError)
    e_r("Malformed postfix expressions (insufficient operands, too many operands)", lambda: Stack().evaluatePostfix("10 -"),ValueError)
    e_r("Malformed postfix expressions (insufficient operands, too many operands)",lambda: hw.constructBinaryTree(["8", "9", "10", "+"]),ValueError)
    e_r("Division by zero",lambda: Stack().evaluatePostfix("7 2 2 - /"),ZeroDivisionError)
    e_r("Invalid tokens (non-numeric operands, unsupported operators)",lambda: Stack().evaluatePostfix("6 3 %"),ValueError)
    e_r("Invalid tokens (non-numeric operands, unsupported operators)",lambda: Stack().evaluatePostfix("4 two +"),ValueError)
    e_v("Negative numbers in the expression",lambda: Stack().evaluatePostfix("-8 -3 * 2 +"),26)
    e_r("Empty postfix expressions", lambda: hw.constructBinaryTree([""]), ValueError)
    e_r("Empty postfix expressions", lambda: Stack().evaluatePostfix("    "),ValueError)
    e_r("Malformed postfix expressions (insufficient operands, too many operands)",lambda: Stack().evaluatePostfix("2 3 4 *"),ValueError)



if __name__ == "__main__":
    main()