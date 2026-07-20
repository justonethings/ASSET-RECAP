from flask import Flask, request
import oracledb

app = Flask(__name__)
@app.route('/save', methods=['POST'])
def save_data():
    # Print exactly what the PDA sent
    print(f"Data Received: {request.form}") 
    
    # Temporarily comment out the Oracle part to see if the app gets 'SUCCESS'
    return "SUCCESS", 200