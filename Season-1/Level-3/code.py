# Welcome to Secure Code Game Season-1/Level-3!

# You know how to play by now, good luck!

import os
from flask import Flask, request

### Unrelated to the exercise -- Starts here -- Please ignore
app = Flask(__name__)
@app.route("/")
def source():
    TaxPayer('foo', 'bar').get_tax_form_attachment(request.args["input"])
    # TaxPayer('foo', 'bar').get_prof_picture(request.args["input"])
### Unrelated to the exercise -- Ends here -- Please ignore

class TaxPayer:

    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.prof_picture = None
        self.tax_form_attachment = None

    # returns the path of an optional profile picture that users can set
    def get_prof_picture(self, path=None):
        # setting a profile picture is optional
        if not path:
            pass

        # defends against path traversal attacks
        if path.startswith('/') or path.startswith('..'):
            return None

        # builds path
        base_dir = os.path.dirname(os.path.abspath(__file__))           # os.path.abspath(__file__): 현재 code.py가 실행되는 절대 경로 
        prof_picture_path = os.path.normpath(os.path.join(base_dir, path))          # 절대 경로에 입력받은 path를 연결
        # normpath: ./../../ 이런 거 한 거까지 반영해서 연결시켜줌

        with open(prof_picture_path, 'rb') as pic:
            picture = bytearray(pic.read())

        # assume that image is returned on screen after this
        return prof_picture_path

    # returns the path of an attached tax form that every user should submit
    def get_tax_form_attachment(self, path=None):
        tax_data = None

        if not path:
            raise Exception("Error: Tax form is required for all users")
   
        with open(path, 'rb') as form:          # 사용자 입력 값 (경로)에 대한 검증 부재
            tax_data = bytearray(form.read())

        # assume that tax data is returned on screen after this
        return path

if __name__ == '__main__':
    app.run(host = "0.0.0.0", port = 40001)