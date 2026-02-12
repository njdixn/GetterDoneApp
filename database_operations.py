"""
DATABASE.PY - Business Logic Layer
==================================
This file handles ALL database operations.
It knows NOTHING about the GUI - no tkinter imports!

Think of this as the "WHAT" - what data operations can we perform?
The GUI will be the "HOW" - how do we show this to the user?
"""

import sqlite3

# Database filename - stored at module level for easy access
DATABASE_NAME = 'chores.db'


def create_database():
    """
    Initialize the database and create the chores table if it doesn't exist.
    
    This should be called when the application starts.
    It's safe to call multiple times - CREATE TABLE IF NOT EXISTS won't error.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Chores (
            chore_id INTEGER PRIMARY KEY AUTOINCREMENT,
            chore_name TEXT NOT NULL,
            status TEXT NOT NULL,
            chore_type TEXT NOT NULL,
            successor TEXT,
            predecessor TEXT,
            assigned_date DATE NOT NULL, 
            due_date DATE NOT NULL, 
            estimated_duration DECIMAL NOT NULL,
            frequency TEXT NOT NULL,
            repeat_on TEXT NOT NULL,
            actual_date DATE,
            actual_time TIME,
            actions TEXT,
            notes TEXT,
            location_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (location_id) REFERENCES location(location_id),
            FOREIGN KEY (user_id) REFERENCES Users(user_id)
        );
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            first_name TEXT NOT NULL,
            last_name TEXT NOT NULL,
            availability INTEGER NOT NULL,
            user_type TEXT NOT NULL
        );
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Stats (
            stats_id INTEGER PRIMARY KEY AUTOINCREMENT,
            total_minutes DECIMAL NOT NULL,
            total_hours DECIMAL NOT NULL,
            average_hours DECIMAL NOT NULL,
            fairness_percent DECIMAL NOT NULL, 
            availability_percent DECIMAL NOT NULL, 
            location_percent DECIMAL NOT NULL, 
            location_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (location_id) REFERENCES location(location_id),
            FOREIGN KEY (user_id) REFERENCES Users(user_id)
        );
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS Locations (
            location_id INTEGER PRIMARY KEY AUTOINCREMENT,
            in_out INTEGER NOT NULL,
            site TEXT NOT NULL,
            location TEXT NOT NULL
        );
    ''')

    conn.commit()
    conn.close()


def add_user(first_name, last_name, availability, user_type):
    """
    Add a new user to the database.
    
    Parameters:
        first_name (str):   User's first name (required)
        last_name (str):    User's last name (required)
        availability (int): User's minytes availability weekly (required)
        user_type (str):    User's complexity of chores type by child/teenager/adult (required)
            
    Returns:
        int: The ID of the newly created user
    
    Business Rule: first_name, last_name, availability, user_type are required (enforced by caller)
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO users (first_name, last_name, availability, user_type)
        VALUES (?, ?, ?, ?)
    ''', (first_name, last_name, availability, user_type))
    
    # Get the ID of the user we just created
    user_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    
    return user_id

def add_location(in_out, site, location):
    """
    Add a new location to the database.
    
    Parameters:
        in_out (str):   Inside or Outside (required)
        site (str):     Site name (required)
        location (str): Location name (required)
            
    Returns:
        int: The Location_id of the newly created location
    
    Business Rule: in_out, site, location are required (enforced by caller)
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO Locations (in_out, site, location)
        VALUES (?, ?, ?)
    ''', (in_out, site, location))
    
    # Get the ID of the location we just created
    location_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    
    return location_id

