from flask import Flask, request , jsonify
import product_dao
from sql_connection import get_sql_connection
# from flask_cors import CORS

app = Flask(__name__)
# CORS(app)

connection = get_sql_connection()

@app.route('/getProducts', methods=['GET'])
def get_products():
    products = product_dao.get_all_products(connection)
    response = jsonify(products)
    response.headers.add('Access-Control-Allow-Origin','*')
    return response

if __name__ == "__main__":
    print("Starting Python Flask Server For Grocery Store Management System")
    app.run(port=5500)