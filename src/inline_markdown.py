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
                nodes_list.append(TextNode(alt_text, TextType.IMAGES, target_link))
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
    embolden = split_nodes_delimiter(origin_node, "**", TextType.BOLD)
    italica = split_nodes_delimiter(embolden, "_", TextType.ITALIC)
    anderson = split_nodes_delimiter(italica, "`", TextType.CODE)
    zelda = split_nodes_link(anderson)
    imagine = split_nodes_image(zelda)
    return imagine