import re
from blocks import markdown_to_html_node
import os
def extract_title(markdown):
     if re.match("^# ", markdown):
          header = markdown.split("\n", 1)
          split = header[0].split(" ", 1) 
          return split[1].strip()
     else:
          raise ValueError ("No h1")
     
def generate_page(from_path, template_path, dest_path):
     print(f"Generating page from {from_path} to {dest_path} using {template_path}")
     with open(from_path, "r") as f:
          mark_con = str(f.read())
     with open(template_path, "r") as t:
          template_con = str(t.read())
     html_file = markdown_to_html_node(mark_con).to_html()
     title = extract_title(mark_con)
     template_con = template_con.replace("{{ Title }}", title)
     template_con = template_con.replace("{{ Content }}", html_file)
     os.makedirs(os.path.dirname(dest_path), exist_ok=True)
     with open(dest_path, "w") as w:
          w.write(template_con)
     