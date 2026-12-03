from . import aocsolution
import typing
import unittest
import io
from rich import print

class Solution03a(aocsolution.AoCSolution):

    def run(self, input: typing.IO.readable) -> str:
        forest = []
        squares = 0
        for line in input:
            forest.append(line)
        for row in range(0, len(forest)-1):
            for col in range(0, len(forest[0])-1):
                if forest[row][col] == '#':
                    # We have a tree. Look for trees beyond it in the same row
                    tree_cols_to_right = [i for i, x in enumerate(forest[row]) if x == '#' and i > col]
                    for top_right in tree_cols_to_right:
                        side = top_right - col
                        if row + side >= len(forest):
                            continue
                        if col + side >= len(forest[0]):
                            continue
                        if forest[row][col] == forest[row+side][col] == forest[row+side][col+side]:
                            squares += 1
        return str(squares)

class Solution03b(aocsolution.AoCSolution):

    def run(self, input: typing.IO.readable) -> str:
        forest = []
        squares = set()
        for line in input:
            forest.append(line)

        # print(f"\n\nFinding squares in {forest}")

        for row in range(0, len(forest)-1):
            for col in range(0, len(forest)-1):
                if forest[row][col] == '#':
                    # Look for possible top-right trees that are +x in any row.
                    for tr_row in range(0, len(forest)):
                        for tr_col in range(col+1, len(forest)):
                            if forest[tr_row][tr_col] == '#':
                                run = tr_col - col
                                rise = tr_row - row

                                br_row = tr_row + run
                                br_col = tr_col - rise
                                if br_row < 0 or br_row > len(forest)-1:
                                    continue
                                if br_col < 0 or br_col > len(forest[br_row])-1:
                                    continue
                                if forest[br_row][br_col] != '#':
                                    continue

                                bl_row = row + run
                                bl_col = col - rise
                                if bl_row < 0 or bl_row > len(forest)-1:
                                    continue
                                if bl_col < 0 or bl_col > len(forest[bl_row])-1:
                                    continue
                                if forest[bl_row][bl_col] == '#':
                                    # We have a square!
                                    corners = tuple(sorted([(row, col), (tr_row, tr_col), (br_row, br_col), (bl_row, bl_col)]))
                                    if corners not in squares:
                                        # print(f"Found new square: {corners}")
                                        squares.add(corners) 
                                    
        return str(len(squares)) 

class Solution01Tests(unittest.TestCase):

    def test_day03a_sample_input(self):
        solution = Solution03a()
        sample_01 = """#...#
.....
.....
.....
#...#"""
        sample_02 = """.#..#
.....
.....
.#..#
....."""
        sample_03 = """.....
.....
.##..
.##..
....."""
        self.assertEqual(solution.run(io.StringIO(sample_01)), "1")
        self.assertEqual(solution.run(io.StringIO(sample_02)), "1")
        self.assertEqual(solution.run(io.StringIO(sample_03)), "1")

        sample_04 = """#.###
.##.#
##.##
.#.#.
.##.#"""

        sample_05 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#"""

        sample_06 = """#####
#####
#####
#####
#####"""

        self.assertEqual(solution.run(io.StringIO(sample_04)), "1")
        self.assertEqual(solution.run(io.StringIO(sample_05)), "2")
        self.assertEqual(solution.run(io.StringIO(sample_06)), "30")
        
    def test_day03b_sample_input(self):
        solution = Solution03b()
        sample_01 = """#...#
.....
.....
.....
#...#"""
        sample_02 = """.#...
....#
.....
#....
...#."""
        sample_03 = """..#..
.....
#...#
.....
..#.."""
        sample_04 = """....#..
.......
#......
.......
......#
.......
..#...."""
        self.assertEqual(solution.run(io.StringIO(sample_01)), "1")
        self.assertEqual(solution.run(io.StringIO(sample_02)), "1")
        self.assertEqual(solution.run(io.StringIO(sample_03)), "1")
        self.assertEqual(solution.run(io.StringIO(sample_04)), "1")

        sample_05 = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#"""
        sample_06 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""
        self.assertEqual(solution.run(io.StringIO(sample_05)), "6")
        self.assertEqual(solution.run(io.StringIO(sample_06)), "6")

        sample_07 = """#.###
.##.#
##.##
.#.#.
.##.#"""
        self.assertEqual(solution.run(io.StringIO(sample_07)), "5")

        sample_08 = """#######
#######
#######
#######
#######
#######
#######"""
        self.assertEqual(solution.run(io.StringIO(sample_08)), "196")
