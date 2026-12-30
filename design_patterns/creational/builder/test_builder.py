import unittest
from director import Director
from builder import GamingComputerBuikder, OfficeComputerBuikder

class TestBuilder(unittest.TestCase):

    def test_gaming_builder(self):
        builder = GamingComputerBuikder()
        director = Director()
        result = director.build_compter(builder=builder)
        self.assertEqual(result, {'CPU': 'Gaming CPU', 'RAM': 'Gaming RAM', 'Storage': 'Gaming Storage', 'GPU': 'Gaming GPU'})
        
    def test_office_builder(self):
        builder = OfficeComputerBuikder()
        director = Director()
        result = director.build_compter(builder=builder)
        self.assertEqual(result, {'CPU': 'Office CPU', 'RAM': 'Office RAM', 'Storage': 'Office Storage', 'GPU': None})
        
if __name__ == "__main__":
    unittest.main()