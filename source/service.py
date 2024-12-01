# Users Database
database = {
    # ID: Name
    1: "Hashim",
    2: "Taqi"
}

def get_user_from_database(user_id):
    return database.get(user_id)

def set_user_to_database(user_id, value):
    database[user_id] = value