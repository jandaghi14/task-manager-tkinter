from tkinter import Entry, Label, Button, Tk , messagebox , Toplevel
from tkinter.ttk import Treeview
from datetime import datetime
from database import save_to_database, delete_from_database,get_all,update_database
#========================================================================================================================
#========================================================================================================================
#========================================================================================================================
def def_create_task_button():
    window_create_task = Toplevel()
    window_create_task.title('Create Task')
    window_create_task.columnconfigure(1 , weight=1)
    
    title_label = Label(window_create_task , text='Title:')
    title_label.grid(row=0, column=0 , padx=10 , pady=10, sticky='e')
    

    duration_label = Label(window_create_task , text='Duration:')
    duration_label.grid(row=1, column=0 , padx=10 , pady=(0,10), sticky='e')

    start_dat_time_label = Label(window_create_task , text='Start:')
    start_dat_time_label.grid(row=2, column=0 , padx=10 , pady=(0,10), sticky='e')

    assign_to_label = Label(window_create_task , text='Assign to:')
    assign_to_label.grid(row=3, column=0 , padx=10 , pady=(0,10), sticky='e')
    
    title_entry = Entry(window_create_task)
    title_entry.grid(row=0 , column=1 , padx=(0,10) , sticky='we', pady=10)
    

    duration_entry = Entry(window_create_task)
    duration_entry.grid(row=1 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    

    start_date_time_entry = Entry(window_create_task)
    start_date_time_entry.grid(row=2 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    

    assign_to_entry = Entry(window_create_task)
    assign_to_entry.grid(row=3 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    
    
    def def_submit_create_task():
        global task_counter
        title = title_entry.get()
        title = title_entry.get()
        if not title.strip():
            messagebox.showerror("Invalid Input", "Title cannot be empty")
            return
        try:
            duration = float(duration_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input" ,"Duration must be a digit")
            return
        try:    
            start_date = start_date_time_entry.get()
            start_date = datetime.strptime(start_date , "%d-%m-%Y")
        except Exception as e:
            messagebox.showerror("Error", "Date format should be: DD-MM-YYYY (e.g., 31-08-2026)")
            return
        assign_to = assign_to_entry.get()
        result = save_to_database((title , duration , start_date , assign_to))
        
        if result[0]:
            print("saved into database successfully!")
            formatted_date = start_date.strftime("%d-%m-%Y")
            table_task.insert("", 'end', text=result[1], values=(title, duration, formatted_date, assign_to))
            window_create_task.destroy()
            return
        else: messagebox.showerror('Database' , 'Try again with different title.')
        

    submit_button = Button(window_create_task, text='Submit',command=def_submit_create_task)
    submit_button.grid(row=4 , column=0 , columnspan=2 , padx=10 , pady=(10,5) ,sticky='we')

    cancel_button = Button(window_create_task, text='Cancel',command=window_create_task.destroy)
    cancel_button.grid(row=5 , column=0 , columnspan=2 , padx=10 , pady=(0,10) , sticky='we')
    
    
    
#******************************************
def def_update_task_button():
    selected_item = table_task.selection()
    if not selected_item:
        messagebox.showwarning("No Selection", "Please select a task to update")
        return
    
    selected_item = selected_item[0]
    current_value = table_task.item(selected_item)
    current_number = current_value['text']
    
    current_data = current_value['values']
    old_title = str(current_data[0]) if len(current_data) > 0 else ''
    old_duration = str(current_data[1]) if len(current_data) > 1 else '1.0'
    old_start_date_time = str(current_data[2]) if len(current_data) > 2 else ''
    old_assign_to = str(current_data[3]) if len(current_data) > 3 else ''
    
    window_update_task = Toplevel()
    window_update_task.title('Update Task')
    window_update_task.columnconfigure(1 , weight=1)
    
    title_label = Label(window_update_task , text="Title")
    title_label.grid(row=0, column=0 , padx=10 , pady=10, sticky='e')
    
    duration_label = Label(window_update_task , text="Duration")
    duration_label.grid(row=1, column=0 , padx=10 , pady=(0,10), sticky='e')

    start_dat_time_label = Label(window_update_task , text="Start Date Time")
    start_dat_time_label.grid(row=2, column=0 , padx=10 , pady=(0,10), sticky='e')

    assign_to_label = Label(window_update_task , text='Assign to')
    assign_to_label.grid(row=3, column=0 , padx=10 , pady=(0,10), sticky='e')
    
    title_entry = Entry(window_update_task)
    title_entry.grid(row=0 , column=1 , padx=(0,10) , sticky='we', pady=10)
    title_entry.insert(0, old_title)
    
    duration_entry = Entry(window_update_task)
    duration_entry.grid(row=1 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    duration_entry.insert(0, old_duration)

    start_date_time_entry = Entry(window_update_task)
    start_date_time_entry.grid(row=2 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    start_date_time_entry.insert(0, old_start_date_time)
    
    assign_to_entry = Entry(window_update_task)
    assign_to_entry.grid(row=3 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    assign_to_entry.insert(0, old_assign_to)
    
    def def_submit_update_task():
        title = title_entry.get()
        title = title_entry.get()
        if not title.strip():
            messagebox.showerror("Invalid Input", "Title cannot be empty")
            return
        try:
            duration = float(duration_entry.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Duration must be a digit")
            return
        try:    
            start_date = start_date_time_entry.get()
            start_date = datetime.strptime(start_date , "%d-%m-%Y")
        except Exception as e:
            messagebox.showerror("Error", "Date format should be: DD-MM-YYYY (e.g., 31-08-2026)")
            return
        assign_to = assign_to_entry.get()
        
        result = update_database((current_number,title, duration,start_date,assign_to))
        print("result = ", result)
        if result:
            window_update_task.destroy()
            def_load_info()  
        else: messagebox.showerror('Error Updating' , 'Try again')
    submit_button = Button(window_update_task, text='Submit',command=def_submit_update_task)
    submit_button.grid(row=4 , column=0 , columnspan=2 , padx=10 , pady=(10,5) ,sticky='we')

    cancel_button = Button(window_update_task, text='Cancel',command=window_update_task.destroy)
    cancel_button.grid(row=5 , column=0 , columnspan=2 , padx=10 , pady=(0,10) , sticky='we')
#******************************************
def def_delete_task_button():
    selected_item = table_task.selection()
    if not selected_item:
        messagebox.showwarning("No Selection", "Please select a task to delete")
        return
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?")
    if confirm:
        selected_item = selected_item[0]
        task_id = table_task.item(selected_item)['text']
        delete_from_database(task_id)
        def_load_info()  # Auto-refresh the table
        return
    return
#******************************************    
def def_search_task_button():
    search_term = search_entry.get().strip().lower()
    if not search_term:
        messagebox.showinfo("Search", "Please enter a search term")
        return
    for item in table_task.selection():
        table_task.selection_remove(item)
    
    found = False
    for item in table_task.get_children():
        values = table_task.item(item)['values']
        if values and (search_term in str(values[0]).lower() or search_term in str(values[3]).lower()):
            table_task.selection_add(item)
            table_task.see(item)
            found = True
    if not found:
        messagebox.showinfo("Search", f"No tasks found matching '{search_term}'")
#========================================================================================================================
Window = Tk()
Window.title('My application')
Window.grid_columnconfigure(0 , weight=1)
Window.grid_columnconfigure(1 , weight=1)
Window.grid_columnconfigure(2 , weight=1)
Window.grid_rowconfigure(2 , weight=1)

search_entry = Entry(Window)
search_entry.grid(row= 0 , column=0 , columnspan=3 , padx=10 , pady=10, sticky='we')

button_search = Button(Window, text='Search',command= def_search_task_button)
button_search.grid(row=0 , column=3, padx=(0,10) , pady=10 , sticky='we')

create_task_button = Button(Window, text='Create Task' , command=def_create_task_button)
create_task_button.grid(row=1 , column=0 , padx=10 , pady=(0,10) , sticky='we')

update_task_button = Button(Window, text='Update Task' , command=def_update_task_button)
update_task_button.grid(row=1 , column=1 , padx=(0,10) , pady=(0,10) , sticky='we')

delete_task_button = Button(Window, text='Delete Task', command= def_delete_task_button)
delete_task_button.grid(row=1 , column=2 , padx=(0,10) , pady=(0,10) , sticky='we')

table_task = Treeview(Window , columns=('title' , 'duration' , 'start_date_time' , 'assign_to'))
table_task.grid(row=2 , column=0 , padx=10 , pady= (0,10) , columnspan=3 , sticky='news')
table_task.heading("#0" , text='No')
table_task.heading("title" , text='Title')
table_task.heading("duration" , text='Duration(H)')
table_task.heading("start_date_time" , text='Start Date Time')
table_task.heading("assign_to" , text='Assign to')
table_task.column("#0" , width=40)
table_task.column("title" , width=200)
table_task.column("duration" , width=70)
table_task.column("start_date_time" , width=150)
table_task.column("assign_to" , width=70)
#==============================================================================================================================================================================================================================================
def def_load_info():
    all_info_from_db = get_all()
    for item in table_task.get_children():
        table_task.delete(item)

    for item in all_info_from_db:
        id = item[0]
        title = item[1]
        duration = item[2]
        start_date = item[3]
        assign_to = item[4]
        try:
            date_obj = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
            formatted_date = date_obj.strftime("%d-%m-%Y")
        except:
            formatted_date = start_date
        
        table_task.insert("",'end' ,text=id ,values=(title , duration,formatted_date,assign_to))
button_load_info = Button(Window, text='Load DB', command= def_load_info)
button_load_info.grid(row=2 , column=3, padx=(0,10) , pady=(0,10) , sticky='ews')


#========================================================================================================================
button_close = Button(Window, text='Close', command= Window.destroy)
button_close.grid(row=1 , column=3, padx=(0,10) , pady=(0,10) , sticky='we')
Window.mainloop()