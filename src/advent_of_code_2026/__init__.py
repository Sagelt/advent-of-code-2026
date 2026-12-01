import argparse
import datetime
import unittest
from .solutions import *
from rich import print

parser = argparse.ArgumentParser()
parser.add_argument('filename', nargs='?', default=None)
parser.add_argument('-d', '--day', type=int, default=datetime.datetime.today().day)
parser.add_argument('--b', action=argparse.BooleanOptionalAction)

def main() -> None:
    args = parser.parse_args()
    print(":christmas_tree: [bold][green]Advent[/] [red]of[/] [green]Code[/] [red]2026[/][/] :christmas_tree:")

    all_solutions = dict([(cls.__name__, cls) for cls in  solutions.aocsolution.AoCSolution.__subclasses__()])
    print (f"Found {len(all_solutions)} solutions")
    solution_to_run_name = f'Solution{args.day:02}'
    if args.b:
        solution_to_run_name += 'b'
    else:
        solution_to_run_name += 'a'
    solution_to_run = all_solutions[solution_to_run_name]

    if args.filename:
        print(f":santa_claus_dark_skin_tone: [bold]Running solution for day {args.day} on {args.filename}[/]")
        with open(args.filename) as f:
            result = solution_to_run().run(f)
            print(f':wrapped_gift: Result: [bold green]{result}[/]')
    else:
        print(f":sled: [bold]Running tests for day {args.day}[/]")
        module_to_test = solution_to_run.__module__
        test_execution_name = f"advent_of_code_2026_day_{args.day:02}"
        unittest.main(module=module_to_test, argv=[test_execution_name])            
    
