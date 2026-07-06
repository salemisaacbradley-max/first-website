from enum import Enum
from htmlnode import LeafNode

class TextType(Enum):
    TEXT = "plain"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGES = "images"

class TextNode():
    def __init__(self, text="Default Text", text_type=TextType.LINK, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        if self.text == other.text and self.text_type == other.text_type and self.url == other.url:
            return True
        return False
    
    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    
def text_node_to_html_node(text_node: TextNode) -> LeafNode: #takes one text node and returns a leaf node of the appropriate type
    if text_node.text_type not in TextType:
        raise Exception ("Not in TextType")
    if text_node.text_type is TextType.TEXT:
        return LeafNode(None, text_node.text) #This should return a LeafNode with no tag, just a raw text value.
    if text_node.text_type is TextType.BOLD: 
        return LeafNode("b", text_node.text) #This should return a LeafNode with a "b" tag and the text
    if text_node.text_type is TextType.ITALIC: 
        return LeafNode("i", text_node.text) #"i" tag, text
    if text_node.text_type is TextType.CODE: 
        return LeafNode("code", text_node.text) #"code" tag, text
    if text_node.text_type is TextType.LINK: 
        return LeafNode("a", text_node.text, props={"href": text_node.url}) #"a" tag, anchor text, and "href" prop
    if text_node.text_type is TextType.IMAGE: 
        return LeafNode("img", text_node.text, props={"alt": text_node.text, "src": text_node.url}) #