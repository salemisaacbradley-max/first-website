import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode

class TestHTMLNode(unittest.TestCase):
    def test_props_with_nothing(self):
        node = HTMLNode()
        self.assertEqual(node.props, None)

    def test_props_to_html_eq(self):
        node = HTMLNode(props={"key":"value"})
        node2 = HTMLNode(props={"key":"value"})
        result = node.props_to_html()
        result2 = node2.props_to_html()
        self.assertEqual(result, result2)

    def test_different_props(self):
        node = HTMLNode(props={"key":"value"})
        node2 = HTMLNode(props={"kear":"value"})
        result = node.props_to_html()
        result2 = node2.props_to_html()
        self.assertNotEqual(result, result2)

    def test_props_to_html_different_tags(self):
        node = HTMLNode(tag="alpha", props={"key":"value"})
        node2 = HTMLNode(tag="beta", props={"key":"value"})
        result = node.props_to_html()
        result2 = node2.props_to_html()
        self.assertEqual(result, result2)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_embolden(self):
        node = LeafNode("b", "Excuse you?")
        self.assertEqual(node.to_html(), "<b>Excuse you?</b>")

    def test_itialics(self):
        node = LeafNode("i", "Pisa? Pizza.")
        self.assertEqual(node.to_html(), "<i>Pisa? Pizza.</i>")

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_no_children(self):
        with self.assertRaises(ValueError):
            node = ParentNode("span")
            node.to_html()