def add_chore(chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id):
    """
    Add a new chore to the database.
    
    Parameters:
        chore_name (str):  Chore task (Required)
        status (str):       Chore's cosed or active status (Required)
        chore_type (str):   Chore's type for child/teenager/adult (Required)
        successor (str):    Chore task that needs to be completed before this chore (Optional)
        predecessor (str):  Chore task that needs to be completed after this chore (Optional)
        assigned_date (date):   Chore's assigned date (Required)
        due_date (date):        Chore's due date (Required)
        estimated_duration (decimal): Chore's estimated time for completion (Required)
        frequency (str):    Chore's recurring frequency (Required)
        repeat_on (str):    Chore's day it should repeat on (Required)
        actual_date (date): Chore's actual completion date (Optional)
        actual_time (time): Chore's actual completion time (Optional)
        actions (str):      Chore actions to be taken before action can be complete (Optional)
        notes (str):        Chore notes as needed (Optional)
        location_id (int):  Chore's location id (Required)
        user_id (int):      Chore assigned to id (Required)

    Returns:
        int: The chore_id of the newly created chore
    
    Business Rule: Chore_name, status, chore_type, assigned_date, due_date, estimated_duration, frequency, repeat_on, location_id and user_id are required (enforced by caller)
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO Chores (chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id))
    
    # Get the ID of the chore we just created
    chore_id = cursor.lastrowid
    
    conn.commit()
    conn.close()
    
    return chore_id



def get_all_users():
    """
    Retrieve all users from the database, sorted by first name.
    
    Returns:
        list of tuples: Each tuple contains 
            (id, first_name, last_name, availability, user_type)
        Example: [(1, 'John', 'Doe', 240, 'Adult'), 
                  (2, 'Jane', 'Smith', 120, 'Teenager')]
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT user_id, first_name, last_name, availability, user_type
        FROM Users 
        ORDER BY first_name
    ''')
    
    users = cursor.fetchall()
    conn.close()
    
    return users

def get_all_locations():
    """
    Retrieve all locations from the database, sorted by in_out, site, location.
    
    Returns:
        list of tuples: Each tuple contains 
            (location_id, in_out, site, location)
        Example: [(1, 'Inside', 'House', 'Living room'), 
                  (2, 'Outside', 'Land', 'Garden')]
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT location_id, in_out, site, location
        FROM Locations 
        ORDER BY in_out, site, location
    ''')
    
    location = cursor.fetchall()
    conn.close()
    
    return location

def get_all_open_chores():
    """
    Retrieve all chores from the database, sorted by first name.
    
    Returns:
        list of tuples: Each tuple contains 
            (chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, 
             estimated_duration, frequency, repeat_on, actual_date, actual_time, in_out, site, location, user_id)

        Example: [(1, 'Dishes',  'Open - Late', 'Teenager', '', 'Gather all dishes', date(2025, 12, 1), date(2025, 12, 5), 
                  '30', 'Weekly', 'Fridays',  '',               '',               1, 1, 5, 1), 

                 (2, 'Laundry', 'Closed',      'Adult',    '', '',                  date(2025, 12, 1), date(2025, 12, ), 
                  '5',  'Weekly', 'Saturdays', date(2025, 12, ), time(14, 30, 0), 1, 1, 6, 2)]
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT 
            c.chore_id, c.chore_name, c.status, c.chore_type, c.successor,
            c.predecessor, c.assigned_date, c.due_date, c.estimated_duration, 
            c.frequency, c.repeat_on, c.actual_date, c.actual_time, c.actions,
            c.notes, u.first_name, l.location, l.in_out, l.site
        FROM Chores AS c
        INNER JOIN Users AS u 
            ON c.user_id = u.user_id
        INNER JOIN Locations AS l 
            ON c.location_id = l.location_id
        WHERE status = 'Open' OR status = 'Open - Late'
        ORDER BY c.status
    ''')
    
    chores = cursor.fetchall()
    conn.close()
    
    return chores

def get_all_completed_chores():
    """
    Retrieve all chores from the database, sorted by first name.
    
    Returns:
        list of tuples: Each tuple contains 
            (chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, in_out, site, location, user_id)

        Example: [(1, 'Dishes',  'Open - Late', 'Teenager', '', 'Gather all dishes', date(2025, 12, 1), date(2025, 12, 5), 
                  '30', 'Weekly', 'Fridays',  '',               '',               'Fill up the soap container','Knifes in the second drawer', 1, 1, 5, 1), 

                 (2, 'Laundry', 'Closed',      'Adult',    '', '',                  date(2025, 12, 1), date(2025, 12, ), 
                  '5',  'Weekly', 'Saturdays', date(2025, 12, ), time(14, 30, 0), 'Gather all cloths','no softener on the towels',            1, 1, 6, 2)]
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT
            c.chore_id, c.chore_name, c.status, c.chore_type, c.successor,
            c.predecessor, c.assigned_date, c.due_date, c.estimated_duration,
            c.frequency, c.repeat_on, c.actual_date, c.actual_time, c.actions,
            c.notes, u.first_name, l.location, l.in_out, l.site
        FROM chores AS c
        LEFT JOIN users AS u 
            ON c.user_id = u.user_id
        LEFT JOIN locations AS l 
            ON c.location_id = l.location_id
        WHERE c.status = 'Complete'
        ORDER BY c.actual_date DESC
    ''')
    
    chores = cursor.fetchall()
    conn.close()
    
    return chores



def get_user_by_id(user_id):
    """
    Retrieve a single user's complete information by their user_id.
    
    Parameters:
        user_id (int): The unique user_id of the user to retrieve
    
    Returns:
        tuple or None: (user_id, first_name, last_name, availability, user_type) if found, None if not found
    
    This includes ALL fields, used for detailed views and editing.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM Users WHERE user_id = ?', (user_id,))
    users = cursor.fetchone()
    
    conn.close()
    
    return users

def get_location_by_id(location_id):
    """
    Retrieve a single location's complete information by their location_id.
    
    Parameters:
        location_id (int): The unique location_id of the location to retrieve
    
    Returns:
        tuple or None: (location_id, in_out, site, location) if found, None if not found
    
    This includes ALL fields, used for detailed views and editing.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM Locations WHERE location_id = ?', (location_id,))
    location = cursor.fetchone()
    
    conn.close()
    
    return location

def get_chore_by_id(chore_id):
    """
    Retrieve a single chore's complete information by their chore_id.
    
    Parameters:
        chore_id (int): The unique chore_id of the chore to retrieve
    
    Returns:
        tuple or None: (Chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, 
        estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id) 
        if found, None if not found
    
    This includes ALL fields, used for detailed views and editing.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM Chores WHERE chore_id = ?', (chore_id,))
    chores = cursor.fetchone()
    
    conn.close()
    
    return chores



def update_user(user_id, first_name, last_name, availability, user_type):
    """
    Update an existing user's information.
    
    Parameters:
        user_id (int): The user_id of the user to update
        first_name (str): New first name
        last_name (str): New last name
        availability (decimal): New availability
        user_type (str): New type 
    
    Returns:
        bool: True if the update was successful, False if user not found
    
    Business Rule: All fields are updated - this is a complete replacement,
                   not a partial update.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE Users 
        SET first_name=?, last_name=?, availability=?, user_type=?
        WHERE user_id=?
    ''', (first_name, last_name, availability, user_type, user_id))
    
    # Check if any row was actually updated
    rows_affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return rows_affected > 0

