from __future__ import annotations
from textnode import TextNode, TextType
import unittest
from inline_markdown import split_nodes_delimiter, text_to_textnodes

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

    def test_text_to_textnodes(self):
        input = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        nodes = text_to_textnodes(input)
        self.assertListEqual(nodes, [
            TextNode("This is ", TextType.TEXT),
            TextNode("text", TextType.BOLD),
            TextNode(" with an ", TextType.TEXT),
            TextNode("italic", TextType.ITALIC),
            TextNode(" word and a ", TextType.TEXT),
            TextNode("code block", TextType.CODE),
            TextNode(" and an ", TextType.TEXT),
            TextNode("obi wan image", TextType.IMAGES, "https://i.imgur.com/fJRm4Vk.jpeg"),
            TextNode(" and a ", TextType.TEXT),
            TextNode("link", TextType.LINK, "https://boot.dev"),
        ])