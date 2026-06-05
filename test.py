from basicSort import bubbleSort
from betterSort import betterBubbleSort
import unittest
import random

class TestBubbleSort(unittest.TestCase):
    def testBestCaseBasic(self):
        sorted_array = list(range(1000))
        self.assertEqual(bubbleSort(sorted_array),sorted_array)
    
    def testBestCaseBetter(self):
        sorted_array = list(range(1000))
        self.assertEqual(betterBubbleSort(sorted_array),sorted_array)
    
    def testRandom(self):
        test = []
        for _ in range(500):
            test.append(random.randint(0,500))
        self.assertEqual(betterBubbleSort(test),sorted(test))
    
    def testWorstCase(self):
        reverse = list(range(499,-1,-1))
        self.assertEqual(betterBubbleSort(reverse),list(range(500)))
    
    def testEmpty(self):
        self.assertEqual(betterBubbleSort([]), [])
    
    def testRepeats(self):
        self.assertEqual(betterBubbleSort([5,5,5,5,5,5,5,5,5]),[5,5,5,5,5,5,5,5,5])

if __name__ == "__main__":
    unittest.main()