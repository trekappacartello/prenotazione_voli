import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="gateway01.eu-central-1.prod.aws.tidbcloud.com",
        port=4000,
        user="2MKG2td6U3tXGNZ.root",
        password="4bjXatKtPq8k2Ayh",
        database="Prenotazione_Voli",
        ssl_ca="/etc/ssl/certs/ca-certificates.crt",
        ssl_verify_cert=True
    )