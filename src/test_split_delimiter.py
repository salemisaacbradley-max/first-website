from __future__ import annotations
from textnode import TextNode, TextType
import unittest
from inline_markdown import split_nodes_delimiter

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_code_string(self):
        test_list = [TextNode("This was an `unmitigated` disaster", TextType.TEXT)]
        nodes_list = split_nodes_delimiter(test_list, "`", TextType.CODE)
        self.assertEqual(nodes_list, [TextNode("This was an ", TextType.TEXT), TextNode("unmitigated", TextType.CODE), TextNode(" disaster", TextType.TEXT)])


    def test_embolden(self):
        test_list = [TextNode("This was an **unmitigated** disaster", TextType.TEXT)]
        nodes_list = split_nodes_delimiter(test_list, "**", TextType.BOLD)
        self.assertEqual(nodes_list, [TextNode("This was an ", TextType.TEXT), TextNode("unmitigated", TextType.BOLD), TextNode(" disaster", TextType.TEXT)])



    def test_italics(self):
        test_list = [TextNode("This was an _unmitigated_ disaster", TextType.TEXT)]
        nodes_list = split_nodes_delimiter(test_list, "_", TextType.ITALIC)
        self.assertEqual(nodes_list, [TextNode("This was an ", TextType.TEXT), TextNode("unmitigated", TextType.ITALIC), TextNode(" disaster", TextType.TEXT)])

