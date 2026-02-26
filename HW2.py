# I DIDNT USE AI OR ANY EXTERNAL SOURCES

import csv
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class HomeWork2:

    # Problem 1: Construct an expression tree (Binary Tree) from a postfix expression
    # input -> list of strings (e.g., [3,4,+,2,*])
    # this is parsed from p1_construct_tree.csv (check it out for clarification)

    # there are no duplicate numeric values in the input
    # support basic operators: +, -, *, /

    # output -> the root node of the expression tree. Here: [*,+,2,3,4,None,None]
    # Tree Node with * as root node, the tree should be as follows
    #         *
    #        / \
    #       +   2
    #      / \
    #     3   4

    def constructBinaryTree(self, input) -> TreeNode:
        stack = []
        if not input or input==[""] or input=="":
            raise ValueError("Empty postfix expressions")
        for i in input:
            if i in ['+', '-', '*', '/']:
                if len(stack) <2: # if less than 2 then we can't pop both
                    raise ValueError("Malformed postfix expressions")
                right = stack[-1]
                stack.pop()
                left = stack[-1]
                stack.pop()
                root = TreeNode(i,left, right)
                stack.append(root)
            else:
                stack.append(TreeNode(i))
        if len(stack) !=1:
            raise ValueError("Malformed postfix expressions")
        return stack[-1]


    # Problem 2.1: Use pre-order traversal (root, left, right) to generate prefix notation
    # return an array of elements of a prefix expression
    # expected output for the tree from problem 1 is [*,+,3,4,2]
    # you can see the examples in p2_traversals.csv

    def prefixNotationPrint(self, head: TreeNode) -> list:
        walk = []
        if head == None:
            return walk
        
        walk.append(head.val)
        walk.extend(self.prefixNotationPrint(head.left))
        walk.extend(self.prefixNotationPrint(head.right))
        return walk


    # Problem 2.2: Use in-order traversal (left, root, right) for infix notation with appropriate parentheses.
    # return an array of elements of an infix expression
    # expected output for the tree from problem 1 is [(,(,3,+,4,),*,2,)]
    # you can see the examples in p2_traversals.csv

    # don't forget to add parentheses to maintain correct sequence
    # even the outermost expression should be wrapped
    # treat parentheses as individual elements in the returned list (see output)

    def infixNotationPrint(self, head: TreeNode) -> list:
        walk = []
        if head == None:
            return []
        if head.left is not None and head.right is not None:
            walk.append("(")
            walk.extend(self.infixNotationPrint(head.left))
            walk.append(head.val)

            walk.extend(self.infixNotationPrint(head.right))
            walk.append(")")
            return walk
        else:
            return [head.val]


    # Problem 2.3: Use post-order traversal (left, right, root) to generate postfix notation.
    # return an array of elements of a postfix expression
    # expected output for the tree from problem 1 is [3,4,+,2,*]
    # you can see the examples in p2_traversals.csv

    def postfixNotationPrint(self, head: TreeNode) -> list:
        walk = []
        if head == None:
            return walk
        
        walk.extend(self.postfixNotationPrint(head.left))
        walk.extend(self.postfixNotationPrint(head.right))
        walk.append(head.val)
        return walk


