from __future__ import annotations
from textnode import text_node_to_html_node, TextNode, TextType
import re

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    nodes_list = []
    for old_node in old_nodes:
        #print(repr(old_node.text))
        sections = old_node.text.split(delimiter)
        if old_node.text_type != TextType.TEXT:
            nodes_list.append(old_node)
        elif len(sections) % 2 == 0:
            raise Exception (f"Unpaired {delimiter}")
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

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    nodes_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            nodes_list.append(old_node)
            continue
        remaining_text = old_node.text
        links = extract_markdown_images(old_node.text)
        if len(links) == 0:
            nodes_list.append(old_node)
            continue
        else:
            for link in links:
                alt_text, target_link = link
                remaining_text = remaining_text.split(f"![{alt_text}]({target_link})", 1)
                if remaining_text[0] != "":
                    nodes_list.append(TextNode(remaining_text[0], TextType.TEXT))
                nodes_list.append(TextNode(alt_text, TextType.IMAGE, target_link))
                remaining_text = remaining_text[1]
        if remaining_text != "":
            nodes_list.append(TextNode(remaining_text, TextType.TEXT))
    return nodes_list 

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    nodes_list = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            nodes_list.append(old_node)
            continue
        remaining_text = old_node.text
        links = extract_markdown_links(old_node.text)
        if len(links) == 0:
            nodes_list.append(old_node)
            continue
        else:
            for link in links:
                alt_text, target_link = link
                remaining_text = remaining_text.split(f"[{alt_text}]({target_link})", 1)
                if remaining_text[0] != "":
                    nodes_list.append(TextNode(remaining_text[0], TextType.TEXT))
                nodes_list.append(TextNode(alt_text, TextType.LINK, target_link))
                remaining_text = remaining_text[1]
        if remaining_text != "":
            nodes_list.append(TextNode(remaining_text, TextType.TEXT))
    return nodes_list 

def text_to_textnodes(text):
    origin_node = [TextNode(text, TextType.TEXT)]
    #print(repr(origin_node.text))
    zelda = split_nodes_link(origin_node)
    imagine = split_nodes_image(zelda)
    embolden = split_nodes_delimiter(imagine, "**", TextType.BOLD)
    italica = split_nodes_delimiter(embolden, "_", TextType.ITALIC)
    anderson = split_nodes_delimiter(italica, "`", TextType.CODE)
    return anderson