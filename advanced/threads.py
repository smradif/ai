from threading import Thread
from concurrent.futures import ThreadPoolExecutor
import time

# Manualy creating and starting the threads
def download(url: str):
    print(f"Starting download: {url}")
    time.sleep(2)
    print(f"Finished download: {url}")

urls = ["url1", "url2", "url3"]

threads: list[Thread] = []

for url in urls:
    thread = Thread(target=download, args=(url,))
    threads.append(thread)
    thread.start()

start = time.time()

for thread in threads:
    thread.join()

print(f"Time taken: {time.time() - start}")

# Using ThreadPoolExecutor
start = time.time()
with ThreadPoolExecutor() as executor:
    executor.map(download, urls)
print(f"ThreadPoolExecutor - Time taken: {time.time() - start}")