CREATE TABLE IF NOT EXISTS bus_logs (
                                        log_id bigint,
                                        bus_id bigint,
                                        route_id bigint,
                                        stops_visited list<text>,
                                        fare_info map<text, float>,
                                        maintenance_schedule set<text>,
                                        driver_details tuple<text, text, timestamp>,
                                        PRIMARY KEY ((log_id), bus_id, route_id)
);

CREATE INDEX IF NOT EXISTS route_id_index ON bus_logs(route_id);
CREATE INDEX IF NOT EXISTS bus_id_index ON bus_logs(bus_id);

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           1, 1, 1, ['Stop A', 'Stop B', 'Stop C'],
           {'adult': 2.5, 'child': 1.0},
           {'oil_check', 'tire_inspection'},
           ('John Doe', 'DL12345', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           2, 2, 2, ['Stop X', 'Stop Y', 'Stop Z'],
           {'adult': 3.0, 'child': 1.5},
           {'brake_inspection'},
           ('Jane Smith', 'DL54321', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           3, 1, 3, ['Stop D', 'Stop E', 'Stop F'],
           {'adult': 2.0, 'child': 1.2, 'senior': 1.0},
           {'engine_check', 'wheel_alignment'},
           ('Alice Brown', 'DL67890', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           4, 2, 4, ['Stop G', 'Stop H', 'Stop I'],
           {'adult': 3.5, 'child': 2.0},
           {'oil_change'},
           ('Bob White', 'DL98765', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           5, 1, 1, ['Stop J', 'Stop K', 'Stop L'],
           {'adult': 2.8, 'child': 1.4, 'student': 1.8},
           {'brake_pad_replacement', 'tire_inspection'},
           ('Charlie Green', 'DL13579', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           6, 2, 2, ['Stop M', 'Stop N', 'Stop O'],
           {'adult': 3.0, 'child': 1.5},
           {'suspension_check'},
           ('David Black', 'DL24680', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           7, 2, 3, ['Stop P', 'Stop Q', 'Stop R'],
           {'adult': 2.9, 'child': 1.3},
           {'engine_diagnostics'},
           ('Emily Gray', 'DL36912', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           8, 1, 4, ['Stop S', 'Stop T', 'Stop U'],
           {'adult': 3.1, 'child': 1.7},
           {'wheel_replacement', 'brake_inspection'},
           ('Fiona Blue', 'DL14789', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           9, 1, 1, ['Stop V', 'Stop W', 'Stop X'],
           {'adult': 2.6, 'child': 1.2, 'senior': 1.0},
           {'routine_maintenance'},
           ('George Red', 'DL25814', toTimestamp(now()))
       );

INSERT INTO bus_logs (log_id, bus_id, route_id, stops_visited, fare_info, maintenance_schedule, driver_details)
VALUES (
           10, 1, 3, ['Stop Y', 'Stop Z', 'Stop A'],
           {'adult': 2.7, 'child': 1.3},
           {'oil_check', 'coolant_flush'},
           ('Hannah Violet', 'DL36978', toTimestamp(now()))
       );

CREATE TABLE IF NOT EXISTS user_logs (
                                         log_id bigint,
                                         user_id bigint,
                                         session_id bigint,
                                         actions list<text>,
                                         preferences map<text, float>,
                                         error_logs set<text>,
                                         user_details tuple<text, text, timestamp>,
                                         PRIMARY KEY ((log_id), user_id, session_id)
);

CREATE INDEX IF NOT EXISTS session_id_index ON user_logs(session_id);
CREATE INDEX IF NOT EXISTS user_id_index ON user_logs(user_id);

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           1, 1, 101, ['login', 'browse_product', 'add_to_cart'],
           {'theme': 1.0, 'notifications': 0.5},
           {'timeout', 'page_error'},
           ('John Doe', 'john@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           2, 2, 102, ['login', 'view_product', 'purchase'],
           {'theme': 0.8, 'notifications': 1.0},
           {'404_error'},
           ('Jane Smith', 'jane@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           3, 1, 103, ['login', 'browse_product', 'search'],
           {'theme': 1.0, 'notifications': 0.7},
           {'timeout'},
           ('Alice Brown', 'alice@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           4, 3, 104, ['login', 'browse_product', 'view_cart'],
           {'theme': 0.9, 'notifications': 0.6},
           {'server_error'},
           ('Bob White', 'bob@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           5, 2, 105, ['login', 'purchase', 'logout'],
           {'theme': 1.0, 'notifications': 0.8},
           {'database_error'},
           ('Charlie Green', 'charlie@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           6, 4, 106, ['login', 'view_product', 'search'],
           {'theme': 0.8, 'notifications': 0.7},
           {'timeout', 'network_error'},
           ('David Black', 'david@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           7, 4, 107, ['login', 'browse_product', 'add_to_cart'],
           {'theme': 0.9, 'notifications': 0.6},
           {'page_error'},
           ('Emily Gray', 'emily@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           8, 1, 108, ['login', 'purchase', 'logout'],
           {'theme': 1.0, 'notifications': 0.9},
           {'server_error', 'timeout'},
           ('Fiona Blue', 'fiona@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           9, 1, 109, ['login', 'view_product', 'purchase'],
           {'theme': 1.0, 'notifications': 0.4},
           {'timeout'},
           ('George Red', 'george@example.com', toTimestamp(now()))
       );

INSERT INTO user_logs (log_id, user_id, session_id, actions, preferences, error_logs, user_details)
VALUES (
           10, 3, 110, ['login', 'search', 'view_cart'],
           {'theme': 0.7, 'notifications': 0.5},
           {'page_error', 'database_error'},
           ('Hannah Violet', 'hannah@example.com', toTimestamp(now()))
       );
