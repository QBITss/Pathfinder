from re import search
from dataclasses import dataclass

@dataclass
class Regex:
    regex: str

    def __init__(self, regex: str):
        self.regex = regex

    def __str__(self):
        return f"The regex held by this object is {self.regex}"

    def checkString(self, string: str) -> bool:
        isMatch = False

        if search(self.regex, string):
            isMatch = True

        return isMatch
