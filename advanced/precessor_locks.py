from multiprocessing import Process, Lock, Value

def increment(n, lock):
    for _ in range(10000):
        with lock:
            n.value += 1
if __name__ == "__main__":
    number = Value('i', 0)

    lock = Lock()
    process1 = Process(target=increment, args=(number, lock))
    process2 = Process(target=increment, args=(number, lock))

    process1.start()
    process2.start()

    process1.join()
    process2.join()

    print(number.value)
