"""
ACSL Contest Problems — Solutions
==================================
American Computer Science League sample problems across major topic areas:

1.  LIFO / FIFO — Stack and Queue operations
2.  Prefix/Postfix notation — Expression evaluation and conversion
3.  Recursive functions — Trace execution
4.  Boolean algebra — Simplify and evaluate
5.  Computer number systems — Base conversion
6.  Graph theory — Shortest paths in contest-style problems
7.  Assembly language simulation
8.  Regular expressions (ACSL flavor)
9.  Bit-string flicking
10. String/Number patterns
"""

from typing import List, Union


# =============================================================================
# Problem 1: LIFO Stack Simulation
# =============================================================================

def acsl_stack_simulation(operations: List[tuple]) -> List[int]:
    """
    Simulate PUSH and POP operations on a LIFO stack.
    Print the value of PEEK after each POP.

    Args:
        operations: List of ('PUSH', val) or ('POP',) tuples.

    Returns:
        List of values returned by PEEK after each POP.

    Example:
        PUSH 5, PUSH 3, PUSH 7, POP → peeks 3 after popping 7
    """
    stack: List[int] = []
    results: List[int] = []
    for op in operations:
        if op[0] == 'PUSH':
            stack.append(op[1])
        elif op[0] == 'POP':
            if stack:
                stack.pop()
            if stack:
                results.append(stack[-1])
    return results


# =============================================================================
# Problem 2: Postfix Expression Evaluation
# =============================================================================

def eval_postfix(expression: str) -> float:
    """
    Evaluate a postfix (Reverse Polish Notation) expression.

    Operators: +, -, *, /, ^

    Args:
        expression: Space-separated tokens, e.g. "3 4 + 2 * 7 /"

    Returns:
        Numeric result.

    Example:
        >>> eval_postfix("3 4 + 2 *")
        14.0
    """
    stack: List[float] = []
    tokens = expression.split()
    for token in tokens:
        if token in {'+', '-', '*', '/', '^', '**'}:
            b = stack.pop()
            a = stack.pop()
            if token == '+':   stack.append(a + b)
            elif token == '-': stack.append(a - b)
            elif token == '*': stack.append(a * b)
            elif token == '/': stack.append(a / b)
            elif token in ('^', '**'): stack.append(a ** b)
        else:
            stack.append(float(token))
    return stack[0]


def infix_to_postfix(expression: str) -> str:
    """
    Convert infix expression to postfix using the shunting-yard algorithm.

    Args:
        expression: Space-separated infix expression.

    Returns:
        Space-separated postfix expression.

    Example:
        >>> infix_to_postfix("3 + 4 * 2")
        "3 4 2 * +"
    """
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    right_assoc = {'^'}
    output: List[str] = []
    ops: List[str] = []

    for token in expression.split():
        if token.lstrip('-').replace('.', '', 1).isdigit():
            output.append(token)
        elif token == '(':
            ops.append(token)
        elif token == ')':
            while ops and ops[-1] != '(':
                output.append(ops.pop())
            ops.pop()  # Remove '('
        elif token in precedence:
            while (ops and ops[-1] != '(' and
                   ops[-1] in precedence and
                   (precedence[ops[-1]] > precedence[token] or
                    (precedence[ops[-1]] == precedence[token] and token not in right_assoc))):
                output.append(ops.pop())
            ops.append(token)

    while ops:
        output.append(ops.pop())
    return ' '.join(output)


# =============================================================================
# Problem 3: Recursive Function Trace
# =============================================================================

def acsl_recursive_1(n: int) -> int:
    """
    Classic ACSL recursive problem: f(n) = n * f(n-2) + f(n-1) for n > 1
    f(0) = 1, f(1) = 2

    Trace: f(4) = 4 * f(2) + f(3)
    """
    if n == 0:
        return 1
    if n == 1:
        return 2
    return n * acsl_recursive_1(n - 2) + acsl_recursive_1(n - 1)


