from flask import Flask, request
import oracledb
import os

oracledb.init_oracle_client(lib_dir="/opt/oracle/instantclient_23_26")

app = Flask(__name__)

# Replace with your Oracle details
DB_CONFIG = {""}

@app.route('/save', methods=['POST'])
def save_data():
    # Capture everything from the App
    uid = request.form.get('LABEL_ID')
    model = request.form.get('ASSET_ID')
    ip = request.form.get('IP_ADDRESS')
    mac = request.form.get('MAC_ADDRESS')
    loc = request.form.get('LOCATION')

    try:
        conn = oracledb.connect(**DB_CONFIG)
        cursor = conn.cursor()
        # The 'MERGE' handles both new PDAs and updates to old ones
        sql = """
            MERGE INTO TBL_ITINV_MOBILE_DEVICE p
            USING (SELECT :u as u, :mo as mo, :ip as ip, :ma as ma, :lo as lo FROM dual) src
            ON (p.LABEL_ID = src.u)
            WHEN MATCHED THEN
                UPDATE SET p.ASSET_ID = src.mo, 
                           p.IP_ADDRESS = src.ip, 
                           p.MAC_ADDRESS = src.ma, 
                           p.LOCATION = src.lo, 
                           p.CREATE_DATE = CURRENT_TIMESTAMP
            WHEN NOT MATCHED THEN
                INSERT (LABEL_ID, ASSET_ID, IP_ADDRESS, MAC_ADDRESS,LOCATION) 
                VALUES (src.u, src.mo, src.ip, src.ma, src.lo)
        """
        cursor.execute(sql, u=uid, mo=model, ip=ip, ma=mac, lo=loc)
        conn.commit()
        cursor.close()
        conn.close()
        return "SUCCESS", 200
    except Exception as e:
        print("!!! ORACLE ERROR OCCURRED !!!")
        print(e)  # This will print the ORA-XXXXX error code
        return str(e), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)