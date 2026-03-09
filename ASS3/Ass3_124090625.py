from typing import List
Matrix = List[List[float]]  # Define Matrix


class Matrix3x3:
    """
    A class representing a 3×3 matrix with basic arithmetic operations.

    Attributes
    ----------
    matrix : List[List[float]]
        A 3×3 matrix stored as a list of three lists, each containing three floats.
    """

    def __init__(self,) -> None:
        """
        Initialize the matrix class.
        """
        # self.matrix = Matrix

    def add(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Add two 3×3 matrices element-wise.
        Parameters
        ----------
        a : Matrix
            A 3×3 matrix represented as a list of three lists of floats.
        b : Matrix
            Another 3×3 matrix.
        Returns
        -------
        Matrix
            A new 3×3 matrix representing element-wise sum of a and b.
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
        Subtract one 3×3 matrix from another (a - b).
        Parameters
        ----------
        a : Matrix
        b : Matrix

        Returns
        -------
        Matrix
            A new 3×3 matrix representing (a - b).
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
        Multiply two 3×3 matrices using standard matrix multiplication.
        Parameters
        ----------
        a : Matrix
        b : Matrix

        Returns
        -------
        Matrix
            The resulting 3×3 matrix product.
        """
        # TODO: Implement matrix multiplication
        def multiply(self, a: Matrix, b: Matrix) -> Matrix:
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
        Compute the transpose of a 3×3 matrix.

        Parameters
        ----------
        a : Matrix

        Returns
        -------
        Matrix
            The 3×3 transpose of matrix a.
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
        pivot = array[high]
        i = low - 1
        for j in range(low, high):
            if array[j] <= pivot:
                i += 1
                array[i], array[j] = array[j], array[i]
        array[i + 1], array[high] = array[high], array[i + 1]
        return i + 1
    def quick_sort_recursive(array, low, high):
        if low < high:
            pi = partition(array, low, high)

            quick_sort_recursive(array, low, pi - 1)
            quick_sort_recursive(array, pi + 1, high)
    if len(arr) > 1:
        quick_sort_recursive(arr, 0, len(arr) - 1)
    return arr
