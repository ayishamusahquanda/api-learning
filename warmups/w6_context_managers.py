from contextlib import contextmanager

class CountingReader:
    def __init__(self, filename):
        self.filename = filename
        self.file = None
        self.count = 0

    def __enter__(self):
        self.file = open(self.filename)
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        self.file.close()

    def read_rows(self):
        rows = []
        for line in self.file:
            rows.append(line)
            self.count += 1
        return rows

@contextmanager
def counting_reader(filename):
    file = open(filename)
    stats = {"count": 0}
    try:
        yield file, stats
    finally:
        file.close()

try:
    with counting_reader("warmups/orders.csv") as (f, stats):
        for line in f:
            stats["count"] += 1
        raise ValueError("Something went wrong inside the block")
except ValueError as error:
    print("Caught:", error)

    
print("After the error, closed?", f.closed)