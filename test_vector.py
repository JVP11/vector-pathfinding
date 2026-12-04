import unittest
from vector import astar

class PlannerTests(unittest.TestCase):
    def test_shortest_path(self):
        grid = [[0,0,0],[1,1,0],[0,0,0]]
        self.assertEqual(astar(grid,(0,0),(2,2)), [(0,0),(0,1),(0,2),(1,2),(2,2)])
    def test_unreachable(self):
        self.assertIsNone(astar([[0,1],[1,0]],(0,0),(1,1)))
    def test_invalid_goal(self):
        self.assertIsNone(astar([[0,1]],(0,0),(0,1)))
    def test_same_cell(self):
        self.assertEqual(astar([[0]],(0,0),(0,0)),[(0,0)])

if __name__ == "__main__":
    unittest.main()
