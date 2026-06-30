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