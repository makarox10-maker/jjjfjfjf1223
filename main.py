import time
import unittest

def timer(func):
    def wrapper():
        start = time.time()
        func()
        end = time.time()
        result = end - start
        print(f"Час роботи: {result}")
        return result
    return wrapper

@timer
def test_func():
    time.sleep(1)

class TestMyCode(unittest.TestCase):
    def test_timer_work(self):
        res = test_func()
        self.assertTrue(res > 0)

if __name__ == "__main__":
    unittest.main()