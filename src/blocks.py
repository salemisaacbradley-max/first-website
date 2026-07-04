from enum import Enum
import re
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