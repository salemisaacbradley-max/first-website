class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag  #without tag, raw text
        self.value = value #without value, assumed to have children
        self.children = children #without children, assumed to have value
        self.props = props #dictionary. without props, won't have attributes

    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self):
        carrottop = ""
        if self.props == None:
            return carrottop
        for key in self.props:
            value = self.props[key]
            carrottop += f' {key}="{value}"'
        return carrottop
    
    def __repr__(self):
        return f"HTML Node has the following attributes: {self.tag}, {self.value}, {self.children}, {self.props}"
    
class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value == None:
            raise ValueError
        if self.tag == None:
            return self.value
        else:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"  
       
    def __repr__(self):
        return f"HTML Node has the following attributes: {self.tag}, {self.value}, {self.props}"
    
class ParentNode(HTMLNode):
    def __init__(self, tag, children=None, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        child_block = ""
        if self.tag == None:
            raise ValueError ("No tags")
        if self.children == None:
            raise ValueError ("No children specified")
        else:
            for child in self.children:
                child_block += child.to_html()
            #if child_block 
            return f'<{self.tag}{self.props_to_html()}>{child_block}</{self.tag}>'