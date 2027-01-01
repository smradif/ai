# Advanced Python examples

This folder contains small, standalone Python examples for advanced language
features and common standard-library tools. Most files print their results when
run directly:

```bash
python advanced/<script>.py
```

Run examples from the repository root unless a script specifically uses a
relative path. The examples are demonstrations rather than a packaged library.

## Core language features

### `array_advanced.py`

Creates a compact `array.array` of signed integers (`"i"` type code) and prints
it. This demonstrates Python's typed array, which is more memory-efficient than
a list when every item has the same numeric type.

### `lambda.py`

Shows lambda expressions used for conditional labels, filtering with `filter`,
and transforming values with `map`.

### `lists.py`

Demonstrates list comprehensions for flattening a matrix and converting numbers
to `"even"` or `"odd"` labels.

### `sorting.py`

Defines nested `Address`, `Company`, and `Person` objects, then sorts sample
people by nested attributes with `operator.attrgetter`. It demonstrates
ascending and descending sorting by address city and company name.

### `walrus.py`

Compares a normal list comprehension with one that uses the assignment
expression (`:=`) to calculate and test a value in the same expression.

### `func_tools.py`

Uses `functools.reduce` with a lambda to multiply every item in a list.

### `high_order.py`

Defines a generic validation function that accepts any number of validator
callables. It also demonstrates `filter` for selecting even numbers.

### `inheritance.py`

Demonstrates single inheritance, multiple inheritance, method availability,
and method overriding with classes `A`, `B`, `C`, and `D`.

### `static_methods.py`

Shows that a `@staticmethod` can be called from either the class or an instance.
The example checks whether an amount is greater than zero.

### `custom_iterator.py`

Defines `CustomIterator`, implementing `__iter__` and `__next__`, then iterates
over a numeric range with a `for` loop.

### `custom_generator.py`

Defines a generator function with `yield` and retrieves values with `next`.
The fourth `next` call raises `StopIteration`, which is expected after the
generator has yielded all values.

### `decorators.py`

Defines authentication and caching decorators with typed callables. The
decorators are applied to a recursive Fibonacci function:

- `authenticate` prints a message before each call.
- `cache` stores results by positional arguments.
- The nested `@authenticate` / `@cache` application shows decorator stacking.

The cache is local to the decorator function and does not persist between
process runs.

## Collections and object lifecycle

### `collections_demo.py`

Uses `collections.defaultdict` to provide an automatic integer default for
missing keys. It also creates an `OrderedDict` and prints its insertion-ordered
contents.

### `weak_ref.py`

Creates two `Node` objects that refer to one another through `weakref.ref`.
Weak references avoid increasing the reference count, so the objects can be
collected when no strong references remain. The example prints each node's next
node when run as the main script.

The type annotation notes that weak references do not work with immutable
objects such as tuples.

### `weak_dicionary.py`

Demonstrates `WeakKeyDictionary` with `Widget` objects. The dictionary stores
metadata for widget keys without keeping those keys alive. After `widget1` is
deleted, its entry disappears automatically from the weak-key dictionary.

The filename contains the original `"dicionary"` spelling and should be kept
when running this example.

### `garbage_collection.py`

Creates a two-node cycle where each `Node` strongly references the other.
It displays reference counts with `sys.getrefcount`, deletes the strong
references, and calls `gc.collect` to show that cyclic garbage can be collected.
The final printed number is the count of objects collected by that call.

## Concurrency and asynchronous work

### `async.py`

Contains two asyncio demonstrations:

1. `takse_1` and `takse_2` run concurrently with `asyncio.gather`; one sleeps
   for two seconds and the other for one second.
2. A producer puts five `"Item"` strings into an `asyncio.Queue`, while a
   consumer loops and prints every item it receives.

The second demonstration's consumer is an infinite loop. Because it is
gathered with the producer, running this file does not finish after the five
items are produced; it must be interrupted or changed to stop the consumer
after a defined number of items.

### `threads.py`

Compares two ways of running threaded downloads:

- Manual `Thread` creation, start, join, and elapsed-time measurement.
- `ThreadPoolExecutor.map` with the same simulated download function.

The download function only sleeps for two seconds and prints messages; it does
not perform network requests.

### `multi_processing.py`

Starts two `multiprocessing.Process` objects, each running a worker that prints
its process ID. The `if __name__ == "__main__"` guard prevents recursive process
creation on platforms that use the spawn method.

### `precessor_locks.py`

Demonstrates process-safe shared state with `multiprocessing.Value` and
`multiprocessing.Lock`. Two processes each increment the shared integer 10,000
times. The lock prevents lost updates, so the final result should be 20,000.

The filename retains the original `"precessor"` spelling.

### `multi_context.py`

Uses `contextlib.ExitStack` to open and manage multiple files at once. It
creates or truncates `file1.txt` and `file2.txt` in the current working
directory and writes `"Hello, World!"` to each one.

## Serialization, profiling, and optimization

### `save_read.py`

Defines a `Person` class, serializes one instance with `pickle`, and reads it
back. When run directly, it writes `advanced/person.pkl`, loads it, and prints
the person's name.

The file path is based on the script's location, so running it from another
working directory still writes to the `advanced` folder.

### `profiling.py`

Uses the third-party `memory_profiler` package and its `@profile` decorator to
report memory usage while building two lists. Install the dependency from
`requirements.txt` before running it:

```bash
python -m pip install -r advanced/requirements.txt
```

### `optimization.py`

Uses `dis.dis` to display Python bytecode for a function. It also compares
`memoryview` slicing with a regular `bytearray` slice:

- A memoryview slice is a view over the original buffer and does not copy it.
- A regular bytearray slice creates a new bytearray.

The example prints the reported sizes of each slice.

## Requirements

`requirements.txt` contains:

- `memory_profiler` — required by `profiling.py`.

All other examples use Python's standard library.