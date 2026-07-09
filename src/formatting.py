import re
from blocks import markdown_to_html_node
import os
from pathlib import Path
def extract_title(markdown):
     if re.match("^# ", markdown):
          header = markdown.split("\n", 1)
          split = header[0].split(" ", 1) 
          return split[1].strip()
     else:
          raise ValueError ("No h1")
     
def generate_page(from_path, template_path, dest_path, basepath):
     print(f"Generating page from {from_path} to {dest_path} using {template_path}")
     with open(from_path, "r") as f:
          mark_con = str(f.read())
     with open(template_path, "r") as t:
          template_con = str(t.read())
     html_file = markdown_to_html_node(mark_con).to_html()
     title = extract_title(mark_con)
     template_con = template_con.replace("{{ Title }}", title)
     template_con = template_con.replace("{{ Content }}", html_file)
     #print(basepath)
     template_con = template_con.replace('href="/', f'href="{basepath}')
     template_con = template_con.replace('src="/', f'src="{basepath}')
     os.makedirs(os.path.dirname(dest_path), exist_ok=True)
     with open(dest_path, "w") as w:
          w.write(template_con)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath): #./content, ./template.html, 
     for entry in os.listdir(dir_path_content):
          if os.path.isfile(os.path.join(dir_path_content, entry)) == True:
               html_replacement = entry.replace(".md", ".html")
               generate_page(os.path.join(dir_path_content, entry), template_path, os.path.join(dest_dir_path, html_replacement), basepath)
          else:
               new_path = os.path.join(dir_path_content, entry)
               
               new_dest_path = os.path.join(dest_dir_path, entry) #ditto
               generate_pages_recursive(new_path, template_path, new_dest_path, basepath)