from abc import ABC, abstractmethod
import typing
import unittest

class AoCSolution(ABC):

    @abstractmethod
    def run(self, input: typing.IO.readable) -> str:
        pass
