# -*- coding: utf-8 -*-
from typing import List
Matrix = List[List[float]]  # Define Matrix


class Matrix3x3:
    """
    A class representing a 3脳3 matrix with basic arithmetic operations.

    Attributes
    ----------
    matrix : List[List[float]]
        A 3脳3 matrix stored as a list of three lists, each containing three floats.
    """

    def __init__(self,) -> None:
        """
        Initialize the matrix class.
        """
        # self.matrix = Matrix

    def add(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Add two 3脳3 matrices element-wise.
        Parameters
        ----------
        a : Matrix
            A 3脳3 matrix represented as a list of three lists of floats.
        b : Matrix
            Another 3脳3 matrix.
        Returns
        -------
        Matrix
            A new 3脳3 matrix representing element-wise sum of a and b.
        """
        # TODO: Implement matrix addition
        result = []
        for i in range(3):
            row = []
            for j in range(3):
                row.append(a[i][j] + b[i][j])
            result.append(row)
        return result

    def subtract(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Subtract one 3脳3 matrix from another (a - b).
        Parameters
        ----------
        a : Matrix
        b : Matrix

        Returns
        -------
        Matrix
            A new 3脳3 matrix representing (a - b).
        """
        # TODO: Implement matrix subtraction
        result = []
        for i in range(3):
            row = []
            for j in range(3):
                row.append(a[i][j] - b[i][j])
            result.append(row)
        return result

    def multiply(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Multiply two 3脳3 matrices using standard matrix multiplication.
        Parameters
        ----------
        a : Matrix
        b : Matrix

        Returns
        -------
        Matrix
            The resulting 3脳3 matrix product.
        """
        # TODO: Implement matrix multiplication
        result = []
        for i in range(3):
            row = []
            for j in range(3):
                total = 0
                for k in range(3):
                    total += a[i][k] * b[k][j]
                row.append(total)
            result.append(row)
        return result

    def transpose(self, a: Matrix) -> Matrix:
        """
        Compute the transpose of a 3脳3 matrix.

        Parameters
        ----------
        a : Matrix

        Returns
        -------
        Matrix
            The 3脳3 transpose of matrix a.
        """
        # TODO: implement matrix transpose
        result = []
        for i in range(3):
            row = []
            for j in range(3):
                row.append(a[j][i])
            result.append(row)
        return result


#### Q2
def evaluate_expression(expression: str) -> int:
    """
    Evaluate a mathematical expression containing integers, +, -, and parentheses.
    Parameters
    ----------
    expression : str
        A non-empty mathematical expression.
        Allowed:
        - Non-negative integers
        - '+' and '-' operators
        - Parentheses for grouping
        - Optional spaces

    Returns
    -------
    int
        The evaluated integer result
    Notes
    -----
    - Operator precedence: parentheses > left-to-right evaluation
    - No multiplication or division
    """
    # TODO: Implement expression evaluator using stack or recursion
    exp=expression.replace(' ','')
    result=0
    stack=[]
    sign = 1
    a = ''
    for char in exp:
        if isdigit(char):
            a+=char
            continue
        if a != '':
            num=int(a)
            a = ''
        else:
            num = 0
        if char == '+' or char == '-':
            result += sign * num
            if char == '-':
                sign = -1
            elif char == '+':
                sign = 1
        if char == '(':
            stack.append(result)
            stack.append(sign)
            sign = 1
            result = 0
        if char == ')':
            result+=sign*num
            prev_sign = stack.pop()
            prev_result = stack.pop()
            result = prev_result + prev_sign * result
            sign = 1
            num = 0
    if a != '':
        result += sign * int(a)
    return result

def isdigit(char):
    digits = '0123456789'
    if char in digits:
        return True
    else:
        return False

#### Q3
def quick_sort(arr: List[int]) -> List[int]:
    """
    Perform quick-sort on a list of integers while tracking all comparisons.
    Parameters
    ----------
    arr : List[int]
        The input list.
    Returns
    -------
    sorted_arr : List[int]
        Sorted version of arr.
    """
    # TODO: implement quick-sort with:
    #   - partitioning
    #   - recursive sorting
    #   - tracking (count, sequence)
    def partition(array, low, high):
        pivot = array[high]  # 閫夋嫨鏈?鍚庝竴涓厓绱犱綔涓哄熀鍑?(Pivot)
        i = low - 1  # i 鏄皬浜庡熀鍑嗗?肩殑鍖哄煙杈圭晫

        for j in range(low, high):
            # 濡傛灉褰撳墠鍏冪礌灏忎簬鎴栫瓑浜庡熀鍑嗗??
            if array[j] <= pivot:
                i += 1
                array[i], array[j] = array[j], array[i]  # 浜ゆ崲

        # 鏈?鍚庡皢鍩哄噯鍊兼斁鍒版纭殑浣嶇疆
        array[i + 1], array[high] = array[high], array[i + 1]
        return i + 1

    # 鍐呴儴杈呭姪鍑芥暟锛氶?掑綊璋冪敤
    def quick_sort_recursive(array, low, high):
        if low < high:
            # 鑾峰彇鍒嗗尯绱㈠紩 (pi)
            pi = partition(array, low, high)

            # 閫掑綊鎺掑簭鍩哄噯鍊煎乏杈瑰拰鍙宠竟鐨勫瓙鏁扮粍
            quick_sort_recursive(array, low, pi - 1)
            quick_sort_recursive(array, pi + 1, high)

    # 涓诲嚱鏁伴?昏緫锛氳皟鐢ㄩ?掑綊鍑芥暟
    # 娉ㄦ剰锛氳繖閲岀洿鎺ュ湪鍘熸暟缁勪笂淇敼锛坕n-place锛夛紝濡傛灉涓嶅笇鏈涗慨鏀瑰師鏁扮粍锛屽彲浠ュ湪寮?澶村姞 arr = arr[:]
    if len(arr) > 1:
        quick_sort_recursive(arr, 0, len(arr) - 1)

    return arr


### evaluating
if __name__ == '__main__':
    print("--- Test it yourself ---")

    print("=== Q1 Testing ===")
    A = [
        [1, 2, 3],
        [4, 5, 6],
        [7, 8, 9]
    ]

    B = [
        [9, 8, 7],
        [6, 5, 4],
        [3, 2, 1]
    ]
    sol1 = Matrix3x3()
    q1_add = [[10, 10, 10, ],
               [10, 10, 10, ],
               [10, 10, 10, ]]
    q1_sub = [[-8, -6, -4, ],
               [-2, 0, 2, ],
               [4, 6, 8, ]]
    q1_mul = [[30, 24, 18, ],
               [84, 69, 54, ],
               [138, 114, 90, ]]

    q1_trans = [[1, 4, 7, ],
                 [2, 5, 8, ],
                 [3, 6, 9, ]]
    print(f"Q1 Answer is: matrix add: {q1_add == sol1.add(A, B)}\n"
          f"              matrix subtract: {q1_sub == sol1.subtract(A,B)}\n"
          f"              matrix multiply:{q1_mul == sol1.multiply(A,B)}\n"
          f"              matrix transpose: {q1_trans == sol1.transpose(A)}\n")




    print("=== Q2 Testing ===")
    expressions = "7-(4-(1+2))"
    q2_ans = evaluate_expression(expressions)
    print(f"Q2 Answer is {q2_ans == 6}")


    print("=== Q3 Testing ===")
    arr = [5, 3, 8, 4, 2, 7]
    q3_ans = quick_sort(arr)
    ans = [2, 3, 4, 5, 7, 8]
    print(f"Q3 Answer is {q3_ans == ans}")