def update_location(location_id, in_out, site, location):
    """
    Update an existing location's information.
    
    Parameters:
        location_id (int): The location_id of the location to update
        in_out (str): New Inside/Outside value
        site (str): New site name
        location (str): New location name
    
    Returns:
        bool: True if the update was successful, False if location not found
    
    Business Rule: All fields are updated - this is a complete replacement,
                   not a partial update.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE Locations
        SET in_out=?, site=?, location=?
        WHERE location_id=?
    ''', (in_out, site, location,location_id))
    
    # Check if any row was actually updated
    rows_affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return rows_affected > 0

def update_chore(chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id):
    """
    Update an existing chore's information.
    
    Parameters:
        chore_name (str):  Chore task (Required)
        status (str):       Chore's cosed or active status (Required)
        chore_type (str):   Chore's type for child/teenager/adult (Required)
        successor (str):    Chore task that needs to be completed before this chore (Optional)
        predecessor (str):  Chore task that needs to be completed after this chore (Optional)
        assigned_date (date):   Chore's assigned date (Required)
        due_date (date):        Chore's due date (Required)
        estimated_duration (decimal): Chore's estimated time for completion (Required)
        frequency (str):    Chore's recurring frequency (Required)
        repeat_on (str):    Chore's day it should repeat on (Required)
        actual_date (date): Chore's actual completion date (Optional)
        actual_time (time): Chore's actual completion time (Optional)
        actions (str):      Chore actions to be taken before action can be complete (Optional)
        notes (str):        Chore notes as needed (Optional)
        location_id (int):  Chore's location id (Required)
        user_id (int):      Chore assigned to id (Required)
    
    Returns:
        bool: True if the update was successful, False if chore not found
    
    Business Rule: All fields are updated - this is a complete replacement,
                   not a partial update.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE Chores 
        SET chore_name=?, status=?, chore_type=?, successor=?, predecessor=?, assigned_date=?, due_date=?, estimated_duration=?, frequency=?, repeat_on=?, actual_date=?, actual_time=?, actions=?, notes=?, location_id=?, user_id=?
        WHERE chore_id=?
    ''', (chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id, chore_id))
    
    # Check if any row was actually updated
    rows_affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return rows_affected > 0



def delete_user(user_id):
    """
    Delete a user from the database.
    
    Parameters:
        user_id (int): The user_id of the user to delete
    
    Returns:
        bool: True if the user was deleted, False if user not found
    
    Warning: This is permanent! The GUI should confirm before calling this.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM Users WHERE user_id = ?', (user_id,))
    
    # Check if any row was actually deleted
    rows_affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return rows_affected > 0

def delete_location(location_id):
    """
    Delete a location from the database.
    
    Parameters:
        location_id (int): The location_id of the location to delete
    
    Returns:
        bool: True if the location was deleted, False if location not found
    
    Warning: This is permanent! The GUI should confirm before calling this.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM Locations WHERE location_id = ?', (location_id,))
    
    # Check if any row was actually deleted
    rows_affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return rows_affected > 0

def delete_chore(chore_id):
    """
    Delete a chore from the database.
    
    Parameters:
        chore_id (int): The chore_id of the chore to delete
    
    Returns:
        bool: True if the chore was deleted, False if chore not found
    
    Warning: This is permanent! The GUI should confirm before calling this.
    """
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM Chores WHERE chore_id = ?', (chore_id,))
    
    # Check if any row was actually deleted
    rows_affected = cursor.rowcount
    
    conn.commit()
    conn.close()
    
    return rows_affected > 0



def validate_user_data(first_name, last_name, availability, user_type):
    """
    Validate that required fields are present.
    
    Parameters:
        first_name (str): First name to validate
        last_name (str): Last name to validate
        availability (decimal): availability to validate
        user_type (str): user_type to validate

    
    Returns:
        tuple: (is_valid, error_message)
               is_valid is True if data is valid, False otherwise
               error_message is empty string if valid, error description if invalid
    
    Business Rules:
        - First name is required and cannot be empty/whitespace
        - Last name is required and cannot be empty/whitespace
        - Availability is required and cannot be empty/whitespace
        - User_type is required and cannot be empty/whitespace

    """
    # Strip whitespace and check if empty
    if not first_name or not first_name.strip():
        return False, "First name is required"
    
    if not last_name or not last_name.strip():
        return False, "Last name is required"
    
    if not user_type or not user_type.strip():
        return False, "Type is required"
        
    # All validation passed
    return True, ""

def validate_location_data(in_out, site, location):
    """
    Validate that required fields are present.
    
    Parameters:
        in_out (str): Inside or Outside to validate
        site (str): Site name to validate
        location (str): Location to validate
    
    Returns:
        tuple: (is_valid, error_message)
               is_valid is True if data is valid, False otherwise
               error_message is empty string if valid, error description if invalid
    
    Business Rules:
        - In_out is required and cannot be empty/whitespace
        - Site is required and cannot be empty/whitespace
        - Location is required and cannot be empty/whitespace

    """
    # Strip whitespace and check if empty
    if not in_out or not in_out.strip():
        return False, "Inside or Outside is required"
    
    if not site or not site.strip():
        return False, "Site is required"
    
    if not location or not location.strip():
        return False, "Location is required"
        
    # All validation passed
    return True, ""

def validate_chore_data(chore_name, status, chore_type, assigned_date, due_date, estimated_duration, frequency, repeat_on):
    """
    Validate that required fields are present.
    
    Parameters:
        chore_name (str):       Chore name to validate
        status (str):           Status to validate
        chore_type (str):       Chore type to validate
        assigned_date (date):   Assigned date to validate
        due_date (date):        Due date to validate
        estimated_duration (decimal): Estimated duration to validate
        frequency (str):        Frequency to validate
        repeat_on (str):        Repeat on to validate
            
    Returns:
        tuple: (is_valid, error_message)
               is_valid is True if data is valid, False otherwise
               error_message is empty string if valid, error description if invalid
    
    Business Rules:
        - Chore is required and cannot be empty/whitespace
        - Status is required and cannot be empty/whitespace
        - Chore type is required and cannot be empty/whitespace
        - Assigned date is required and cannot be empty/whitespace
        - Due date is required and cannot be empty/whitespace
        - Estimated duration is required and cannot be empty/whitespace
        - Frequency is required and cannot be empty/whitespace
        - Repeat on is required and cannot be empty/whitespace
    """
    # Strip whitespace and check if empty
    if not chore_name or not chore_name.strip():
        return False, "Chore is required"
    
    if not status or not status.strip():
        return False, "Status is required"
    
    if not chore_type or not chore_type.strip():
        return False, "Chore Type is required"
    
    if not assigned_date or not assigned_date.strip():
        return False, "Assigned date is required"
    
    if not due_date or not due_date.strip():
        return False, "Due date is required"
    
    if not estimated_duration or not estimated_duration.strip():
        return False, "Estimated duration is required"

    if not frequency or not frequency.strip():
        return False, "Frequency is required"
    
    if not repeat_on or not repeat_on.strip():
        return False, "Repeat on is required"

    # All validation passed
    return True, ""