def acsl_recursive_2(n: int, acc: int = 0) -> int:
    """
    Tail-recursive digit sum: sum of digits of n.
    """
    if n == 0:
        return acc
    return acsl_recursive_2(n // 10, acc + n % 10)


# =============================================================================
# Problem 4: Boolean Algebra
# =============================================================================

def eval_boolean(expr: str, values: dict) -> bool:
    """
    Evaluate a simple boolean expression given variable assignments.

    Args:
        expr:   Expression using AND, OR, NOT, variables (single letters).
        values: Dict mapping variable name to bool.

    Returns:
        Truth value of expression.

    Example:
        >>> eval_boolean("A AND NOT B OR C", {'A': True, 'B': False, 'C': False})
        True
    """
    # Replace variables and operators for Python eval
    for var, val in sorted(values.items(), key=lambda x: -len(x[0])):
        expr = expr.replace(var, str(val))
    expr = expr.replace('AND', 'and').replace('OR', 'or').replace('NOT', 'not')
    return bool(eval(expr))


def truth_table(variables: List[str], expr: str) -> List[dict]:
    """
    Generate full truth table for a boolean expression.

    Args:
        variables: List of variable names.
        expr:      Boolean expression string.

    Returns:
        List of dicts with variable assignments and result.
    """
    n = len(variables)
    rows = []
    for i in range(2 ** n):
        assignment = {variables[j]: bool((i >> (n - j - 1)) & 1) for j in range(n)}
        result = eval_boolean(expr, assignment)
        rows.append({**assignment, 'result': result})
    return rows


# =============================================================================
# Problem 5: Number System Conversion
# =============================================================================

def to_base(n: int, base: int) -> str:
    """
    Convert non-negative integer n to any base (2-16).
    Returns string representation.
    """
    if n == 0:
        return '0'
    digits = "0123456789ABCDEF"
    result = []
    while n > 0:
        result.append(digits[n % base])
        n //= base
    return ''.join(reversed(result))


def from_base(s: str, base: int) -> int:
    """Convert string representation in given base to base-10 integer."""
    return int(s, base)


def twos_complement(n: int, bits: int = 8) -> str:
    """
    Return the two's complement binary representation of n in `bits` bits.
    Handles negative numbers.
    """
    if n >= 0:
        return format(n, f'0{bits}b')
    return format((1 << bits) + n, f'0{bits}b')


# =============================================================================
# Problem 6: Graph — Contest-style shortest path count
# =============================================================================

def count_shortest_paths(n: int, edges: List[tuple], src: int, dst: int) -> int:
    """
    Count the number of shortest paths from src to dst.
    Classic ACSL graph problem variant.

    Args:
        n:     Number of nodes (1-indexed).
        edges: List of (u, v) undirected edges.
        src:   Source node.
        dst:   Destination node.

    Returns:
        Number of shortest paths.
    """
    from collections import deque, defaultdict
    graph = defaultdict(list)
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)

    dist  = [-1] * (n + 1)
    count = [0]  * (n + 1)
    dist[src]  = 0
    count[src] = 1
    queue = deque([src])

    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if dist[neighbor] == -1:
                dist[neighbor] = dist[node] + 1
                count[neighbor] = count[node]
                queue.append(neighbor)
            elif dist[neighbor] == dist[node] + 1:
                count[neighbor] += count[node]

    return count[dst]


# =============================================================================
# Problem 7: Bit String Flicking
# =============================================================================

def bit_flick(bits: str, operation: str, n: int) -> str:
    """
    ACSL bit-string flicking operations.

    Operations:
        LSHIFT-n:  Logical left shift by n (fill with 0s)
        RSHIFT-n:  Logical right shift by n (fill with 0s)
        LCIRC-n:   Left circular shift by n
        RCIRC-n:   Right circular shift by n

    Args:
        bits:      Binary string (e.g., "10110011").
        operation: One of 'LSHIFT', 'RSHIFT', 'LCIRC', 'RCIRC'.
        n:         Number of positions.

    Returns:
        Resulting bit string.
    """
    length = len(bits)
    n = n % length if operation in ('LCIRC', 'RCIRC') else n
    if operation == 'LSHIFT':
        return bits[n:] + '0' * min(n, length)
    elif operation == 'RSHIFT':
        return '0' * min(n, length) + bits[:length - n]
    elif operation == 'LCIRC':
        return bits[n:] + bits[:n]
    elif operation == 'RCIRC':
        return bits[length - n:] + bits[:length - n]
    return bits


# =============================================================================
# Problem 8–10: Bonus — ACSL Pattern Problems
# =============================================================================

def digital_root(n: int) -> int:
    """
    Compute the digital root of n (repeatedly sum digits until single digit).
    Formula: 1 + (n-1) % 9 for n > 0
    """
    if n == 0:
        return 0
    return 1 + (n - 1) % 9


def acsl_string_problem(s: str) -> str:
    """
    Classic ACSL string: remove all duplicate adjacent characters repeatedly.
    Example: "aabccba" → "b" (aa→"", cc→"", bb→"")
    """
    stack: List[str] = []
    for c in s:
        if stack and stack[-1] == c:
            stack.pop()
        else:
            stack.append(c)
    return ''.join(stack)


# =============================================================================
# Demo / Self-Test
# =============================================================================

if __name__ == "__main__":
    print("=== ACSL Problem Solutions ===\n")

    # Problem 1: Stack
    ops = [('PUSH', 5), ('PUSH', 3), ('PUSH', 7), ('POP',), ('POP',)]
    print("Stack sim:", acsl_stack_simulation(ops))  # [3, 5]

    # Problem 2: Postfix
    print("Postfix eval '3 4 + 2 *':", eval_postfix("3 4 + 2 *"))   # 14
    print("Infix→Postfix '3 + 4 * 2':", infix_to_postfix("3 + 4 * 2"))  # 3 4 2 * +

    # Problem 3: Recursion
    print("f(4) =", acsl_recursive_1(4))  # Trace: f(4) = 4*f(2) + f(3)
    print("digit sum 1234:", acsl_recursive_2(1234))   # 10

    # Problem 4: Boolean
    print("A AND NOT B OR C:", eval_boolean("A AND NOT B OR C", {'A': True, 'B': False, 'C': False}))

    # Problem 5: Number systems
    print("255 in base 16:", to_base(255, 16))        # FF
    print("0xFF = ", from_base('FF', 16))              # 255
    print("Two's complement of -5 (8-bit):", twos_complement(-5))  # 11111011

    # Problem 6: Count shortest paths
    edges = [(1,2),(1,3),(2,4),(3,4),(4,5)]
    print("Shortest path count 1→5:", count_shortest_paths(5, edges, 1, 5))  # 2

    # Problem 7: Bit flicking
    print("LCIRC '10110011' by 2:", bit_flick("10110011", "LCIRC", 2))   # 11001110
    print("RSHIFT '10110011' by 3:", bit_flick("10110011", "RSHIFT", 3)) # 00010110

    # Problem 8-10
    print("Digital root of 9875:", digital_root(9875))     # 2
    print("String collapse 'aabccba':", acsl_string_problem("aabccba"))  # 'b'

    print("\nAll problems complete.")
