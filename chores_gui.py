"""
CHORES_GUI.PY - Presentation Layer
================================
"""

import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import tkinter as tk
import database_operations as database


class ChoresApplication:
    """
    Main application class that manages the GUI and interacts with database.
    
    This class follows the principle: "Don't talk to the database directly,
    use the database module's functions instead."
    """
    
    def __init__(self, root):
        """
        Initialize the application window and all GUI components.
        
        Parameters:
            root: The main Tkinter window (Tk instance)
        """

        self.root = root
        self.root.title("GETTER DONE!")
        self.root.geometry("1200x620")
        
        # Initialize database - safe to call every time
        database.create_database()
        
        # Build the GUI components
        self.create_menu()
        self.create_main_layout()
        
        # Load initial data
        self.refresh_open_chore_list()
        self.refresh_user_list()
        self.refresh_location_list()


    
    # =========================================================================
    # GUI SETUP METHODS - Build the interface
    # =========================================================================
    
    def create_menu(self):
        """
        Create the top menu bar. 

        """
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # Create "Chores" dropdown menu
        chore_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Chores", menu=chore_menu)
        
        # Add menu items that call our CRUD methods
        chore_menu.add_command(label="Add Chore", command=self.add_chore)
        chore_menu.add_command(label="View Chore", command=self.view_chore)
        chore_menu.add_command(label="Edit Chore", command=self.edit_chore)
        chore_menu.add_command(label="Delete Chore", command=self.delete_chore)
        chore_menu.add_separator()
        chore_menu.add_command(label="Refresh List", command=self.refresh_open_chore_list)
   
        # Create "User" dropdown menu
        user_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="User", menu=user_menu)
        
        # Add menu items that call our CRUD methods
        user_menu.add_command(label="Add User", command=self.add_user)
        user_menu.add_command(label="View User", command=self.view_user)
        user_menu.add_command(label="Edit User", command=self.edit_user)
        user_menu.add_command(label="Delete User", command=self.delete_user)
        user_menu.add_separator()
        user_menu.add_command(label="Refresh List", command=self.refresh_user_list)

        # Create "Location" dropdown menu
        location_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Location", menu=location_menu)
        
        # Add menu items that call our CRUD methods
        location_menu.add_command(label="Add Location", command=self.add_location)
        location_menu.add_command(label="View Location", command=self.view_location)
        location_menu.add_command(label="Edit Location", command=self.edit_location)
        location_menu.add_command(label="Delete Location", command=self.delete_location)
        location_menu.add_separator()
        location_menu.add_command(label="Refresh List", command=self.refresh_location_list)

    def create_main_layout(self):
        """
        Create the main window layout with listbox and buttons.
        
        Layout Structure:
            ┌───────────────────────────────────────────────────────────────┐
            │                        "GETTER DONE!"                         │
            ├───────────────────────────────────────────────────────────────┤
            │  ┌────────────────────────────────────┐  ┌──────────────────┐ │
            |  | Chores Listbox                     |  | User Listbox     | │
            │  │                                    │  └──────────────────┘ │
            │  |                                    │  ┌──────────────────┐ │
            │  │                                    │  | Location Listbox | │
            |  └────────────────────────────────────┘  └──────────────────┘ │
            ├───────────────────────────────────────────────────────────────┤
            │ [Add Chores]    [Add User]    [Add Location]    [Performance] │
            │ [Update Chores] [Update User] [Update Location]               │
            │ [View Chores]   [View User]   [View Location]                 │
            │ [Delete Chores] [Delete User] [Delete Location]               │
            └───────────────────────────────────────────────────────────────┘
        """
   
        # Main container frame
        main_frame = tk.Frame(self.root)
        main_frame.grid(row=0, column=0, padx=10, pady=10, sticky='nsew')

        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)
        
        # Title label
        tk.Label(main_frame, text="GETTER DONE!", 
                font=('Calibri', 16, 'bold')).grid(row=0, column=0, columnspan=7, pady=5)

        # Chores Frame
        chore_frame = tk.LabelFrame(main_frame, text="  Open Chores  ", font=('Calibri', 12, 'bold'))
        chore_frame.grid(row=2, column=0, rowspan=2, padx=5, pady=(0,5), sticky='nsew')

        chore_header = tk.Label(chore_frame, 
            text="ID    User     Chore           Status       Due Date     Duration Frequency  Repeat On In/Out  Site  Location        ",
            font=('Consolas', 10, 'bold'), anchor='w', bg='lightgray')
        chore_header.pack(fill=tk.X, padx=2, pady=(2,0)) 

        chore_listbox_frame = tk.Frame(chore_frame)
        chore_listbox_frame.pack(fill=tk.BOTH, expand=True)

        chore_scrollbar = tk.Scrollbar(chore_listbox_frame)
        chore_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.chore_listbox = tk.Listbox(chore_listbox_frame, 
                                         yscrollcommand=chore_scrollbar.set, 
                                         font=('Consolas', 10), width=122)
        self.chore_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        chore_scrollbar.config(command=self.chore_listbox.yview)

        # Users Frame (top right)
        user_frame = tk.LabelFrame(main_frame, text="Users", font=('Calibri', 12, 'bold'))
        user_frame.grid(row=1, column=1, rowspan=2, padx=5, pady=5, sticky='nsew')

        user_header = tk.Label(user_frame, 
            text="ID   User     User Type   Availability",
            font=('Consolas', 9, 'bold'), anchor='w', bg='lightgray')
        user_header.pack(fill=tk.X, padx=2, pady=(2,0)) 

        user_listbox_frame = tk.Frame(user_frame)
        user_listbox_frame.pack(fill=tk.BOTH, expand=True)

        user_scrollbar = tk.Scrollbar(user_listbox_frame)
        user_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.user_listbox = tk.Listbox(user_listbox_frame, 
                                        yscrollcommand=user_scrollbar.set, 
                                        font=('Consolas', 10), width=37)
        self.user_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        user_scrollbar.config(command=self.user_listbox.yview)

        # Locations Frame (bottom right)
        location_frame = tk.LabelFrame(main_frame, text="Locations", font=('Calibri', 12, 'bold'))
        location_frame.grid(row=3, column=1, padx=5, pady=5, sticky='nsew')

        location_header = tk.Label(location_frame, 
            text="ID   In/Out  Site  Location",
            font=('Consolas', 9, 'bold'), anchor='w', bg='lightgray')
        location_header.pack(fill=tk.X, padx=2, pady=(2,0)) 
    
        location_listbox_frame = tk.Frame(location_frame)
        location_listbox_frame.pack(fill=tk.BOTH, expand=True)

        location_scrollbar = tk.Scrollbar(location_listbox_frame)
        location_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.location_listbox = tk.Listbox(location_listbox_frame, 
                                            yscrollcommand=location_scrollbar.set, 
                                            font=('Consolas', 10), width=37)
        self.location_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        location_scrollbar.config(command=self.location_listbox.yview)

        # Configure row and column weights for proper resizing
        main_frame.rowconfigure(2, weight=1)
        main_frame.rowconfigure(3, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)

        # Button frame at bottom
        button_frame = tk.Frame(main_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        
        # Create action buttons - duplicate menu functionality for convenience
        tk.Button(button_frame, text="Add Chore", 
                 command=self.add_chore, width=20).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Add User", 
                 command=self.add_user, width=20).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Add Location", 
                 command=self.add_location, width=20).grid(row=0, column=2, padx=5)
        '''
        FUTURE UPDATE:
            tk.Button(button_frame, text="View Performance", 
                 command=self.performance, width=10).grid(row=0, column=3, padx=5)
        '''
    
        tk.Button(button_frame, text="Update Chores", 
                 command=self.edit_chore, width=20).grid(row=1, column=0, padx=5)
        tk.Button(button_frame, text="Update Users", 
                 command=self.edit_user, width=20).grid(row=1, column=1, padx=5)
        tk.Button(button_frame, text="Update Locations", 
                 command=self.edit_location, width=20).grid(row=1, column=2, padx=5)

        tk.Button(button_frame, text="View Completed Chores", 
                 command=self.view_chore, width=20).grid(row=2, column=0, padx=5)
        tk.Button(button_frame, text="View Users", 
                 command=self.view_user, width=20).grid(row=2, column=1, padx=5)
        tk.Button(button_frame, text="View Locations", 
                 command=self.view_location, width=20).grid(row=2, column=2, padx=5)

        tk.Button(button_frame, text="Delete Chores",
                 command=self.delete_chore, width=20).grid(row=3, column=0, padx=5)
        tk.Button(button_frame, text="Delete Users", 
                 command=self.delete_user, width=20).grid(row=3, column=1, padx=5)
        tk.Button(button_frame, text="Delete Locations", 
                 command=self.delete_location, width=20).grid(row=3, column=2, padx=5)

        
    # =========================================================================
    # CRUD OPERATION METHODS - Interface with database layer
    # =========================================================================
    
    def add_user(self):
        """
        CREATE operation - Open a form to add a new user.
        
        Flow:
            1. Open popup window with empty form
            2. User fills in data
            3. User clicks Save
            4. Validate data (using database.validate_user_data)
            5. If valid, call database.add_user()
            6. Refresh the list to show new user
            7. Close popup
        """
        # Create popup window
        add_window = tk.Toplevel(self.root)
        add_window.title("Add New Cleaner")
        add_window.geometry("280x170")
        
        # Form fields - using grid layout for alignment
        tk.Label(add_window, text="First Name:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        first_entry = tk.Entry(add_window, width=30)
        first_entry.grid(row=0, column=1, padx=5, pady=5)
        first_entry.focus()  # Cursor starts here
        
        tk.Label(add_window, text="Last Name:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        last_entry = tk.Entry(add_window, width=30)
        last_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(add_window, text="Availability:").grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        availability_entry = tk.Entry(add_window, width=30)

        availability_entry.insert(0, "minutes per week")
        availability_entry.config(fg='gray')

        def on_focus_in(event):
            if availability_entry.get() == "minutes per week":
                availability_entry.delete(0, tk.END)
                availability_entry.config(fg='black')
    
        def on_focus_out(event):
                if availability_entry.get() == "":
                    availability_entry.insert(0, "minutes per week")
                    availability_entry.config(fg='gray')
    
        availability_entry.bind('<FocusIn>', on_focus_in)
        availability_entry.bind('<FocusOut>', on_focus_out)

        availability_entry.grid(row=2, column=1, padx=5, pady=5)
                
        tk.Label(add_window, text="User Type:").grid(
            row=3, column=0, sticky='e', padx=5, pady=5)
        user_type_combo = ttk.Combobox(add_window, width=28, 
                           values=["Child 3-9", "Child 10-12", "Teenager", "Adult"], 
                           state="normal")
        user_type_combo.grid(row=3, column=1, padx=5, pady=5)
        
        def save_user():
            """
            Inner function that handles the Save button click.
            This has access to all the entry widgets above (closure).
            """
            # Get values from form fields
            first = first_entry.get().strip()
            last = last_entry.get().strip()
            availability = availability_entry.get().strip()
            user_type = user_type_combo.get().strip()

            # Remove place holder
            if availability == "minutes per week":
                availability = ""

            try:
                availability = int(availability) if availability else 0
            except ValueError:
                messagebox.showerror("Validation Error", "Availability must be a number (or leave blank for 0)")
                return

            # Validate using business logic layer
            is_valid, error_message = database.validate_user_data(first, last, availability, user_type)
            
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
            
            # Call business logic to add user
            user_id = database.add_user(first, last, availability, user_type)
            
            # Show success message
            messagebox.showinfo("Success", 
                              f"user added successfully!\nID: {user_id}")
            
            # Close the popup window
            add_window.destroy()
            
            # Refresh the main list to show the new user
            self.refresh_user_list()
        
        # Save and cancel buttons
        tk.Button(add_window, text="Save", 
                 command=save_user, width=10).grid(row=5, column=1, sticky="w", pady=10)

        tk.Button(add_window, text="Cancel", 
                 command=add_window.destroy, width=10).grid(row=5, column=1, sticky="e", padx=10, pady=10)
    
    def add_location(self):
        """
        CREATE operation - Open a form to add a new location.
        
        Flow:
            1. Open popup window with empty form
            2. User fills in data
            3. User clicks Save
            4. Validate data (using database.validate_location_data)
            5. If valid, call database.add_location()
            6. Refresh the list to show new location
            7. Close popup
        """
        # Create popup window
        add_window = tk.Toplevel(self.root)
        add_window.title("Add New Location")
        add_window.geometry("300x140")
        
        # Form fields - using grid layout for alignment
        tk.Label(add_window, text="Inside/Outside:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        in_out_combo = ttk.Combobox(add_window, width=28, 
                           values=["Inside", "Outside"],
                           state="readonly")
        in_out_combo.grid(row=0, column=1, padx=5, pady=5)
        in_out_combo.focus()  # Cursor starts here
        
        tk.Label(add_window, text="Site:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        site_combo = ttk.Combobox(add_window, width=28, 
                           values=["House", "Shop", "Land"], 
                           state="normal")
        site_combo.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(add_window, text="Location:").grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        location_combo = ttk.Combobox(add_window, width=28, 
                           values=["Living room", "Dinning room", "Office", "Pantry", "Kitchen", "Laundry", "Hallway", "Bedroom 1", "Bedroom 2", "Bedroom 3", "Bedroom 4", "Bedroom 5", "Bath 1", "Bath 2", "Bath 3", "Office area", "Bathroom", "Production area", "Sewing area", "Painting area", "Garage", "Garden", "Fruit Area", "Pool", "Dog area", "Courtyard", "Field"],
                           state="normal")
        location_combo.grid(row=2, column=1, padx=5, pady=5)


        def save_location():
            """
            Inner function that handles the Save button click.
            This has access to all the entry widgets above (closure).
            """
            # Get values from form fields
            in_out = in_out_combo.get().strip()
            site = site_combo.get().strip()
            location = location_combo.get().strip()
            
            # Validate using business logic layer
            is_valid, error_message = database.validate_location_data(in_out, site, location)
            
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
            
            # Call business logic to add location
            location_id = database.add_location(in_out, site, location)
            
            # Show success message
            messagebox.showinfo("Success", 
                              f"location added successfully!\nID: {location_id}")
            
            # Close the popup window
            add_window.destroy()
            
            # Refresh the main list to show the new location
            self.refresh_location_list()
        
        # Save and cancel buttons
        tk.Button(add_window, text="Save", 
                 command=save_location, width=10).grid(row=4, column=1, sticky="w", pady=10)

        tk.Button(add_window, text="Cancel", 
                 command=add_window.destroy, width=10).grid(row=4, column=1, sticky="e", padx=10, pady=10)

    def add_chore(self):
        """
        CREATE operation - Open a form to add a new chore.
        
        Flow:
            1. Open popup window with empty form
            2. User fills in data
            3. User clicks Save
            4. Validate data (using database.validate_chore_data)
            5. If valid, call database.add_chore()
            6. Refresh the list to show new chore
            7. Close popup
        """
        # Create popup window
        add_window = tk.Toplevel(self.root)
        add_window.title("Add New Chore")
        add_window.geometry("770x550")
        
        # Form fields - using grid layout for alignment
        tk.Label(add_window, text="Chore:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        chore_name_entry = tk.Entry(add_window, width=30)
        chore_name_entry.grid(row=0, column=1, padx=5, pady=5)
        chore_name_entry.focus()  # Cursor starts here
        
        tk.Label(add_window, text="Assign to Cleaner:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        # Get all users from database
        all_users = database.get_all_users()
        # Create a list of user names with their IDs: "John Doe (ID: 1)"
        user_list = [f"{user[1]} {user[2]} (ID: {user[0]})" for user in all_users]
        # Also store just the IDs for later retrieval
        self.user_ids = [user[0] for user in all_users]
        user_id_combo = ttk.Combobox(add_window, width=28,
                                 values=user_list,
                                 state="readonly")
        user_id_combo.grid(row=1, column=1, padx=5, pady=5)

        # Status area of chore window
        status_frame = tk.LabelFrame(add_window, text=" Status ", font=('Calibri', 11, 'bold'))
        status_frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10, sticky='nw')
        
        tk.Label(status_frame, text="Status:").grid(
            row=3, column=0, sticky='e', padx=5, pady=5)
        status_combo = ttk.Combobox(status_frame, width=35,
                                   values=["Open", "Open - Late", "Complete"],
                                   state="readonly")
        status_combo.grid(row=3, column=1, padx=5, pady=5)
                
        tk.Label(status_frame, text="Chore Type:").grid(
            row=4, column=0, sticky='e', padx=5, pady=5)
        chore_type_combo = ttk.Combobox(status_frame, width=35,
                                   values=["Child 3-9", "Child 10-12", "Teenager", "Adult"],
                                   state="readonly")
        chore_type_combo.grid(row=4, column=1, padx=5, pady=5)

        tk.Label(status_frame, text="Successor(s):").grid(
            row=5, column=0, sticky='e', padx=5, pady=5)
        successor_entry = tk.Entry(status_frame, width=37)
        successor_entry.grid(row=5, column=1, padx=5, pady=5)
        
        tk.Label(status_frame, text="Predecessor(s):").grid(
            row=6, column=0, sticky='e', padx=5, pady=5)
        predecessor_entry = tk.Entry(status_frame, width=37)
        predecessor_entry.grid(row=6, column=1, padx=5, pady=5)
        
        # Timeline area of chore window
        timeline_frame = tk.LabelFrame(add_window, text=" Timeline ", font=('Calibri', 11, 'bold'))
        timeline_frame.grid(row=2, column=2, rowspan=2, columnspan=3, padx=10, pady=10, sticky='nw')

        tk.Label(timeline_frame, text="Assigned Date (YYYY-MM-DD):").grid(
            row=3, column=2, sticky='e', padx=5, pady=5)
        assigned_date_entry = tk.Entry(timeline_frame, width=30)
        assigned_date_entry.grid(row=3, column=3, padx=5, pady=5)
    
        tk.Label(timeline_frame, text="Due Date (YYYY-MM-DD):").grid(
            row=4, column=2, sticky='e', padx=5, pady=5)
        due_date_entry = tk.Entry(timeline_frame, width=30)
        due_date_entry.grid(row=4, column=3, padx=5, pady=5)

        tk.Label(timeline_frame, text="Estimated Duration (minutes):").grid(
            row=5, column=2, sticky='e', padx=5, pady=5)
        estimated_duration_entry = tk.Entry(timeline_frame, width=30)
        estimated_duration_entry.grid(row=5, column=3, padx=5, pady=5)
    
        tk.Label(timeline_frame, text="Frequency:").grid(
            row=6, column=2, sticky='e', padx=5, pady=5)
        frequency_combo = ttk.Combobox(timeline_frame, width=28,
                                      values=["Daily", "Weekly", "Monthly", "Quarterly", "Yearly", "One-time"],
                                      state="readonly")
        frequency_combo.grid(row=6, column=3, padx=5, pady=5)
        
        tk.Label(timeline_frame, text="Repeat On:").grid(
            row=7, column=2, sticky='e', padx=5, pady=5)
        repeat_on_combo = ttk.Combobox(timeline_frame, width=28,
                                      values=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", 
                                             "Friday", "Saturday"],
                                      state="readonly")
        repeat_on_combo.grid(row=7, column=3, padx=5, pady=5)
                
        tk.Label(timeline_frame, text="Actual Date Complete:").grid(
            row=8, column=2, sticky='e', padx=5, pady=5)
        actual_date_entry = tk.Entry(timeline_frame, width=30)
        actual_date_entry.grid(row=8, column=3, padx=5, pady=5)
        
        tk.Label(timeline_frame, text="Actual Time Complete:").grid(
            row=9, column=2, sticky='e', padx=5, pady=5)
        actual_time_entry = tk.Entry(timeline_frame, width=30)
        actual_time_entry.grid(row=9, column=3, padx=5, pady=5)
            
        # Location area of chore window
        location_frame = tk.LabelFrame(add_window, text=" Location ", font=('Calibri', 11, 'bold'))
        location_frame.grid(row=3, column=0, columnspan=3, padx=10, pady=10, sticky='nw')

        tk.Label(location_frame, text="Location:").grid(
            row=3, column=4, sticky='e', padx=5, pady=5)
        # Get all locations from database
        all_locations = database.get_all_locations()
        # Create a list of location names: "Inside - House - Living Room (ID: 1)"
        location_list = [f"{loc[1]} - {loc[2]} - {loc[3]} (ID: {loc[0]})" for loc in all_locations]
        location_ids = [loc[0] for loc in all_locations]
        # Also store just the IDs for later retrieval
        self.location_ids = [loc[0] for loc in all_locations]
        location_combo = ttk.Combobox(location_frame, width=35,
                                     values=location_list,
                                     state="normal")
        location_combo.grid(row=3, column=5, padx=5, pady=5)

        tk.Label(location_frame, text="Inside/Outside:").grid(
            row=4, column=4, sticky='e', padx=5, pady=5)
        in_out_combo = ttk.Combobox(location_frame, width=35,
                           values=["Inside", "Outside"],
                           state="normal")
        in_out_combo.grid(row=4, column=5, padx=5, pady=5)

        tk.Label(location_frame, text="Site:").grid(
            row=5, column=4, sticky='e', padx=5, pady=5)
        site_combo = ttk.Combobox(location_frame, width=35,
                         values=["House", "Shop", "Land"],
                         state="normal")
        site_combo.grid(row=5, column=5, padx=5, pady=5)


	    # Actions and notes
        actions_frame = tk.LabelFrame(add_window, text=" Actions and Notes ", font=('Calibri', 11, 'bold'))
        actions_frame.grid(row=4, column=0, columnspan=4, padx=10, pady=10, sticky='nw')

        tk.Label(actions_frame, text="Actions:").grid(
            row=10, column=0, sticky='ne', padx=5, pady=5)
        actions_text = tk.Text(actions_frame, width=38, height=5)
        actions_text.grid(row=10, column=1, columnspan=2, padx=5, pady=5)

        tk.Label(actions_frame, text="Notes:").grid(
            row=10, column=3, sticky='ne', padx=5, pady=5)
        notes_text = tk.Text(actions_frame, width=38, height=5)
        notes_text.grid(row=10, column=4, columnspan=2, padx=5, pady=5)



        def on_location_selected(event):
            """
            When user selects a location, auto-fill in_out and site
            """
            location_index = location_combo.current()
        
            if location_index >= 0:  # User selected an existing location
                # Get the selected location from the database list
                selected_location = all_locations[location_index]
                # selected_location is: (location_id, in_out, site, location_name)
           
                # Auto-fill the dropdowns with values from the location
                in_out_combo.set(selected_location[1])  # Fill in_out
                site_combo.set(selected_location[2])    # Fill site
            else:  # User cleared the selection
                # Clear the auto-filled fields
                in_out_combo.delete(0, tk.END)
                site_combo.delete(0, tk.END)
    
        # Bind the event so auto-fill happens when user selects from dropdown
        location_combo.bind("<<ComboboxSelected>>", on_location_selected)

        def save_chore():
            """
            Inner function that handles the Save button click.
            This has access to all the entry widgets above (closure).
            """
            # Get values from form fields
            location_index = location_combo.current()
        
            # get location
            if location_index == -1:
                # User didn't select an existing location
                # They might want to add a new one - require them to select or add via Location menu first
                messagebox.showerror("Error", "Please select a location from the list!")
                return
        
            location_id = self.location_ids[location_index]
        
            # get in_out and site based off of location if using a standard location
            in_out = in_out_combo.get().strip()
            site = site_combo.get().strip()
        
            # get user_id
            try:
                user_index = user_id_combo.current()
                if user_index == -1:
                    messagebox.showerror("Error", "Please select a user!")
                    return
                user_id = self.user_ids[user_index]
            except:
                messagebox.showerror("Error", "Invalid user selection!")
                return
        
            # Get other fields
            chore_name = chore_name_entry.get().strip()
            status = status_combo.get().strip()
            chore_type = chore_type_combo.get().strip()
            successor = successor_entry.get().strip()
            predecessor = predecessor_entry.get().strip()
            assigned_date = assigned_date_entry.get().strip()
            due_date = due_date_entry.get().strip()
            estimated_duration = estimated_duration_entry.get().strip()
            frequency = frequency_combo.get().strip()
            repeat_on = repeat_on_combo.get().strip()
            actual_date = actual_date_entry.get().strip()
            actual_time = actual_time_entry.get().strip()
            actions = actions_text.get("1.0", tk.END).strip()
            notes = notes_text.get("1.0", tk.END).strip()

            # Validate using business logic layer
            is_valid, error_message = database.validate_chore_data(chore_name, status, chore_type, assigned_date, due_date, estimated_duration, frequency, repeat_on)
            
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
            
            # Call business logic to add chore
            chore_id = database.add_chore(chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id)
            
            # Show success message
            messagebox.showinfo("Success", 
                              f"chore added successfully!\nID: {chore_id}")
            
            # Close the popup window
            add_window.destroy()
            
            # Refresh the main list to show the new chore
            self.refresh_open_chore_list()
        
        # Save and cancel buttons
        tk.Button(add_window, text="Save", 
                 command=save_chore, width=10).grid(
                     row=5, column=3, sticky="w", pady=10)

        tk.Button(add_window, text="Cancel", 
                 command=add_window.destroy, width=10).grid(
                     row=5, column=3, sticky="e", padx=10, pady=10)



    def edit_user(self):
        """
        UPDATE operation - Edit selected user's information.
        
        Flow:
            1. Get selected user from listbox
            2. Call database.get_user_by_id() to get current data
            3. Open form pre-filled with current values
            4. User modifies data
            5. User clicks Update
            6. Validate data
            7. If valid, call database.update_user()
            8. Refresh list to show updated info
            9. Close popup
        """
        # Check if something is selected
        selection = self.user_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a user to edit!")
            return
        
        # Get user ID
        user_info = self.user_listbox.get(selection[0])
        user_id = int(user_info.split(" - ")[0])
        
        # Fetch current data
        user = database.get_user_by_id(user_id)
        
        if not user:
            messagebox.showerror("Error", "User not found in database!")
            return
        
        # Unpack current values
        user_id, first, last, availability, user_type = user
        
        # Create edit window
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Cleaner")
        edit_window.geometry("280x170")
        
        # Form fields pre-filled with current data
        # Top left column - 4 rows
        tk.Label(edit_window, text="First Name:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        first_entry = tk.Entry(edit_window, width=28)
        first_entry.insert(0, first)  # Pre-fill with current value
        first_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(edit_window, text="Last Name:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        last_entry = tk.Entry(edit_window, width=28)
        last_entry.insert(0, last)
        last_entry.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(edit_window, text="Availability:").grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        availability_entry = tk.Entry(edit_window, width=28)
        availability_entry.insert(0, availability)

        availability_entry.grid(row=2, column=1, padx=5, pady=5)

        tk.Label(edit_window, text="User Type:").grid(
            row=3, column=0, sticky='e', padx=5, pady=5)
        user_type_combo = ttk.Combobox(edit_window, width=26, 
                           values=["Child 3-9", "Child 10-12", "Teenager", "Adult"], 
                           state="normal")
        user_type_combo.insert(0, user_type)
        user_type_combo.grid(row=3, column=1, padx=5, pady=5)

        def update_user():
            """
            Function that handles the Update button click.
            """
            # Get modified values (recall that strip will remove any leading or ending spaces)
            first = first_entry.get().strip()
            last = last_entry.get().strip()
            availability = availability_entry.get().strip()
            user_type = user_type_combo.get().strip()

            if availability == "minutes per week":
                availability = ""

            try:
                availability = int(availability) if availability else 0
            except ValueError:
                messagebox.showerror("Validation Error", "Availability must be a number (or leave blank for 0)")
                return
            
            # Validate first and last name 
            is_valid, error_message = database.validate_user_data(first, last, availability, user_type)
            
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
            
            # Call business logic to update database file
            success = database.update_user(user_id, first, last, availability, user_type)
            
            if success:
                messagebox.showinfo("Success", "User updated successfully!")
                edit_window.destroy() # kill the window
                self.refresh_user_list() # refresh the list of user in our main frame
            else:
                messagebox.showerror("Error", "Failed to update user!")
        
        # Update and cancel buttons
        tk.Button(edit_window, text="Update", 
             command=update_user, width=10).grid(row=5, column=1, sticky='w', pady=10)
    
        tk.Button(edit_window, text="Cancel", 
             command=edit_window.destroy, width=10).grid(row=5, column=1, sticky="e", padx=10, pady=10)

    def edit_location(self):
        """
        UPDATE operation - Edit selected location's information.
        
        Flow:
            1. Get selected location from listbox
            2. Call database.get_location_by_id() to get current data
            3. Open form pre-filled with current values
            4. User modifies data
            5. User clicks Update
            6. Validate data
            7. If valid, call database.update_location()
            8. Refresh list to show updated info
            9. Close popup
        """
        # Check if something is selected
        selection = self.location_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a location to edit!")
            return
        
        # Get location ID
        location_info = self.location_listbox.get(selection[0])
        location_id = int(location_info.split(" - ")[0])
        
        # Fetch current data
        location = database.get_location_by_id(location_id)
        
        if not location:
            messagebox.showerror("Error", "Location not found in database!")
            return
        
        # Unpack current values
        location_id, in_out, site, location = location
        
        # Create edit window
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Location")
        edit_window.geometry("300x140")
        
        # Form fields pre-filled with current data
        tk.Label(edit_window, text="Inside/Outside:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        in_out_combo = ttk.Combobox(edit_window, width=28, 
                           values=["Inside", "Outside"],
                           state="readonly")
        in_out_combo.set(in_out)
        in_out_combo.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(edit_window, text="Site:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        site_combo = ttk.Combobox(edit_window, width=28, 
                           values=["House", "Shop", "Land"], 
                           state="normal")
        site_combo.set(site)
        site_combo.grid(row=1, column=1, padx=5, pady=5)
        
        tk.Label(edit_window, text="Location:").grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        location_combo = ttk.Combobox(edit_window, width=28, 
                           values=["Living room", "Dinning room", "Office", "Pantry", "Kitchen", "Laundry", "Hallway", "Bedroom 1", "Bedroom 2", "Bedroom 3", "Bedroom 4", "Bedroom 5", "Bath 1", "Bath 2", "Bath 3", "Office area", "Bathroom", "Production area", "Sewing area", "Painting area", "Garage", "Garden", "Fruit Area", "Pool", "Dog area", "Courtyard", "Field"],
                           state="normal")
        location_combo.set(location)
        location_combo.grid(row=2, column=1, padx=5, pady=5)
                
        def update_location():
            """
            Function that handles the Update button click.
            """
            # Get modified values (recall that strip will remove any leading or ending spaces)
            in_out = in_out_combo.get().strip()
            site = site_combo.get().strip()
            location = location_combo.get().strip()
            
            # Validate first and last name 
            is_valid, error_message = database.validate_location_data(in_out, site, location)
            
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
            
            # Call business logic to update database file
            success = database.update_location(location_id, in_out, site, location)
            
            if success:
                messagebox.showinfo("Success", "Location updated successfully!")
                edit_window.destroy() # kill the window
                self.refresh_location_list() # refresh the list of location in our main frame
            else:
                messagebox.showerror("Error", "Failed to update location!")
        
        # Update and cancel buttons
        tk.Button(edit_window, text="Update", 
             command=update_location, width=10).grid(row=4, column=1, sticky='w', pady=10)
    
        tk.Button(edit_window, text="Cancel", 
             command=edit_window.destroy, width=10).grid(row=4, column=1, sticky="e", padx=10, pady=10)

    def edit_chore(self):
        """
        UPDATE operation - Edit selected chore's information.
        
        Flow:
            1. Get selected chore from listbox
            2. Call database.get_chore_by_id() to get current data
            3. Open form pre-filled with current values
            4. User modifies data
            5. User clicks Update
            6. Validate data
            7. If valid, call database.update_chore()
            8. Refresh list to show updated info
            9. Close popup
        """
        # Check if something is selected
        selection = self.chore_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a chore to edit!")
            return
        
        # Get chore ID
        chore_info = self.chore_listbox.get(selection[0])
        chore_id = int(chore_info.split(" - ")[0])
        
        # Fetch current data
        chore = database.get_chore_by_id(chore_id)
        
        if not chore:
            messagebox.showerror("Error", "Chore not found in database!")
            return
        
        # Unpack current values
        chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id = chore

        # Create edit window
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Chore")
        edit_window.geometry("770x550")

        # Get all users and locations for dropdowns
        all_users = database.get_all_users()
        user_list = [f"{user[1]} {user[2]} (ID: {user[0]})" for user in all_users]
        user_ids = [user[0] for user in all_users]
        
        all_locations = database.get_all_locations()
        location_list = [f"{loc[1]} - {loc[2]} - {loc[3]} (ID: {loc[0]})" for loc in all_locations]
        location_ids = [loc[0] for loc in all_locations]
        


        # Form fields - using grid layout for alignment
        tk.Label(edit_window, text="Chore:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        chore_name_entry = tk.Entry(edit_window, width=30)
        chore_name_entry.insert(0, chore_name)
        chore_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(edit_window, text="Assign to Cleaner:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        user_id_combo = ttk.Combobox(edit_window, width=28, values=user_list, state="readonly")
        
        try:
            current_user_text = f"{all_users[user_ids.index(user_id)][1]} {all_users[user_ids.index(user_id)][2]} (ID: {user_id})"
            user_index = user_list.index(current_user_text)
            user_id_combo.current(user_index)
        except (ValueError, IndexError):
            pass
        user_id_combo.grid(row=1, column=1, padx=5, pady=5)


        # Status area of chore window
        status_frame = tk.LabelFrame(edit_window, text=" Status ", font=('Calibri', 11, 'bold'))
        status_frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10, sticky='nw')
        
        tk.Label(status_frame, text="Status:").grid(
            row=3, column=0, sticky='e', padx=5, pady=5)
        status_combo = ttk.Combobox(status_frame, width=35,
            values=["Open", "Open - Late", "Complete"],
            state="readonly")
        status_combo.set(status)
        status_combo.grid(row=3, column=1, padx=5, pady=5)
                
        tk.Label(status_frame, text="Chore Type:").grid(
            row=4, column=0, sticky='e', padx=5, pady=5)
        chore_type_combo = ttk.Combobox(status_frame, width=35,
            values=["Child 3-9", "Child 10-12", "Teenager", "Adult"],
            state="readonly")
        chore_type_combo.set(chore_type)
        chore_type_combo.grid(row=4, column=1, padx=5, pady=5)

        tk.Label(status_frame, text="Successor(s):").grid(
            row=5, column=0, sticky='e', padx=5, pady=5)
        successor_entry = tk.Entry(status_frame, width=37)
        successor_entry.insert(0, successor)
        successor_entry.grid(row=5, column=1, padx=5, pady=5)
        
        tk.Label(status_frame, text="Predecessor(s):").grid(
            row=6, column=0, sticky='e', padx=5, pady=5)
        predecessor_entry = tk.Entry(status_frame, width=37)
        predecessor_entry.insert(0, predecessor)
        predecessor_entry.grid(row=6, column=1, padx=5, pady=5)
        
        # Timeline area of chore window
        timeline_frame = tk.LabelFrame(edit_window, text=" Timeline ", font=('Calibri', 11, 'bold'))
        timeline_frame.grid(row=2, column=2, rowspan=2, columnspan=3, padx=10, pady=10, sticky='nw')

        tk.Label(timeline_frame, text="Assigned Date (YYYY-MM-DD):").grid(
            row=3, column=2, sticky='e', padx=5, pady=5)
        assigned_date_entry = tk.Entry(timeline_frame, width=30)
        assigned_date_entry.insert(0, assigned_date)
        assigned_date_entry.grid(row=3, column=3, padx=5, pady=5)
    
        tk.Label(timeline_frame, text="Due Date (YYYY-MM-DD):").grid(
            row=4, column=2, sticky='e', padx=5, pady=5)
        due_date_entry = tk.Entry(timeline_frame, width=30)
        due_date_entry.insert(0, due_date)
        due_date_entry.grid(row=4, column=3, padx=5, pady=5)

        tk.Label(timeline_frame, text="Estimated Duration (minutes):").grid(
            row=5, column=2, sticky='e', padx=5, pady=5)
        estimated_duration_entry = tk.Entry(timeline_frame, width=30)
        estimated_duration_entry.insert(0, estimated_duration)
        estimated_duration_entry.grid(row=5, column=3, padx=5, pady=5)
    
        tk.Label(timeline_frame, text="Frequency:").grid(row=6, column=2, sticky='e', padx=5, pady=5)
        frequency_combo = ttk.Combobox(timeline_frame, width=28,
            values=["Daily", "Weekly", "Monthly", "Quarterly", "Yearly", "One-time"], state="readonly")
        frequency_combo.set(frequency)
        frequency_combo.grid(row=6, column=3, padx=5, pady=5)
        
        tk.Label(timeline_frame, text="Repeat On:").grid(
            row=7, column=2, sticky='e', padx=5, pady=5)
        repeat_on_combo = ttk.Combobox(timeline_frame, width=28,
            values=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", 
                    "Friday", "Saturday"],state="readonly")
        repeat_on_combo.set(repeat_on)
        repeat_on_combo.grid(row=7, column=3, padx=5, pady=5)
                
        tk.Label(timeline_frame, text="Actual Date Complete:").grid(
            row=8, column=2, sticky='e', padx=5, pady=5)
        actual_date_entry = tk.Entry(timeline_frame, width=30)
        actual_date_entry.insert(0, actual_date)
        actual_date_entry.grid(row=8, column=3, padx=5, pady=5)
        
        tk.Label(timeline_frame, text="Actual Time Complete:").grid(
            row=9, column=2, sticky='e', padx=5, pady=5)
        actual_time_entry = tk.Entry(timeline_frame, width=30)
        actual_time_entry.insert(0, actual_time)
        actual_time_entry.grid(row=9, column=3, padx=5, pady=5)
            
        # Location area of chore window
        location_frame = tk.LabelFrame(edit_window, text=" Location ", font=('Calibri', 11, 'bold'))
        location_frame.grid(row=3, column=0, columnspan=3, padx=10, pady=10, sticky='nw')

        tk.Label(location_frame, text="Inside/Outside:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        in_out_combo = ttk.Combobox(location_frame, width=35,
             values=["Inside", "Outside"],state="readonly")
        in_out_combo.set(all_locations[location_ids.index(location_id)][1])
        in_out_combo.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(location_frame, text="Site:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        site_combo = ttk.Combobox(location_frame, width=35,
            values=["House", "Shop", "Land"],state="normal")
        site_combo.set(all_locations[location_ids.index(location_id)][2])
        site_combo.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(location_frame, text="Location:").grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        location_combo = ttk.Combobox(location_frame, width=35, values=location_list, state="readonly")
        try:
            location_text = location_list[location_ids.index(location_id)]
            location_combo.set(location_text)
        except ValueError:
            pass  
        location_combo.grid(row=2, column=1, padx=5, pady=5)

        # Actions and notes
        actions_frame = tk.LabelFrame(edit_window, text=" Actions and Notes ", font=('Calibri', 11, 'bold'))
        actions_frame.grid(row=4, column=0, columnspan=4, padx=10, pady=10, sticky='nw')

        tk.Label(actions_frame, text="Actions:").grid(
            row=0, column=0, sticky='ne', padx=5, pady=5)
        actions_text = tk.Text(actions_frame, width=38, height=5)
        actions_text.insert("1.0", actions)
        actions_text.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

        tk.Label(actions_frame, text="Notes:").grid(
            row=0, column=3, sticky='ne', padx=5, pady=5)
        notes_text = tk.Text(actions_frame, width=38, height=5)
        notes_text.insert("1.0", notes)
        notes_text.grid(row=0, column=4, columnspan=2, padx=5, pady=5)

        def update_chore():
            """
            Function that handles the Update button click.
            """
            user_index = user_id_combo.current()
            if user_index == -1:
                messagebox.showerror("Error", "Please select a user!")
                return
            selected_user_id = user_ids[user_index]
            
            location_index = location_combo.current()
            if location_index == -1:
                messagebox.showerror("Error", "Please select a location!")
                return
            selected_location_id = location_ids[location_index]
            
            # Get modified values (recall that strip will remove any leading or ending spaces)
            chore_name = chore_name_entry.get().strip()
            status = status_combo.get().strip()
            chore_type = chore_type_combo.get().strip()
            successor = successor_entry.get().strip()
            predecessor = predecessor_entry.get().strip()
            assigned_date = assigned_date_entry.get().strip()
            due_date = due_date_entry.get().strip()
            estimated_duration = estimated_duration_entry.get().strip()
            frequency = frequency_combo.get().strip()
            repeat_on = repeat_on_combo.get().strip()
            actual_date = actual_date_entry.get().strip()
            actual_time = actual_time_entry.get().strip()
            actions = actions_text.get("1.0", tk.END).strip() 
            notes = notes_text.get("1.0", tk.END).strip() 
            
            # Validate first and last name 
            is_valid, error_message = database.validate_chore_data(chore_name, status, chore_type, assigned_date, due_date, estimated_duration, frequency, repeat_on)
            
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
            
            # Call business logic to update database file
            success = database.update_chore(chore_id, chore_name, status, chore_type, 
                       successor, predecessor, assigned_date, due_date, 
                       estimated_duration, frequency, repeat_on, actual_date, 
                       actual_time, actions, notes, selected_location_id, selected_user_id)
            
            if success:
                messagebox.showinfo("Success", "Chore updated successfully!")
                edit_window.destroy() # kill the window
                self.refresh_open_chore_list() # refresh the list of chore in our main frame
            else:
                messagebox.showerror("Error", "Failed to update chore!")
        
        # Update and cancel buttons
        tk.Button(edit_window, text="Update", 
             command=update_chore, width=10).grid(
                 row=5, column=3, sticky='w', pady=10)
    
        tk.Button(edit_window, text="Cancel", 
             command=edit_window.destroy, width=10).grid(
                 row=5, column=3, sticky="e", padx=10, pady=10)

    def edit_chore_by_id(self, chore_id):
        """
        Edit a chore directly by ID (used when editing from view_chore dialog)
        This is similar to edit_chore() but works without selection from main listbox
        """
        # Fetch current data
        chore = database.get_chore_by_id(chore_id)
    
        if not chore:
            messagebox.showerror("Error", "Chore not found in database!")
            return
    
        # Unpack current values
        chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, location_id, user_id = chore

        # Create edit window
        edit_window = tk.Toplevel(self.root)
        edit_window.title("Edit Chore")
        edit_window.geometry("770x550")

        # Get all users and locations for dropdowns
        all_users = database.get_all_users()
        user_list = [f"{user[1]} {user[2]} (ID: {user[0]})" for user in all_users]
        user_ids = [user[0] for user in all_users]
    
        all_locations = database.get_all_locations()
        location_list = [f"{loc[1]} - {loc[2]} - {loc[3]} (ID: {loc[0]})" for loc in all_locations]
        location_ids = [loc[0] for loc in all_locations]

        # Form fields - using grid layout for alignment
        tk.Label(edit_window, text="Chore:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        chore_name_entry = tk.Entry(edit_window, width=30)
        chore_name_entry.insert(0, chore_name)
        chore_name_entry.grid(row=0, column=1, padx=5, pady=5)
        
        tk.Label(edit_window, text="Assign to Cleaner:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        user_id_combo = ttk.Combobox(edit_window, width=28, values=user_list, state="readonly")
        
        try:
            current_user_text = f"{all_users[user_ids.index(user_id)][1]} {all_users[user_ids.index(user_id)][2]} (ID: {user_id})"
            user_index = user_list.index(current_user_text)
            user_id_combo.current(user_index)
        except (ValueError, IndexError):
            pass
        user_id_combo.grid(row=1, column=1, padx=5, pady=5)


        # Status area of chore window
        status_frame = tk.LabelFrame(edit_window, text=" Status ", font=('Calibri', 11, 'bold'))
        status_frame.grid(row=2, column=0, columnspan=3, padx=10, pady=10, sticky='nw')
        
        tk.Label(status_frame, text="Status:").grid(
            row=3, column=0, sticky='e', padx=5, pady=5)
        status_combo = ttk.Combobox(status_frame, width=35,
            values=["Open", "Open - Late", "Complete"],
            state="readonly")
        status_combo.set(status)
        status_combo.grid(row=3, column=1, padx=5, pady=5)
                
        tk.Label(status_frame, text="Chore Type:").grid(
            row=4, column=0, sticky='e', padx=5, pady=5)
        chore_type_combo = ttk.Combobox(status_frame, width=35,
            values=["Child 3-9", "Child 10-12", "Teenager", "Adult"],
            state="readonly")
        chore_type_combo.set(chore_type)
        chore_type_combo.grid(row=4, column=1, padx=5, pady=5)

        tk.Label(status_frame, text="Successor(s):").grid(
            row=5, column=0, sticky='e', padx=5, pady=5)
        successor_entry = tk.Entry(status_frame, width=37)
        successor_entry.insert(0, successor)
        successor_entry.grid(row=5, column=1, padx=5, pady=5)
        
        tk.Label(status_frame, text="Predecessor(s):").grid(
            row=6, column=0, sticky='e', padx=5, pady=5)
        predecessor_entry = tk.Entry(status_frame, width=37)
        predecessor_entry.insert(0, predecessor)
        predecessor_entry.grid(row=6, column=1, padx=5, pady=5)
        
        # Timeline area of chore window
        timeline_frame = tk.LabelFrame(edit_window, text=" Timeline ", font=('Calibri', 11, 'bold'))
        timeline_frame.grid(row=2, column=2, rowspan=2, columnspan=3, padx=10, pady=10, sticky='nw')

        tk.Label(timeline_frame, text="Assigned Date (YYYY-MM-DD):").grid(
            row=3, column=2, sticky='e', padx=5, pady=5)
        assigned_date_entry = tk.Entry(timeline_frame, width=30)
        assigned_date_entry.insert(0, assigned_date)
        assigned_date_entry.grid(row=3, column=3, padx=5, pady=5)
    
        tk.Label(timeline_frame, text="Due Date (YYYY-MM-DD):").grid(
            row=4, column=2, sticky='e', padx=5, pady=5)
        due_date_entry = tk.Entry(timeline_frame, width=30)
        due_date_entry.insert(0, due_date)
        due_date_entry.grid(row=4, column=3, padx=5, pady=5)

        tk.Label(timeline_frame, text="Estimated Duration (minutes):").grid(
            row=5, column=2, sticky='e', padx=5, pady=5)
        estimated_duration_entry = tk.Entry(timeline_frame, width=30)
        estimated_duration_entry.insert(0, estimated_duration)
        estimated_duration_entry.grid(row=5, column=3, padx=5, pady=5)
    
        tk.Label(timeline_frame, text="Frequency:").grid(row=6, column=2, sticky='e', padx=5, pady=5)
        frequency_combo = ttk.Combobox(timeline_frame, width=28,
            values=["Daily", "Weekly", "Monthly", "Quarterly", "Yearly", "One-time"], state="readonly")
        frequency_combo.set(frequency)
        frequency_combo.grid(row=6, column=3, padx=5, pady=5)
        
        tk.Label(timeline_frame, text="Repeat On:").grid(
            row=7, column=2, sticky='e', padx=5, pady=5)
        repeat_on_combo = ttk.Combobox(timeline_frame, width=28,
            values=["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", 
                    "Friday", "Saturday"],state="readonly")
        repeat_on_combo.set(repeat_on)
        repeat_on_combo.grid(row=7, column=3, padx=5, pady=5)
                
        tk.Label(timeline_frame, text="Actual Date Complete:").grid(
            row=8, column=2, sticky='e', padx=5, pady=5)
        actual_date_entry = tk.Entry(timeline_frame, width=30)
        actual_date_entry.insert(0, actual_date)
        actual_date_entry.grid(row=8, column=3, padx=5, pady=5)
        
        tk.Label(timeline_frame, text="Actual Time Complete:").grid(
            row=9, column=2, sticky='e', padx=5, pady=5)
        actual_time_entry = tk.Entry(timeline_frame, width=30)
        actual_time_entry.insert(0, actual_time)
        actual_time_entry.grid(row=9, column=3, padx=5, pady=5)
            
        # Location area of chore window
        location_frame = tk.LabelFrame(edit_window, text=" Location ", font=('Calibri', 11, 'bold'))
        location_frame.grid(row=3, column=0, columnspan=3, padx=10, pady=10, sticky='nw')

        tk.Label(location_frame, text="Inside/Outside:").grid(
            row=0, column=0, sticky='e', padx=5, pady=5)
        in_out_combo = ttk.Combobox(location_frame, width=35,
             values=["Inside", "Outside"],state="readonly")
        in_out_combo.set(all_locations[location_ids.index(location_id)][1])
        in_out_combo.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(location_frame, text="Site:").grid(
            row=1, column=0, sticky='e', padx=5, pady=5)
        site_combo = ttk.Combobox(location_frame, width=35,
            values=["House", "Shop", "Land"],state="normal")
        site_combo.set(all_locations[location_ids.index(location_id)][2])
        site_combo.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(location_frame, text="Location:").grid(
            row=2, column=0, sticky='e', padx=5, pady=5)
        location_combo = ttk.Combobox(location_frame, width=35, values=location_list, state="readonly")
        try:
            location_text = location_list[location_ids.index(location_id)]
            location_combo.set(location_text)
        except ValueError:
            pass  
        location_combo.grid(row=2, column=1, padx=5, pady=5)

        # Actions and notes
        actions_frame = tk.LabelFrame(edit_window, text=" Actions and Notes ", font=('Calibri', 11, 'bold'))
        actions_frame.grid(row=4, column=0, columnspan=4, padx=10, pady=10, sticky='nw')

        tk.Label(actions_frame, text="Actions:").grid(
            row=0, column=0, sticky='ne', padx=5, pady=5)
        actions_text = tk.Text(actions_frame, width=38, height=5)
        actions_text.insert("1.0", actions)
        actions_text.grid(row=0, column=1, columnspan=2, padx=5, pady=5)

        tk.Label(actions_frame, text="Notes:").grid(
            row=0, column=3, sticky='ne', padx=5, pady=5)
        notes_text = tk.Text(actions_frame, width=38, height=5)
        notes_text.insert("1.0", notes)
        notes_text.grid(row=0, column=4, columnspan=2, padx=5, pady=5)

        def save_changes():
            """Save the updated chore"""
            user_index = user_id_combo.current()
            if user_index == -1:
                messagebox.showerror("Error", "Please select a user!")
                return
            selected_user_id = user_ids[user_index]
        
            location_index = location_combo.current()
            if location_index == -1:
                messagebox.showerror("Error", "Please select a location!")
                return
            selected_location_id = location_ids[location_index]
        
            # Get modified values
            chore_name = chore_name_entry.get().strip()
            status = status_combo.get().strip()
            chore_type = chore_type_combo.get().strip()
            successor = successor_entry.get().strip()
            predecessor = predecessor_entry.get().strip()
            assigned_date = assigned_date_entry.get().strip()
            due_date = due_date_entry.get().strip()
            estimated_duration = estimated_duration_entry.get().strip()
            frequency = frequency_combo.get().strip()
            repeat_on = repeat_on_combo.get().strip()
            actual_date = actual_date_entry.get().strip()
            actual_time = actual_time_entry.get().strip()
            actions = actions_text.get("1.0", tk.END).strip() 
            notes = notes_text.get("1.0", tk.END).strip() 
        
            # Validate
            is_valid, error_message = database.validate_chore_data(chore_name, status, chore_type, assigned_date, due_date, estimated_duration, frequency, repeat_on)
        
            if not is_valid:
                messagebox.showerror("Validation Error", error_message)
                return
        
            # Update database
            success = database.update_chore(chore_id, chore_name, status, chore_type, 
                       successor, predecessor, assigned_date, due_date, 
                       estimated_duration, frequency, repeat_on, actual_date, 
                       actual_time, actions, notes, selected_location_id, selected_user_id)
        
            if success:
                messagebox.showinfo("Success", "Chore updated successfully!")
                edit_window.destroy()
                self.refresh_open_chore_list()
            else:
                messagebox.showerror("Error", "Failed to update chore!")

        # Save and cancel buttons
        tk.Button(edit_window, text="Save", 
             command=save_changes, width=10).grid(row=5, column=3, sticky='w', pady=10)

        tk.Button(edit_window, text="Cancel", 
             command=edit_window.destroy, width=10).grid(row=5, column=3, sticky="e", padx=10, pady=10)


    def view_user(self):
        """
        READ operation - Display selected user's full details.
        
        Flow:
            1. Get selected item from listbox
            2. Extract user ID from selected text
            3. Call database.get_user_by_id()
            4. Display all fields in a popup window
        """
        # Check if something is selected
        selection = self.user_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a item from the list!")
            return
        
        # Get the selected text from listbox
        # Format is: "ID - First Last (email)"
        user_info = self.user_listbox.get(selection[0])
        
        # Extract ID (everything before " - ")
        user_id = int(user_info.split(" - ")[0])
        
        # Fetch full details from database
        user = database.get_user_by_id(user_id)
        
        if not user:
            messagebox.showerror("Error", "User not found in database!")
            return
        
        # Unpack tuple for readability
        user_id, first, last, availability, user_type = user
        
        # Create display window
        read_window = tk.Toplevel(self.root)
        read_window.title("User Details")
        read_window.geometry("300x190")
        
        # Format details nicely
        details = f"""
ID: {user_id}
First Name: {first}
Last Name: {last}
Availability: {availability}
User Type: {user_type}
        """
        
        # Display as label
        tk.Label(read_window, text=details, 
                justify='left', font=('Calbri', 12)).pack(padx=5, pady=5)
        
        # Close button
        tk.Button(read_window, text="Close", 
                 command=read_window.destroy, width=10).pack(padx=5, pady=5)
    
    def view_location(self):
        """
        READ operation - Display selected location's full details.
        
        Flow:
            1. Get selected item from listbox
            2. Extract location ID from selected text
            3. Call database.get_location_by_id()
            4. Display all fields in a popup window
        """
        # Check if something is selected
        selection = self.location_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a item from the list!")
            return
        
        # Get the selected text from listbox
        # Format is: "ID - First Last (email)"
        location_info = self.location_listbox.get(selection[0])
        
        # Extract ID (everything before " - ")
        location_id = int(location_info.split(" - ")[0])
        
        # Fetch full details from database
        location = database.get_location_by_id(location_id)
        
        if not location:
            messagebox.showerror("Error", "Location not found in database!")
            return
        
        # Unpack tuple for readability
        location_id, in_out, site, location = location
        
        # Create display window
        read_window = tk.Toplevel(self.root)
        read_window.title("Location Details")
        read_window.geometry("300x170")
        
        # Format details nicely
        details = f"""
ID: {location_id}
Inside/Outside: {in_out}
Site: {site}
Location: {location}
        """
        
        # Display as label
        tk.Label(read_window, text=details, 
                justify='left', font=('Calbri', 12)).pack(padx=5, pady=5)
        
        # Close button
        tk.Button(read_window, text="Close", 
                 command=read_window.destroy, width=10).pack(padx=5, pady=5)

    def view_chore(self):
        """
        READ operation - Display all completed chores in a listbox popup window.
    
        Flow:
            1. Fetch all completed chores from database
            2. Display them in a listbox in a popup window
            3. User can select a chore to see full details
        """
    
        # Fetch all completed chores from database
        chores = database.get_all_completed_chores()
    
        if not chores:
            messagebox.showinfo("No Completed Chores", "There are no completed chores in the database!")
            return
    
        # Create display window
        view_window = tk.Toplevel(self.root)
        view_window.title("Completed Chores")
        view_window.geometry("900x300")
    
        # Title label
        tk.Label(view_window, text="Completed Chores", 
                font=('Calibri', 14, 'bold')).grid(row=0, column=0, pady=10)
    
        # Create frame for listbox
        list_frame = tk.Frame(view_window)
        list_frame.grid(row=1, column=0, sticky='nsew', padx=10, pady=5)
    
        # Add header
        header = tk.Label(list_frame, 
            text="ID    User     Chore           Status       Due Date     Duration Frequency  Repeat On In/Out  Site  Location        ",
            font=('Consolas', 10, 'bold'), anchor='w', bg='lightgray')
        header.pack(fill=tk.X, padx=2, pady=(2,0))
    
        # Create listbox with scrollbar
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
        completed_listbox = tk.Listbox(list_frame, 
                                        yscrollcommand=scrollbar.set, 
                                        font=('Consolas', 10), 
                                        width=122)
        completed_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=completed_listbox.yview)
    
        # Populate listbox with completed chores
        for chore in chores:
            # Unpack the chore tuple
            chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, first_name, location, in_out, site = chore
        
            # Format for display (similar to your open chores format)
            display_text = f" {chore_id or '':<3} - {first_name or '':<8} {chore_name or '':<15} {status or '':<12} {due_date or '':<12} {estimated_duration or '':<8} {frequency or '':<10} {repeat_on or '':<9} {in_out or '':<7} {site or '':<5} {location or '':<16}"
        
            completed_listbox.insert(tk.END, display_text)
    
        def show_chore_details():
            """Show detailed view of selected chore"""
            selection = completed_listbox.curselection()
            if not selection:
                messagebox.showwarning("No Selection", 
                                     "Please select a chore to view details!")
                return
        
            # Get the index and corresponding chore
            index = selection[0]
            chore = chores[index]
        
            # Unpack tuple for readability
            chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, first_name, location, in_out, site = chore
        
            # Create detail window
            detail_window = tk.Toplevel(view_window)
            detail_window.title(f"Chore Details - ID {chore_id}")
            detail_window.geometry("500x600")
       
            # Format details nicely
            details = f"""
ID: {chore_id}
Chore: {chore_name}
Cleaner: {first_name}

Status: {status}
Chore Type: {chore_type}

Successor: {successor}
Predecessor: {predecessor}

Assigned date: {assigned_date}
Due date: {due_date}
Estimated duration: {estimated_duration}
Frequency: {frequency}
Repeat on: {repeat_on}
Actual date: {actual_date}
Actual time: {actual_time}

Inside/Outside: {in_out}
Site: {site}
Location: {location}

Actions: {actions}

Notes: {notes}
            """
        
            # Display as label
            tk.Label(detail_window, text=details, 
                    justify='left', font=('Calibri', 11)).pack(padx=20, pady=20)
        
            # Close button
            tk.Button(detail_window, text="Close", 
                     command=detail_window.destroy, width=10).pack(pady=10)
    
        def update_completed_chore():
            """Update a selected completed chore"""
            selection = completed_listbox.curselection()
            if not selection:
                messagebox.showwarning("No Selection", 
                                     "Please select a chore to update!")
                return
        
            # Get the chore ID from the selected item
            index = selection[0]
            selected_chore = chores[index]
            chore_id = selected_chore[0]
        
            chore = database.get_chore_by_id(chore_id)
    
            if not chore:
                messagebox.showerror("Error", "Chore not found in database!")
                return

            self.edit_chore_by_id(chore_id)

        def delete_completed_chore():
            """Delete a selected completed chore"""
            selection = completed_listbox.curselection()
            if not selection:
                messagebox.showwarning("No Selection", 
                                     "Please select a chore to delete!")
                return

            # Get the chore info for confirmation
            index = selection[0]
            selected_chore = chores[index]
            chore_id = selected_chore[0]
            chore_name = selected_chore[1]

            # Confirm deletion
            confirm = messagebox.askyesno(
                "Confirm Delete", 
                f"Are you sure you want to delete:\n\nID: {chore_id} - {chore_name}\n\nThis cannot be undone!"
            )

            if not confirm:
                return

            # Delete the chore
            success = database.delete_chore(chore_id)

            if success:
                messagebox.showinfo("Success", "Chore deleted successfully!")
        
                # Remove from the listbox in THIS dialog only
                completed_listbox.delete(index)
        
                chores.pop(index)
            else:
                messagebox.showerror("Error", "Failed to delete chore!")

            
        # Button frame
        button_frame = tk.Frame(view_window)
        button_frame.grid(row=2, column=0, pady=10)

        # View Details button
        tk.Button(button_frame, text="View Details", 
                 command=show_chore_details, width=15).grid(row=0, column=0, padx=5)

        # Update completed chores
        tk.Button(button_frame, text="Update", 
                command=update_completed_chore, width=15).grid(row=0, column=1, padx=5)

        # Delete completed chores
        tk.Button(button_frame, text="Delete", 
                command=delete_completed_chore, width=15).grid(row=0, column=2, padx=5)

        # Close button
        tk.Button(button_frame, text="Close", 
                 command=view_window.destroy, width=15).grid(row=0, column=3, padx=5)



    def delete_user(self):
        """
        DELETE operation - Remove selected user from database.
        
        Flow:
            1. Get selected user from listbox
            2. Show confirmation dialog (important for destructive actions!)
            3. If confirmed, call database.delete_user()
            4. Refresh list to remove deleted user
        
        Safety: Always confirm before delete operations!
        """
        # Check if something is selected
        selection = self.user_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a user to delete!")
            return
        
        # Get user info for confirmation message
        user_info = self.user_listbox.get(selection[0])
        user_id = int(user_info.split(" - ")[0])
        
        # Confirm deletion - CRITICAL for destructive operations
        confirm = messagebox.askyesno(
            "Confirm Delete", 
            f"Are you sure you want to delete:\n\n{user_info}\n\nThis cannot be undone!"
        )
        
        if not confirm:
            return  # User clicked "No" - abort deletion
        
        # Call business logic to delete
        success = database.delete_user(user_id)
        
        if success:
            messagebox.showinfo("Success", "User deleted successfully!")
            self.refresh_user_list()
        else:
            messagebox.showerror("Error", "Failed to delete user!")
    
    def delete_location(self):
        """
        DELETE operation - Remove selected location from database.
        
        Flow:
            1. Get selected location from listbox
            2. Show confirmation dialog (important for destructive actions!)
            3. If confirmed, call database.delete_location()
            4. Refresh list to remove deleted location
        
        Safety: Always confirm before delete operations!
        """
        # Check if something is selected
        selection = self.location_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a location to delete!")
            return
        
        # Get location info for confirmation message
        location_info = self.location_listbox.get(selection[0])
        location_id = int(location_info.split(" - ")[0])
        
        # Confirm deletion - CRITICAL for destructive operations
        confirm = messagebox.askyesno(
            "Confirm Delete", 
            f"Are you sure you want to delete:\n\n{location_info}\n\nThis cannot be undone!"
        )
        
        if not confirm:
            return  # Location clicked "No" - abort deletion
        
        # Call business logic to delete
        success = database.delete_location(location_id)
        
        if success:
            messagebox.showinfo("Success", "Location deleted successfully!")
            self.refresh_location_list()
        else:
            messagebox.showerror("Error", "Failed to delete location!")

    def delete_chore(self):
        """
        DELETE operation - Remove selected chore from database.
        
        Flow:
            1. Get selected chore from listbox
            2. Show confirmation dialog (important for destructive actions!)
            3. If confirmed, call database.delete_chore()
            4. Refresh list to remove deleted chore
        
        Safety: Always confirm before delete operations!
        """
        # Check if something is selected
        selection = self.chore_listbox.curselection()
        if not selection:
            messagebox.showwarning("No Selection", 
                                 "Please select a chore to delete!")
            return
        
        # Get chore info for confirmation message
        chore_info = self.chore_listbox.get(selection[0])
        chore_id = int(chore_info.split(" - ")[0])
        
        # Confirm deletion - CRITICAL for destructive operations
        confirm = messagebox.askyesno(
            "Confirm Delete", 
            f"Are you sure you want to delete:\n\n{chore_info}\n\nThis cannot be undone!"
        )
        
        if not confirm:
            return  # Chore clicked "No" - abort deletion
        
        # Call business logic to delete
        success = database.delete_chore(chore_id)
        
        if success:
            messagebox.showinfo("Success", "Chore deleted successfully!")
            self.refresh_open_chore_list()
        else:
            messagebox.showerror("Error", "Failed to delete chore!")



    # =========================================================================
    # UTILITY METHODS - Helper functions
    # =========================================================================
    
    def refresh_user_list(self):
        """
        Refresh the listbox with current database contents.
        
        This is called after any operation that changes the data:
        - After adding a user
        - After editing a user
        - After deleting a user
        - When the application first starts
        - When user clicks "Refresh List" menu item
        
        Flow:
            1. Clear current listbox contents
            2. Call database.get_all_users()
            3. Format each ....
            4. Insert into listbox
        """
        # Clear existing items
        self.user_listbox.delete(0, tk.END)

        # Get all user from database
        users = database.get_all_users()

        # Add each user to listbox
        for user in users:
            # user is a tuple: (id, first_name, last_name, email)
            user_id, first, last, availability, user_type = user

            # Format for display
            display_text = f" {user_id:<2} - {first:<8} {user_type:<11} {availability:<13}"
            
            # Insert into listbox
            self.user_listbox.insert(tk.END, display_text)

    def refresh_location_list(self):
        """
        Refresh the listbox with current database contents.
        
        This is called after any operation that changes the data:
        - After adding a location
        - After editing a location
        - After deleting a location
        - When the application first starts
        - When location clicks "Refresh List" menu item
        
        Flow:
            1. Clear current listbox contents
            2. Call database.get_all_locations()
            3. Format each ....
            4. Insert into listbox
        """
        # Clear existing items
        self.location_listbox.delete(0, tk.END)

        # Get all location from database
        locations = database.get_all_locations()

        # Add each location to listbox
        for location in locations:
            # location is a tuple: (id, first_name, last_name, email)
            location_id, in_out, site, location = location

            # Format for display
            display_text = f" {location_id:<2} - {in_out:<7} {site:<5} {location:<15}"
            
            # Insert into listbox
            self.location_listbox.insert(tk.END, display_text)

    def refresh_open_chore_list(self):
        """
        Refresh the listbox with current database contents.
        
        This is called after any operation that changes the data:
        - After adding a chore
        - After editing a chore
        - After deleting a chore
        - When the application first starts
        - When chore clicks "Refresh List" menu item
        
        Flow:
            1. Clear current listbox contents
            2. Call database.get_all_chores()
            3. Format each ....
            4. Insert into listbox
        """
        # Clear existing items
        self.chore_listbox.delete(0, tk.END)

        # Get all chore from database
        chores = database.get_all_open_chores()

        # Add each chore to listbox
        for chore in chores:
            # chore is a tuple: (chore_id, first, chore_name, status, chore_type, assigned_date, due_date, estimated_duration, frequency, repeat_on, location)
            chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, actions, notes, first_name, location, in_out, site = chore

            # Format for display
            display_text = f" {chore_id:<3} - {first_name:<8} {chore_name:<15} {status:<12} {due_date:<12} {estimated_duration:<8} {frequency:<10} {repeat_on:<9} {in_out:<7} {site:<5} {location:<16}"        
            
            # Insert into listbox
            self.chore_listbox.insert(tk.END, display_text)

    def refresh_completed_chore_list(self):
        """
        Refresh the listbox with current database contents.
        
        This is called after any operation that changes the data:
        - After adding a chore
        - After editing a chore
        - After deleting a chore
        - When the application first starts
        - When chore clicks "Refresh List" menu item
        
        Flow:
            1. Clear current listbox contents
            2. Call database.get_all_chores()
            3. Format each ....
            4. Insert into listbox
        """
        # Clear existing items
        self.completed_listbox.delete(0, tk.END)

        # Get all chore from database
        chores = database.get_all_completed_chores()

        # Add each chore to listbox
        for chore in chores:
            # chore is a tuple: (chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, location_id, user_id)
            chore_id, chore_name, status, chore_type, successor, predecessor, assigned_date, due_date, estimated_duration, frequency, repeat_on, actual_date, actual_time, location_id, user_id = chore

            # Format for display
            display_text = f" {chore_id:<2} - {chore_name:<9} {status:<7} {chore_type:<20} {successor:<16} {predecessor:<9} {assigned_date:<7} {due_date:<20} {estimated_duration:<16} {frequency:<9} {repeat_on:<7} {actual_date:<20} {actual_time:<16} {location_id:<9} {user_id:<7}"
            
            # Insert into listbox
            self.completed_listbox.insert(tk.END, display_text)


# =============================================================================
# MAIN APPLICATION
# =============================================================================

if __name__ == "__main__":
    # Create main window
    root = tk.Tk()
    
    # Create application instance (builds GUI and initializes database)
    app = ChoresApplication(root)
    
    # Start the GUI event loop (waits for user actions)
    root.mainloop()