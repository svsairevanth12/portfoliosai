"""Sample Python code for demonstration."""


def fibonacci(n):
    """Calculate the nth Fibonacci number.

    Args:
        n: The position in the Fibonacci sequence.

    Returns:
        The nth Fibonacci number.
    """
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


class DataProcessor:
    """A class for processing data."""

    def __init__(self, data):
        """Initialize with data.

        Args:
            data: Input data to process.
        """
        self.data = data
        self.results = []

    def process(self):
        """Process the data and store results.

        Returns:
            List of processed results.
        """
        self.results = [x * 2 for x in self.data]
        return self.results

    def filter_by_threshold(self, threshold):
        """Filter results by threshold.

        Args:
            threshold: The threshold value.

        Returns:
            Filtered results.
        """
        return [x for x in self.results if x > threshold]
