import unittest
from blocks import markdown_to_blocks, block_to_block_type, BlockType

class TestBlocks(unittest.TestCase):

    def test_markdown_to_blocks(self):
            md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
            blocks = markdown_to_blocks(md)
            self.assertEqual(
                blocks,
                [
                    "This is **bolded** paragraph",
                    "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                    "- This is a list\n- with items",
                ],
            )

    def test_block_to_block_type_heading(self):
          block_type = block_to_block_type("###### TypeHero")                                  
          self.assertEqual(block_type, BlockType.HEADING)

    def test_block_to_block_code(self):
        block =  block_to_block_type("```\nl33t gam3r```")
        self.assertEqual(block, BlockType.CODE)

    def test_block_to_block_type_quote(self):
        block = block_to_block_type(">there once was a man from Nantucket\n>the rest of the limerick")
        self.assertEqual(block, BlockType.QUOTE)

    def test_block_to_block_type_unordered(self):
        block = block_to_block_type("- I'm running out of clever\n- ideas")
        self.assertEqual(block, BlockType.UNORDERED_LIST)

    def test_block_to_block_type_ordered(self):
        block = block_to_block_type("1. Why\n2. That is the question")
        self.assertEqual(block, BlockType.ORDERED_LIST)

    def test_block_to_block_type_para(self):
        block = block_to_block_type("fvcbzjxnhbtrybvx")
        self.assertEqual(block, BlockType.PARAGRAPH)