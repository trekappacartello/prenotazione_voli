from flask import Blueprint, jsonify, request
from app.database import get_connection

voli_bp = Blueprint('voli', __name__)

# ── COMPAGNIE ──────────────────────────────────────────

@voli_bp.route('/api/compagnie', methods=['GET'])
def lista_compagnie():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM compagnie")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/compagnie/<int:id>', methods=['GET'])
def dettaglio_compagnia(id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM compagnie WHERE id_compagnia = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result is None:
            return jsonify({"errore": "Compagnia non trovata"}), 404
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

# ── AEROPORTI ──────────────────────────────────────────

@voli_bp.route('/api/aeroporti', methods=['GET'])
def lista_aeroporti():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM aeroporti")
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/aeroporti/<int:id>', methods=['GET'])
def dettaglio_aeroporto(id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM aeroporti WHERE id_aeroporto = %s", (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result is None:
            return jsonify({"errore": "Aeroporto non trovato"}), 404
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

# ── VOLI ───────────────────────────────────────────────

@voli_bp.route('/api/voli', methods=['GET'])
def lista_voli():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        partenza = request.args.get('partenza')
        arrivo = request.args.get('arrivo')
        data = request.args.get('data')

        query = """
            SELECT v.id_volo, v.codice_volo, v.data_partenza, v.data_arrivo,
                   v.posti_disponibili, v.prezzo,
                   c.nome AS compagnia,
                   ap.citta AS citta_partenza, ap.codice_iata AS iata_partenza,
                   aa.citta AS citta_arrivo, aa.codice_iata AS iata_arrivo
            FROM voli v
            JOIN compagnie c ON v.id_compagnia = c.id_compagnia
            JOIN aeroporti ap ON v.id_aeroporto_partenza = ap.id_aeroporto
            JOIN aeroporti aa ON v.id_aeroporto_arrivo = aa.id_aeroporto
            WHERE 1=1
        """
        params = []

        if partenza:
            query += " AND ap.citta LIKE %s"
            params.append(f"%{partenza}%")
        if arrivo:
            query += " AND aa.citta LIKE %s"
            params.append(f"%{arrivo}%")
        if data:
            query += " AND DATE(v.data_partenza) = %s"
            params.append(data)

        cursor.execute(query, params)
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/voli/<int:id>', methods=['GET'])
def dettaglio_volo(id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT v.id_volo, v.codice_volo, v.data_partenza, v.data_arrivo,
                   v.posti_disponibili, v.prezzo,
                   c.nome AS compagnia, c.codice_iata AS iata_compagnia,
                   ap.citta AS citta_partenza, ap.nome AS nome_aeroporto_partenza,
                   ap.codice_iata AS iata_partenza,
                   aa.citta AS citta_arrivo, aa.nome AS nome_aeroporto_arrivo,
                   aa.codice_iata AS iata_arrivo
            FROM voli v
            JOIN compagnie c ON v.id_compagnia = c.id_compagnia
            JOIN aeroporti ap ON v.id_aeroporto_partenza = ap.id_aeroporto
            JOIN aeroporti aa ON v.id_aeroporto_arrivo = aa.id_aeroporto
            WHERE v.id_volo = %s
        """, (id,))
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        if result is None:
            return jsonify({"errore": "Volo non trovato"}), 404
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/voli', methods=['POST'])
def nuovo_volo():
    try:
        dati = request.get_json()
        if not dati.get('codice_volo') or not dati.get('data_partenza'):
            return jsonify({"errore": "Campi obbligatori mancanti"}), 400
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO voli (codice_volo, id_compagnia, id_aeroporto_partenza,
                              id_aeroporto_arrivo, data_partenza, data_arrivo,
                              posti_disponibili, prezzo)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            dati['codice_volo'], dati['id_compagnia'],
            dati['id_aeroporto_partenza'], dati['id_aeroporto_arrivo'],
            dati['data_partenza'], dati['data_arrivo'],
            dati['posti_disponibili'], dati['prezzo']
        ))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"messaggio": "Volo creato"}), 201
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/voli/<int:id>', methods=['PUT'])
def modifica_volo(id):
    try:
        dati = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE voli SET codice_volo=%s, id_compagnia=%s,
                            id_aeroporto_partenza=%s, id_aeroporto_arrivo=%s,
                            data_partenza=%s, data_arrivo=%s,
                            posti_disponibili=%s, prezzo=%s
            WHERE id_volo=%s
        """, (
            dati['codice_volo'], dati['id_compagnia'],
            dati['id_aeroporto_partenza'], dati['id_aeroporto_arrivo'],
            dati['data_partenza'], dati['data_arrivo'],
            dati['posti_disponibili'], dati['prezzo'], id
        ))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"messaggio": "Volo modificato"}), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/voli/<int:id>', methods=['DELETE'])
