from textnode import TextType
from textnode import TextNode
import os
import shutil
from formatting import generate_page, generate_pages_recursive
import sys
dir_path_public = "docs"
def copy_to_public(src, dst):
    directory_path_destination = dst #"./public"
    directory_path_src = src #"./static"
        
    if not os.path.exists(directory_path_destination):
        os.mkdir(directory_path_destination)
    for content in os.listdir(directory_path_src):
            joined_source = os.path.join(directory_path_src, content)
            joined_path = os.path.join(directory_path_destination, content)
            if os.path.isfile(joined_source):
                shutil.copy(joined_source, joined_path)
            elif os.path.isdir(joined_source):
                copy_to_public(joined_source, joined_path)

def main():
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    else:
        basepath = "/"
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)
    os.mkdir(dir_path_public)
    copy_to_public("./static", dir_path_public)
    generate_pages_recursive("./content", "./template.html", dir_path_public, basepath)


main()