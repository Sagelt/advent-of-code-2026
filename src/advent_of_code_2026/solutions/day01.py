from . import aocsolution
import typing
import unittest
import io
from rich import print

class Solution01a(aocsolution.AoCSolution):

    def run(self, input: typing.IO.readable) -> str:
        ids = {}
        for line in input:
            id = int(line)
            ids[id] = ids.get(id, 0) + 1
        id_counts = list(ids.items())
        id_counts.sort(key=lambda pair: pair[1])
        # print(id_counts)
        # print(f"Three most common IDs are: [bold]{id_counts[-1][0]} {id_counts[-2][0]} {id_counts[-3][0]}[/]")
        return  str(id_counts[-1][0] * id_counts[-2][0] * id_counts[-3][0])

class Solution01b(aocsolution.AoCSolution):

    def run(self, input: typing.IO.readable) -> str:
        ids = {}
        for line in input:
            id = int(line)
            ids[id] = ids.get(id, 0) + 1
        id_counts = list(ids.items())
        id_counts.sort(key=lambda pair: pair[1])
        return str(id_counts[0][0] * id_counts[1][0] * id_counts[2][0])

class Solution01Tests(unittest.TestCase):

    def test_sample_input_a(self):
        solution = Solution01a()
        input = io.StringIO("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""")
        result = solution.run(input)
        self.assertEqual(result, "186276")

    def test_sample_input_b(self):
        solution = Solution01b()
        input = io.StringIO("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""")
        result = solution.run(input)
        self.assertEqual(result, "193050")
