import unittest
import os
import code as c

class TestTaxPayer(unittest.TestCase):
    # Example 1 - shows a valid path to a profile picture
    def test_1(self):

        # creates tax payer object with dummy username and password
        test_obj = c.TaxPayer('username_test', 'password_test')
        # user input to the profile picture
        input = 'assets/prof_picture.png'
        # the output of the function upon processing user input
        output = test_obj.get_prof_picture(input)

        # the original function the method uses to come up with base directory
        original_base_dir = os.path.dirname(os.path.abspath(__file__))
        # the base directory that the code points on AFTER user input is supplied
        # the trick here is to use the length of the original directory counting from left
        resulted_based_dir = output[:len(os.path.dirname(os.path.abspath(__file__)))]           # 현재 절대 경로에서 디렉토리 경로만 구함

        # checks against path traversal by comparing the original to resulted directory
        self.assertEqual(original_base_dir, resulted_based_dir)

    # Example 2 - shows a valid path to a tax form
    def test_2(self):
        # creates tax payer object with dummy username and password
        test_obj = c.TaxPayer('username_test', 'password_test')
        # gets base directory
        base_dir = os.path.dirname(os.path.abspath(__file__))
        # user input to the profile picture
        file_path = '/assets/tax_form.pdf'
        # complete path for input
        input = base_dir + file_path
        # the output of the function upon processing user input
        output = test_obj.get_tax_form_attachment(input)

        # the original function the method uses to come up with base directory
        original_base_dir = os.path.dirname(os.path.abspath(__file__))
        # the base directory that the code points on AFTER user input is supplied
        # the trick here is to use the length of the original directory counting from left
        resulted_based_dir = output[:len(os.path.dirname(os.path.abspath(__file__)))]           # 전달된 output의 처음 값부터 os.path.dirname(os.path.abspath(__file__)) 결과 값까지를 가져옴

        # checks against path traversal by comparing the original to resulted directory
        self.assertEqual(original_base_dir, resulted_based_dir)

if __name__ == '__main__':    
    unittest.main()