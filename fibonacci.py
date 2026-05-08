def fibonacci(n):
    """Return the nth Fibonacci number using iterative approach."""
    if n < 0:
        raise ValueError("n must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_up_to(limit):
    """Return a list of Fibonacci numbers up to the given limit.
    
    Args:
        limit: Upper bound (inclusive) for Fibonacci numbers
        
    Returns:
        List of Fibonacci numbers [0, 1, 1, 2, 3, 5, ...] not exceeding limit
    """
    if limit < 0:
        return []
    
    result = []
    a, b = 0, 1
    
    while a <= limit:
        result.append(a)
        a, b = b, a + b
    
    return result
