import unittest 
from formatting import extract_title
class TestFormatting(unittest.TestCase):
    def test_extract_title(self):
        title = extract_title("# Hello World by Caine \n You look convoluted")
        self.assertEqual(title, "Hello World by Caine")

    def test_no_regex_match_extract_title(self):
        with self.assertRaises(ValueError) as context:
            
            title = extract_title("Please # Hello World by Caine \n You look convoluted")
        self.assertEqual(str(context.exception), "No h1")

    def test_not_match_extract_title(self):
        title = extract_title("# Hello World by Caine \n You look convoluted")
        self.assertNotEqual(title, " Hello World by Caine ")