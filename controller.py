import traceback

from flask import Flask, request, jsonify
from sox.file_info import duration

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
@app.route('/redis/get_active_tickets', methods=['GET'])
def get_active_tickets():
    user_id = request.args.get('user_id', type=int)
    tickets = sm.get('redis').get_active_tickets(user_id)
    return jsonify({"user_id": user_id, "tickets": tickets})

@app.route('/redis/get_nearby_buses', methods=['GET'])
def get_nearby_buses():
    data = request.get_json()
    latitude = data.get('latitude')
    longitude = data.get('longitude')
    radius = data.get('radius')
    buses = sm.get('redis').get_nearby_buses(latitude, longitude, radius)
    return jsonify({"buses": buses})

@app.route('/redis/get_bus_location', methods=['GET'])
def get_bus_location():
    bus_id = request.args.get('bus_id', type=int)
    location = sm.get('redis').get_bus_location(bus_id)
    return jsonify({"bus_id": bus_id, "location": location})

@app.route('/redis/update_bus_location', methods=['POST'])
def update_bus_location():
    data = request.get_json()
    bus_id = data.get('bus_id')
    latitude = data.get('latitude')
    longitude = data.get('longitude')
    sm.get('redis').update_bus_location(bus_id, latitude, longitude)
    return jsonify({"bus_id": bus_id, "latitude": latitude, "longitude": longitude})

# Cassandra
@app.route('/cassandra/get_user', methods=['GET'])
def cassandra_get_user():
    data = request.get_json()
    _id = data.get('id')
    return jsonify({"user": sm.get('cassandra').get_user_by("user_id", _id)})

# MongoDB
@app.route('/mongodb/add_ticket', methods=['POST'])
def mongodb_add_ticket():
    data = request.get_json()
    userid = data.get('user_id')
    duration = data.get('duration')
    ticket_id = sm.get('mongodb').add_ticket(userid, duration)
    return jsonify({"ticket_id": ticket_id})

@app.route('/mongodb/activate_ticket', methods=['POST'])
def mongodb_activate_ticket():
    ticket_id = request.args.get('ticket_id', type=int)
    user_id, duration = sm.get('mongodb').activate_ticket(ticket_id)
    sm.get('redis').activate_ticket(user_id, ticket_id, duration)
    return jsonify({"user_id": user_id, "ticket_id": ticket_id, "duration": duration})

@app.route('/mongodb/get_ticket_history', methods=['GET'])
def mongodb_get_ticket_history():
    user_id = request.args.get('user_id', type=int)
    tickets_cursor = sm.get('mongodb').get_user_tickets(user_id)
    tickets = [
        {**ticket, "ticket_id": int(ticket["ticket_id"])} for ticket in tickets_cursor
    ]
    return jsonify({"user_id": user_id, "tickets": tickets})

# Neo4j
@app.route('/neo4j/get_all_stops', methods=['GET'])
def neo4j_get_all_stops():
    stops = sm.get('neo4j').get_all_stops()
    return jsonify({"stops": stops})

@app.route('/neo4j/get_all_routes', methods=['GET'])
def neo4j_get_all_routes():
    routes = sm.get('neo4j').get_all_routes()
    return jsonify({"routes": routes})

@app.route('/neo4j/get_route_schedule', methods=['GET'])
def neo4j_get_route_schedule():
    route_id = request.args.get('route_id', type=str)
    schedule = sm.get('neo4j').get_route_schedule(route_id)
    return jsonify({"route_id": route_id, "schedule": schedule})

@app.route('/neo4j/find_route_between_stops', methods=['GET'])
def neo4j_find_route_between_stops():
    data = request.get_json()
    start_stop_id = data.get('start')
    end_stop_id = data.get('end')
    route = sm.get('neo4j').find_route_between_stops(start_stop_id, end_stop_id)
    return jsonify(route)

if __name__ == '__main__':
    app.run(debug=False)
