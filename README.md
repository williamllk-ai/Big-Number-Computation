# Big-Number-Computation Techinal Report
**Github Account: williamllk-ai**

This project implements basic arithmetic operations for arbitrarily large integers (Big Numbers) using a custom Python class. The large numbers are represented as lists of digits to overcome standard integer limits.

## `big_number` Class Structure

### 1. Initialization (`__init__`)
The core data structure uses a list (`self.ls`) to store digits, with the least significant digit (LSD) at the lowest index (reversed order).

* `self.ispos`: A boolean flag to record the sign (`True` for positive, `False` for negative).
* `self.ls`: The list of digits, stored in **reverse order** (low-endian, e.g., `123` is stored as `[3, 2, 1]`).
* `self.length`: Records the number of digits (the length of `self.ls`).

### 2. Relational Operator Overloading
Standard comparison operators (`>`, `>=`, `<`, `<=`, `==`) are overloaded to support comparisons between `big_number` objects.

* `compare_abs(self, other)`: A helper method to determine the magnitude comparison between the absolute values of two numbers.
* The actual relational overloads (`__gt__`, `__lt__`, etc.) utilize `compare_abs` and account for the `ispos` signs.

### 3. Arithmetic Operator Overloading

The class implements core arithmetic operations by simulating standard vertical (column) calculation methods, handling carries and borrows.

#### Addition (`__add__`)
* **Helper Method `add_abs(self, other)`:** Processes absolute value addition using vertical summation, handling carries (`// 10`) and remainder (`% 10`).
* The main `__add__` method intelligently routes the operation:
    * If signs are the same, it performs `add_abs` and keeps the common sign.
    * If signs are different, it compares absolute values and performs `sub_abs` on the larger number, taking the sign of the larger operand.

#### Subtraction (`__sub__`)
* **Helper Method `sub_abs(self, other)`:** Processes absolute value subtraction (assuming `self`'s absolute value is greater than or equal to `other`'s), handling borrows (by subtracting `1` from the next digit and adding `10` to the current one).
* The main `__sub__` method is implemented by leveraging `__add__`: $A - B$ is calculated as $A + (-B)$, achieved by flipping the sign of the `other` operand and calling `__add__`.

#### Multiplication (`__mul__`)
* Implemented by simulating the vertical multiplication process:
    * Iterates through each digit of the multiplier (`other.ls`) and multiplies it by every digit of the multiplicand (`self.ls`).
    * Adds the products to the correct position in the result list based on digit indices $(i+j)$.
    * Final passes handle all carries.

#### Division (`__div__`)
* Implemented using the **long division** (Chinese/European style) algorithm.
* A `multiples` dictionary is pre-calculated to store $1\times \text{divisor}$ up to $9\times \text{divisor}$, which significantly speeds up finding the largest single digit quotient at each step.
* Iterates from the most significant digit (MSD) downwards, accumulating the remainder (`r`), finding the next quotient digit (`dig`), and updating the remainder (`r = r - dig \times \text{divisor}`).
* Returns a tuple containing the quotient and the remainder: `(quotient_object, remainder_object)`.
    * **Note:** The class implements the helper `__div__` method, which is then used by the global `div` function.

#### Power (`__pow__`)
* Uses the standard **Fast Exponentiation** (or Binary Exponentiation) algorithm, utilizing bitwise operations (`& 1`, `>>= 1`) for efficiency.

### 4. String Representation (`__str__`)
* The `__str__` method is responsible for converting the internal reversed list (`self.ls`) back into a human-readable string representation, ensuring the correct sign is applied.
* **Critical step:** It reverses `self.ls` (using slicing `[::-1]`) and converts the integer digits back to characters before joining them.

## Global Function Interface

The following functions are implemented to act as a user-friendly interface, taking string inputs and returning string outputs:

1.  `add(str1, str2) -> str`: Big integer addition (supports negative numbers).
2.  `sub(str1, str2) -> str`: Big integer subtraction (supports negative numbers).
3.  `mul(str1, str2) -> str`: Big integer multiplication (supports negative numbers).
4.  `div(str1, str2) -> (str, str)`: Big integer division (returns quotient and remainder strings).
5.  `pow(str1, n) -> str`: Big integer exponentiation (base `str1` is a string, exponent `n` is a standard non-negative integer).

## Testing
The implementation was verified against standard Python's native arithmetic (`eval()`) for small numbers and against calculated large number results to ensure correctness across all operations, including sign and overflow handling.