class Stack:
    # Implement your stack using either an array or a list
    # (i.e., implement the functions based on the Stack ADT we covered in class)
    # You may use Python's list structure as the underlying storage.
    # While you can use .append() to add elements, please ensure the implementation strictly follows the logic we discussed in class
    # (e.g., manually managing the "top" of the stack
    
    # Use your own stack implementation to solve problem 3

    def __init__(self):
        # TODO: initialize the stack
        self.st = []
        self.top = -1 # I need this because I think I am not allowed to use .pop()?
    
    def size(self):
        return 1 + self.top # have to have this because we are not actually removing elements from stack
    

    def _top(self): # made it a function based on slide 52 lecture 03
        if self.top <= -1:
            raise ValueError("problem: stack is empty")
        return self.st[self.top]

    def push(self,val): # made it a function based on slide 52 lecture 03
        if self.size() < len(self.st): # because we are not actually removing elements just changing the top variable when popping
            self.st[self.top+1] = val
        else:
            self.st.append(val)
        self.top +=1

    
    def pop(self):  # made it a function based on slide 52 lecture 03
        if self.top <= -1:
            raise ValueError("problem: stack is empty")
        ret = self. _top()
        self.top-=1
        return ret
    
    

    # Problem 3: Write code to evaluate a postfix expression using stack and return the integer value
    # Use stack which you implemented above for this problem

    # input -> a postfix expression string. E.g.: "5 1 2 + 4 * + 3 -"
    # see the examples of test entries in p3_eval_postfix.csv
    # output -> integer value after evaluating the string. Here: 14

    # integers are positive and negative
    # support basic operators: +, -, *, /
    # handle division by zero appropriately

    # DO NOT USE EVAL function for evaluating the expression

    def evaluatePostfix(self,exp: str) -> int:
        if exp == "":
            raise ValueError("Empty postfix expressions")
        # TODO: implement this using your Stack class
        for i in exp.split():
            if i in ['+', '-', '*', '/']:
                if self.size() <2: # if less than 2 then we can't pop both
                    raise ValueError("Malformed postfix expressions")
                a = self.pop()
                b = self.pop()
                if i == '+':
                    self.push(a+b)
                elif i == '-':
                    self.push(b-a)
                elif i == '*':
                    self.push(a*b)
                elif i == '/':
                    if a == 0:
                        raise ZeroDivisionError
                    self.push(int(b/a))
                else:
                    raise ValueError("Invalid tokens")
            else:
                self.push(int(i))

        if self.size() != 1:
            raise ValueError("Malformed postfix expressions")

        return self.pop()

    # Problem 4 check problem4.py
    # javad@javad-pc:~/MSML606/msml606_hw2_spring26-2/msml606_hw2_spring26$ python3 problem4.py 
    # Empty postfix expressions PASS
    # Empty postfix expressions PASS
    # Malformed postfix expressions (insufficient operands, too many operands) PASS
    # Malformed postfix expressions (insufficient operands, too many operands) PASS
    # Malformed postfix expressions (insufficient operands, too many operands) PASS
    # Malformed postfix expressions (insufficient operands, too many operands) PASS
    # Division by zero PASS
    # Invalid tokens (non-numeric operands, unsupported operators) PASS
    # Invalid tokens (non-numeric operands, unsupported operators) PASS
    # Negative numbers in the expression PASS

# Main Function. Do not edit the code below
if __name__ == "__main__":
    homework2 = HomeWork2()

    print("\nRUNNING TEST CASES FOR PROBLEM 1")
    testcases = []
    try:
        with open('p1_construct_tree.csv', 'r') as f:
            testcases = list(csv.reader(f))
    except FileNotFoundError:
        print("p1_construct_tree.csv not found")

    for i, (postfix_input,) in enumerate(testcases, 1):
        postfix = postfix_input.split(",")

        root = homework2.constructBinaryTree(postfix)
        output = homework2.postfixNotationPrint(root)

        assert output == postfix, f"P1 Test {i} failed: tree structure incorrect"
        print(f"P1 Test {i} passed")

    print("\nRUNNING TEST CASES FOR PROBLEM 2")
    testcases = []
    with open('p2_traversals.csv', 'r') as f:
        testcases = list(csv.reader(f))

    for i, row in enumerate(testcases, 1):
        postfix_input, exp_pre, exp_in, exp_post = row
        postfix = postfix_input.split(",")

        root = homework2.constructBinaryTree(postfix)

        assert homework2.prefixNotationPrint(root) == exp_pre.split(","), f"P2-{i} prefix failed"
        assert homework2.infixNotationPrint(root) == exp_in.split(","), f"P2-{i} infix failed"
        assert homework2.postfixNotationPrint(root) == exp_post.split(","), f"P2-{i} postfix failed"

        print(f"P2 Test {i} passed")

    print("\nRUNNING TEST CASES FOR PROBLEM 3")
    testcases = []
    try:
        with open('p3_eval_postfix.csv', 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                testcases.append(row)
    except FileNotFoundError:
        print("p3_eval_postfix.csv not found")

    for idx, row in enumerate(testcases, start=1):
        expr, expected = row

        try:
            s = Stack()
            result = s.evaluatePostfix(expr)
            if expected == "DIVZERO":
                print(f"Test {idx} failed (expected division by zero)")
            else:
                expected = int(expected)
                assert result == expected, f"Test {idx} failed: {result} != {expected}"
                print(f"Test case {idx} passed")

        except ZeroDivisionError:
            assert expected == "DIVZERO", f"Test {idx} unexpected division by zero"
            print(f"Test case {idx} passed (division by zero handled)")