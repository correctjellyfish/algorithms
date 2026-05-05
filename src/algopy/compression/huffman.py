from typing import Optional


class HuffmanNode:
    def __init__(self, left: Optional[HuffmanNode], right: Optional[HuffmanNode]):
        self.left = left
        self.right = right
