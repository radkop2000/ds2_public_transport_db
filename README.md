# DS2_public_transport

## Requirements:

The project should reasonably utilize database systems:
    PostgreSQL
    Redis
    Cassandra
    MongoDB
    Neo4j

Integrate these queries into a working web application.
    Successful integration of each database system (5 points, 1 point per database)

Demonstrate user interaction with data from each database through the web interface (1 point).

Write brief explanations of how each database is used in the project (1 point)

PostgreSQL was used for storing user accounts and individual buses that are part of this public transport system. Users can create accounts and retrieve their account information.

Cassandra was used for storing user activity logs, bus logs and travel history of users.

Redis was used for storing users active tickets that automatically expire after a set duration and bus locations that should be updated in real time. Users can look up if there are any busses nearby.

MongoDB was used for storing tickets of each user, that can be activated after purchase and will stay in users ticket history even after their expiration.

Neo4j was used for storing information about the network of stops and indivdual bus routes. Users can look up the shortest path between stops.

## Optional extensions.
Design each project block as a microservice (+3 points).