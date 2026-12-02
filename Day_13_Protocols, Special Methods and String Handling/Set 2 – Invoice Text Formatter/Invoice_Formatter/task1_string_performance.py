
import time
from io import StringIO


items = [f"Item {i} - Rs.{i * 100}\n" for i in range(1, 1001)]


# Method 1: Using +=
start = time.perf_counter()

invoice1 = ""

for item in items:
    invoice1 += item

end = time.perf_counter()

plus_time = end - start


# Method 2: Using join()
start = time.perf_counter()

invoice2 = "".join(items)

end = time.perf_counter()

join_time = end - start


# Method 3: Using StringIO
start = time.perf_counter()

buffer = StringIO()

for item in items:
    buffer.write(item)

invoice3 = buffer.getvalue()

end = time.perf_counter()

stringio_time = end - start


# Results
print("Invoice line count:", len(items))

print("\nExecution Time:")
print("Using +=      :", plus_time)
print("Using join()  :", join_time)
print("Using StringIO:", stringio_time)

print("\nComparison:")
print("All invoices equal:", invoice1 == invoice2 == invoice3)

print("\nFirst 3 Invoice Lines:")
print("".join(items[:3]))
