from flask import Blueprint, render_template, request, session
from lab5 import db_connect, db_close

lab6 = Blueprint('lab6', __name__)


@lab6.route('/lab6/')
def main():
    return render_template('lab6/lab6.html', login=session.get('login'))


@lab6.route('/lab6/json-rpc-api/', methods=['POST'])
def api():
    data = request.get_json(silent=True)
    id = data.get('id') if isinstance(data, dict) else None

    def error(code, message):
        return {
            'jsonrpc': '2.0',
            'error': {
                'code': code,
                'message': message
            },
            'id': id
        }

    if not isinstance(data, dict) or data.get('jsonrpc') != '2.0':
        return error(-32600, 'Invalid Request')

    method = data.get('method')

    if method == 'info':
        conn, cur = db_connect()

        cur.execute("SELECT * FROM offices ORDER BY number;")
        offices = cur.fetchall()

        db_close(conn, cur)

        return {
            'jsonrpc': '2.0',
            'result': offices,
            'id': id
        }

    if method not in ('booking', 'cancellation'):
        return error(-32601, 'Method not found')

    login = session.get('login')

    if not login:
        return error(-32001, 'Unauthorized')

    office_number = data.get('params')

    if type(office_number) is not int or not 1 <= office_number <= 10:
        return error(-32602, 'Invalid office number')

    conn, cur = db_connect()

    cur.execute("SELECT * FROM offices WHERE number=%s FOR UPDATE;",
                (office_number,))
    office = cur.fetchone()

    if not office:
        db_close(conn, cur)
        return error(-32602, 'Invalid office number')

    if method == 'booking':
        if office['tenant'] != '':
            db_close(conn, cur)
            return error(-32002, 'Already booked')

        cur.execute("UPDATE offices SET tenant=%s WHERE number=%s;",
                    (login, office_number))

    if method == 'cancellation':
        if office['tenant'] == '':
            db_close(conn, cur)
            return error(-32003, 'Office is free')

        if office['tenant'] != login:
            db_close(conn, cur)
            return error(-32004, 'Not your office')

        cur.execute("UPDATE offices SET tenant='' WHERE number=%s;",
                    (office_number,))

    db_close(conn, cur)

    return {
        'jsonrpc': '2.0',
        'result': 'success',
        'id': id
    }