import unittest
from htmlnode import HTMLNode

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