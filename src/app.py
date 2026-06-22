from flask import Flask
from src.exception import CustmeException
import os,sys
from src.logger import logging


app = Flask(__name__)


@app.route('/', methods=['GET' ,'POST'])
def index():
    try:
        raise Exception("We are testing ourt custome file")
    except Exception as e:
        abc = CustmeException(e, sys)
        logging.info(abc.error_message)
        return "Welcome to Enginering wala "
    

if __name__== "__main__":
    app.run(debug=True)
