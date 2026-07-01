from __future__ import annotations
from textnode import text_node_to_html_node, TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    nodes_list = []
    for old_node in old_nodes:
        sections = old_node.text.split(delimiter)
        if len(sections) % 2 == 0:
            raise Exception (f"Unpaired {delimiter}")
        if old_node.text_type != TextType.TEXT:
            nodes_list.append(old_node)
        else:
            for i in range(len(sections)):
                if i % 2 == 0:
                    if sections[i] == "":
                        continue
                    nodes_list.append(TextNode(sections[i], TextType.TEXT))
                else:
                    nodes_list.append(TextNode(sections[i], text_type))
    return nodes_list
    
def extract_markdown_images(text):
    matches = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

def extract_markdown_links(text):
    matches = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return matches

