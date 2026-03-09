from typing import List

Matrix = List[List[float]]  # Define Matrix


class Matrix3x3:
    """
    A class representing a 3x3 matrix with basic arithmetic operations.

    Attributes
    ----------
    matrix : List[List[float]]
        A 3x3 matrix stored as a list of three lists, each containing three floats.
    """

    def __init__(self,) -> None:
        """
        Initialize the matrix class.
        """
        self.matrix = [[0.0, 0.0, 0.0] for _ in range(3)]

    def add(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Add two 3x3 matrices element-wise.
        Parameters
        ----------
        a : Matrix
            A 3x3 matrix represented as a list of three lists of floats.
        b : Matrix
            Another 3x3 matrix.
        Returns
        -------
        Matrix
            A new 3x3 matrix representing element-wise sum of a and b.
        """
        return [[a[i][j] + b[i][j] for j in range(3)] for i in range(3)]

    def subtract(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Subtract one 3x3 matrix from another (a - b).
        Parameters
        ----------
        a : Matrix
        b : Matrix

        Returns
        -------
        Matrix
            A new 3x3 matrix representing (a - b).
        """
        return [[a[i][j] - b[i][j] for j in range(3)] for i in range(3)]

    def multiply(self, a: Matrix, b: Matrix) -> Matrix:
        """
        Multiply two 3x3 matrices using standard matrix multiplication.
        Parameters
        ----------
        a : Matrix
        b : Matrix

        Returns
        -------
        Matrix
            The resulting 3x3 matrix product.
        """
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
        Compute the transpose of a 3x3 matrix.

        Parameters
        ----------
        a : Matrix

        Returns
        -------
        Matrix
            The 3x3 transpose of matrix a.
        """
        return [[a[j][i] for j in range(3)] for i in range(3)]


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
    result = 0
    number = 0
    sign = 1
    stack = []

    for char in expression:
        if char == " ":
            continue
        if char.isdigit():
            number = number * 10 + int(char)
        elif char == "+" or char == "-":
            result += sign * number
            number = 0
            sign = 1 if char == "+" else -1
        elif char == "(":
            stack.append(result)
            stack.append(sign)
            result = 0
            sign = 1
        elif char == ")":
            result += sign * number
            number = 0
            previous_sign = stack.pop()
            previous_result = stack.pop()
            result = previous_result + previous_sign * result

    return result + sign * number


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
    sorted_arr = arr[:]

    def partition(array: List[int], low: int, high: int) -> int:
        pivot = array[high]
        i = low - 1

        for j in range(low, high):
            if array[j] <= pivot:
                i += 1
                array[i], array[j] = array[j], array[i]

        array[i + 1], array[high] = array[high], array[i + 1]
        return i + 1

    def quick_sort_recursive(array: List[int], low: int, high: int) -> None:
        if low < high:
            pivot_index = partition(array, low, high)
            quick_sort_recursive(array, low, pivot_index - 1)
            quick_sort_recursive(array, pivot_index + 1, high)

    if len(sorted_arr) > 1:
        quick_sort_recursive(sorted_arr, 0, len(sorted_arr) - 1)

    return sorted_arr
