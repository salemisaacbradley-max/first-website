import unittest
from textnode import TextNode, TextType

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_text_not(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("Is the World Revolving Too?", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_style_not(self):
        node = TextNode("This is a text node", TextType.ITALIC)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertNotEqual(node, node2)

    def test_url_presence(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev/dashboard")
        self.assertNotEqual(node, node2)

    def test_diff_url(self):
        node = TextNode("This is a text node", TextType.BOLD, "https://en.wikipedia.org/wiki/Hooke's_law")
        node2 = TextNode("This is a text node", TextType.BOLD, "https://www.boot.dev/dashboard")
        self.assertNotEqual(node, node2)

if __name__ == "__main__":
    unittest.main()


