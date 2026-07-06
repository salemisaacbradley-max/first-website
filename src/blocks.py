from enum import Enum
import re
from textnode import text_node_to_html_node, TextNode, TextType
from inline_markdown import text_to_textnodes
from htmlnode import ParentNode, LeafNode

class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"

def markdown_to_blocks(markdown: str):
    final = []
    blocks = markdown.split("\n\n")
    for block in blocks:
        block = block.strip()
        if block == "":
            continue
        final.append(block)
    return final

def block_to_block_type(block: str):
    #block_types = []
    #for bloque in block:
    if re.match("^#{1,6} ", block): #1-6, what if 7 #s? test idea
            return BlockType.HEADING
    elif block.startswith("```\n") and block.endswith("```"):
            return BlockType.CODE
    elif all(line.startswith(">") for line in block.splitlines()): #wrong. each line must start with >. test idea
            return BlockType.QUOTE
    elif all(line.startswith("- ") for line in block.splitlines()): #wrong each line test idea
            return BlockType.UNORDERED_LIST
    elif re.match("\d\. ", block) and block.startswith("1. "):
        lines = block.split("\n") #wrong each line
        expected = 1
        for line in lines:
            if line.startswith(f"{expected}. "):
                expected += 1
            else:
                return BlockType.PARAGRAPH
        return BlockType.ORDERED_LIST
    else:
            return BlockType.PARAGRAPH
    #return block_types

def text_to_children(text):
    text_nodes = text_to_textnodes(text)
    html_nodes = []
    for text_node in text_nodes:
        html_nodes.append(text_node_to_html_node(text_node))
    return html_nodes

def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)
    children = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.HEADING:
            split_heading = block.split(" ", 1)
            heading_number = len(split_heading[0])
            indent_block = f"h{heading_number}"
            html = text_to_children(split_heading[1])
            html_nodes = ParentNode(indent_block, html)
            children.append(html_nodes)
        elif block_type == BlockType.CODE:
            split_code = block.split("\n")
            code_text = []
            for i in range(1, len(split_code)-1):
                code_text.append(split_code[i]+"\n")
            html = "".join(code_text)
            placeholder_node = TextNode(html, TextType.CODE)
            html_nodes = [text_node_to_html_node(placeholder_node)]
            html_nodes = ParentNode("pre", html_nodes)
            children.append(html_nodes) 
        elif block_type == BlockType.QUOTE:
            if "\n" in block:
                split_quote = block.split("\n")
                quote_lines = []
                for split in split_quote:
                    split_text = split.split(" ", 1)
                    bare_text = split_text[1]
                    bare_text = bare_text.replace("\n", " ")
                    quote_lines.append(bare_text)
                html = " ".join(quote_lines)
                html_nodes = ParentNode("blockquote", text_to_children(html))
                children.append(html_nodes)
            else:
                split_quote = block.split(" ", 1)
                html = split_quote[1]
                html_nodes = ParentNode("blockquote", text_to_children(html))
                children.append(html_nodes)
        elif block_type == BlockType.UNORDERED_LIST:
            unodered = []
            disordered_list = block.split("\n")
            for line in disordered_list:
                split_text = line.split(" ", 1)
                entry = text_to_children(split_text[1])
                subparent = ParentNode("li", entry)
                unodered.append(subparent)
            html = ParentNode("ul", unodered)
            
            children.append(html)
        elif block_type == BlockType.ORDERED_LIST:
            ordered = []
            disordered_list = block.split("\n")
            for line in disordered_list:
                split_text = line.split(" ", 1)
                entry = text_to_children(split_text[1])
                subparent = ParentNode("li", entry)
                ordered.append(subparent)
            html = ParentNode("ol", ordered)
            
            children.append(html)
        else:
            clean_block = block.replace("\n", " ")
            html = ParentNode("p", text_to_children(clean_block))
            children.append(html)
    
    return ParentNode("div", children)
