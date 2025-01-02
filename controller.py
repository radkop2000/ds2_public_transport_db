import traceback

from flask import Flask, request, jsonify

from service_manager import ServiceManager

app = Flask(__name__)
sm = ServiceManager()


# PostgreSQL
@app.route('/postgresql/create_user', methods=['POST'])
def postgresql_create_user():
    data = request.get_json()

    email = data.get('email')
    password = data.get('password')
    name = data.get('name')
    surname = data.get('surname')
    new_id = sm.get('postgresql').create_user(email, password, name, surname)
    return jsonify({"id": new_id})


# Redis
@app.route('/postgresql/get_active_tickets', methods=['GET'])
def get_active_tickets():
    user_id = request.args.get('user_id', type=int)
    tickets = sm.get('redis').get_active_tickets(user_id)
    return jsonify({"user_id": user_id, "tickets": tickets})

# Cassandra
@app.route('/cassandra/get_user', methods=['GET'])
def cassandra_get_user():
    data = request.get_json()
    _id = data.get('id')
    return jsonify({"user": sm.get('cassandra').get_user_by("user_id", _id)})

# MongoDB

# Neo4j


if __name__ == '__main__':
    app.run(debug=False)