def elimina_volo(id):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM voli WHERE id_volo = %s", (id,))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"messaggio": "Volo eliminato"}), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

# ── PRENOTAZIONI ───────────────────────────────────────

@voli_bp.route('/api/prenotazioni', methods=['GET'])
def lista_prenotazioni():
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT p.id_prenotazione, p.nome_passeggero, p.cognome_passeggero,
                   p.email, p.data_prenotazione, p.stato,
                   v.codice_volo, v.data_partenza,
                   ap.citta AS citta_partenza,
                   aa.citta AS citta_arrivo
            FROM prenotazioni p
            JOIN voli v ON p.id_volo = v.id_volo
            JOIN aeroporti ap ON v.id_aeroporto_partenza = ap.id_aeroporto
            JOIN aeroporti aa ON v.id_aeroporto_arrivo = aa.id_aeroporto
        """)
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/voli/<int:id>/prenotazioni', methods=['GET'])
def prenotazioni_volo(id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("""
            SELECT * FROM prenotazioni WHERE id_volo = %s
        """, (id,))
        result = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/prenotazioni', methods=['POST'])
def nuova_prenotazione():
    try:
        dati = request.get_json()
        if not dati.get('nome_passeggero') or not dati.get('email'):
            return jsonify({"errore": "Campi obbligatori mancanti"}), 400
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT posti_disponibili FROM voli WHERE id_volo = %s", (dati['id_volo'],))
        volo = cursor.fetchone()
        if volo is None:
            return jsonify({"errore": "Volo non trovato"}), 404
        if volo['posti_disponibili'] <= 0:
            return jsonify({"errore": "Nessun posto disponibile"}), 400
        cursor.execute("""
            INSERT INTO prenotazioni (id_volo, nome_passeggero, cognome_passeggero, email, stato)
            VALUES (%s, %s, %s, %s, 'in_attesa')
        """, (dati['id_volo'], dati['nome_passeggero'], dati['cognome_passeggero'], dati['email']))
        cursor.execute("UPDATE voli SET posti_disponibili = posti_disponibili - 1 WHERE id_volo = %s", (dati['id_volo'],))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"messaggio": "Prenotazione creata"}), 201
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/prenotazioni/<int:id>', methods=['PUT'])
def modifica_prenotazione(id):
    try:
        dati = request.get_json()
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            UPDATE prenotazioni SET stato=%s WHERE id_prenotazione=%s
        """, (dati['stato'], id))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"messaggio": "Prenotazione aggiornata"}), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500

@voli_bp.route('/api/prenotazioni/<int:id>', methods=['DELETE'])
def elimina_prenotazione(id):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id_volo FROM prenotazioni WHERE id_prenotazione = %s", (id,))
        pren = cursor.fetchone()
        if pren is None:
            return jsonify({"errore": "Prenotazione non trovata"}), 404
        cursor.execute("DELETE FROM prenotazioni WHERE id_prenotazione = %s", (id,))
        cursor.execute("UPDATE voli SET posti_disponibili = posti_disponibili + 1 WHERE id_volo = %s", (pren['id_volo'],))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"messaggio": "Prenotazione eliminata"}), 200
    except Exception as e:
        return jsonify({"errore": str(e)}), 500