from . import aocsolution
import typing
import unittest
import io

def build_distances() -> dict:
    colors = "roygbv"
    double_colors = colors + colors
    distances = dict()
    for start_color in colors:
        for end_color in colors:
            start_index = double_colors.find(start_color)
            distance = double_colors.find(end_color, start_index) - start_index
            if start_color not in distances:
                distances[start_color] = dict()
            if start_color == end_color:
                distances[start_color][end_color] = 6
            else:
                distances[start_color][end_color] = distance
    return distances

class Solution02a(aocsolution.AoCSolution):

    def __init__(self):
        self.distances = build_distances()

    def run(self, input: typing.IO.readable) -> str:
        instructions = input.read()
        distance = 0
        current_color = 'r'
        for instruction in instructions:
            if instruction == "\n":
                break
            step_distance = self.distances[current_color][instruction]
            distance += step_distance
            # print(f"Traveling from {current_color} to {instruction} for distance {step_distance}")
            current_color = instruction
        return str(distance)

class Solution02b(aocsolution.AoCSolution):

    def __init__(self):
        self.distances = build_distances()

    def run(self, input: typing.IO.readable) -> str:
        instructions = list(input.read().rstrip())
        longest_path = list()
        longest_path.append('r')
        current_color = longest_path[0]
        distance = 0

        while instructions:
            available_colors = set(instructions)
            # print(f"Available colors: {instructions}")
            next_distances = self.distances[current_color]
            available_distances = sorted(
                (item for item in next_distances.items() if item[0] in available_colors),
                key=lambda item: item[1]
            )
            next_color = available_distances[-1][0]
            travel_distance = available_distances[-1][1]
            distance += travel_distance
            # print(f"Chose next color {next_color} adding distance {travel_distance} for new total distance {distance}")
            longest_path.append(next_color)
            instructions.remove(next_color)
            current_color = next_color

        # print(f"Longest path: {longest_path}")
        return str(distance)

class Solution02Tests(unittest.TestCase):

    def test_distances(self):
        distances = build_distances()
        self.assertEqual(distances['r']['o'], 1)
        self.assertEqual(distances['r']['r'], 6)

    def test_day02a_sample_input(self):
        solution = Solution02a()
        self.assertEqual(solution.run(io.StringIO("roygbv")), "11")
        self.assertEqual(solution.run(io.StringIO("vbgyor")), "30")
        self.assertEqual(solution.run(io.StringIO("vvvvvv")), "35")
        self.assertEqual(solution.run(io.StringIO("rvvvbg")), "33")

    def test_day02b_sample_input(self):
        solution = Solution02b()
        self.assertEqual(solution.run(io.StringIO("vrvbvg")), "33")
        self.assertEqual(solution.run(io.StringIO("groovyyoyo")), "55")
        self.assertEqual(solution.run(io.StringIO("roygbvroygbvroygbv")), "103")
