from tkinter import Entry, Label, Button, Tk , messagebox , Toplevel
from tkinter.ttk import Treeview , Checkbutton
from datetime import datetime
from database import save_to_database, delete_from_database,get_all,update_database,get_stats,get_duration,get_category
#========================================================================================================================
DATE_FORMAT = "%d-%m-%Y"
DATE_STORAGE_FORMAT = "%Y-%m-%d %H:%M:%S"
DB_NAME = 'main_database.db'
#========================================================================================================================
def load_info():
    all_info_from_db = get_all()
    for item in table_task.get_children():
        table_task.delete(item)

    for item in all_info_from_db:
        id = item[0]
        title = item[1]
        duration = item[2]
        start_date = item[3]
        assign_to = item[4]
        category = item[5]
        status = item[6]
        try:
            date_obj = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
            formatted_date = date_obj.strftime("%d-%m-%Y")
        except:
            formatted_date = start_date
        
        table_task.insert("",'end' ,text=id ,values=(title , duration,formatted_date,assign_to,category,status))
#========================================================================================================================
def create_task_button():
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

    category_label = Label(window_create_task , text='Category:')
    category_label.grid(row=4, column=0 , padx=10 , pady=(0,10), sticky='e')
    
    title_entry = Entry(window_create_task)
    title_entry.grid(row=0 , column=1 , padx=(0,10) , sticky='we', pady=10)
    

    duration_entry = Entry(window_create_task)
    duration_entry.grid(row=1 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    

    start_date_time_entry = Entry(window_create_task)
    start_date_time_entry.grid(row=2 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    

    assign_to_entry = Entry(window_create_task)
    assign_to_entry.grid(row=3 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')

    category_entry = Entry(window_create_task)
    category_entry.grid(row=4 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    
    
    def submit_create_task():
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
        category = category_entry.get()
        status = 'pending'
        
        result = save_to_database((title , duration , start_date , assign_to,category,status))
        
        if result[0]:
            print("saved into database successfully!")
            load_info()
            # formatted_date = start_date.strftime("%d-%m-%Y")
            # table_task.insert("", 'end', text=result[1], values=(title, duration, formatted_date, assign_to,category))
            window_create_task.destroy()
            return
        else: messagebox.showerror('Database' , 'Try again with different title.')
        

    submit_button = Button(window_create_task, text='Submit',command=submit_create_task)
    submit_button.grid(row=5 , column=0 , columnspan=2 , padx=10 , pady=(10,5) ,sticky='we')

    cancel_button = Button(window_create_task, text='Cancel',command=window_create_task.destroy)
    cancel_button.grid(row=6 , column=0 , columnspan=2 , padx=10 , pady=(0,10) , sticky='we')
#******************************************
def update_task_button():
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
    old_category = str(current_data[4]) if len(current_data) > 4 else ''
    status = str(current_data[5]) if len(current_data) > 5 else ''
    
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

    category_label = Label(window_update_task , text='Category')
    category_label.grid(row=4, column=0 , padx=10 , pady=(0,10), sticky='e')
    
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

    category_entry = Entry(window_update_task)
    category_entry.grid(row=4 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    category_entry.insert(0, old_category)
    
    def submit_update_task():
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
        category = category_entry.get()
        result = update_database((current_number,title, duration,start_date,assign_to,category,status))
        print("result = ", result)
        if result:
            window_update_task.destroy()
            load_info()  
        else: messagebox.showerror('Error Updating' , 'Try again')
    submit_button = Button(window_update_task, text='Submit',command=submit_update_task)
    submit_button.grid(row=5 , column=0 , columnspan=2 , padx=10 , pady=(10,5) ,sticky='we')

    cancel_button = Button(window_update_task, text='Cancel',command=window_update_task.destroy)
    cancel_button.grid(row=6 , column=0 , columnspan=2 , padx=10 , pady=(0,10) , sticky='we')
#******************************************
def delete_task_button():
    selected_item = table_task.selection()
    if not selected_item:
        messagebox.showwarning("No Selection", "Please select a task to delete")
        return
    confirm = messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this task?")
    if confirm:
        selected_item = selected_item[0]
        task_id = table_task.item(selected_item)['text']
        print(task_id)
        delete_from_database(task_id)
        load_info()  # Auto-refresh the table
        return
    return
#******************************************    
def search_task_button():
    search_term = search_entry.get().strip().lower()
    if not search_term:
        messagebox.showinfo("Search", "Please enter a search term")
        return
    for item in table_task.selection():
        table_task.selection_remove(item)
    
    found = False
    for item in table_task.get_children():
        values = table_task.item(item)['values']
        if values and (search_term in str(values[0]).lower() or search_term in str(values[3]).lower() or search_term in str(values[4]).lower()):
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

button_search = Button(Window, text='Search',command= search_task_button)
button_search.grid(row=0 , column=3, padx=(0,10) , pady=10 , sticky='we')

create_task_button = Button(Window, text='Create Task' , command=create_task_button)
create_task_button.grid(row=1 , column=0 , padx=10 , pady=(0,10) , sticky='we')

update_task_button = Button(Window, text='Update Task' , command=update_task_button)
update_task_button.grid(row=1 , column=1 , padx=(0,10) , pady=(0,10) , sticky='we')

delete_task_button = Button(Window, text='Delete Task', command= delete_task_button)
delete_task_button.grid(row=1 , column=2 , padx=(0,10) , pady=(0,10) , sticky='we')


table_task = Treeview(Window , columns=('title' , 'duration' , 'start_date_time' , 'assign_to','category','status'))
table_task.grid(row=2 , column=0 , padx=10 , pady= (0,10) , columnspan=3 , rowspan=6 , sticky='news')
table_task.heading("#0" , text='No')
table_task.heading("title" , text='Title')
table_task.heading("duration" , text='Duration(H)')
table_task.heading("start_date_time" , text='Start Date Time')
table_task.heading("assign_to" , text='Assign to')
table_task.heading("category" , text='Category')
table_task.heading("status" , text='Status')
table_task.column("#0" , width=40)
table_task.column("title" , width=200)
table_task.column("duration" , width=70)
table_task.column("start_date_time" , width=150)
table_task.column("assign_to" , width=70)
table_task.column("category" , width=60)
table_task.column("status" , width=60)
#==============================================================================================================================================================================================================================================

button_load_info = Button(Window, text='Load DB', command= load_info)
button_load_info.grid(row=1 , column=3, padx=(0,10) , pady=(0,10) , sticky='ews')
#========================================================================================================================
def change_status():
    new_status = ""
    selected_item = table_task.selection()
    if not selected_item:
        messagebox.showerror("No Selection", "Please select a task to update")
        return
    current_data= table_task.item(selected_item[0])['values']
    current_number = table_task.item(selected_item[0])['text']
    old_title = str(current_data[0]) if len(current_data) > 0 else ''
    old_duration = str(current_data[1]) if len(current_data) > 1 else '1.0'
    old_start_date_time = str(current_data[2]) if len(current_data) > 2 else ''
    old_assign_to = str(current_data[3]) if len(current_data) > 3 else ''
    old_category = str(current_data[4]) if len(current_data) > 4 else ''
    old_status = str(current_data[5]) if len(current_data[5])> 5 else '' 
    
    window_change_status = Toplevel()
    window_change_status.title("Change Status")
    window_change_status.columnconfigure(1 , weight=1)
    
    title_label = Label(window_change_status , text="Title")
    title_label.grid(row=0, column=0 , padx=10 , pady=10, sticky='e')
    
    duration_label = Label(window_change_status , text="Duration")
    duration_label.grid(row=1, column=0 , padx=10 , pady=(0,10), sticky='e')

    start_dat_time_label = Label(window_change_status , text="Start Date Time")
    start_dat_time_label.grid(row=2, column=0 , padx=10 , pady=(0,10), sticky='e')

    assign_to_label = Label(window_change_status , text='Assign to')
    assign_to_label.grid(row=3, column=0 , padx=10 , pady=(0,10), sticky='e')

    category_label = Label(window_change_status , text='Category')
    category_label.grid(row=4, column=0 , padx=10 , pady=(0,10), sticky='e')

    # status_label = Label(window_change_status , text='Status')
    # status_label.grid(row=5, column=0 , padx=10 , pady=(0,10), sticky='e')
    
    title_entry = Entry(window_change_status)
    title_entry.grid(row=0 , column=1 , padx=(0,10) , sticky='we', pady=10)
    title_entry.insert(0, old_title)
    
    duration_entry = Entry(window_change_status)
    duration_entry.grid(row=1 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    duration_entry.insert(0, old_duration)

    start_date_time_entry = Entry(window_change_status)
    start_date_time_entry.grid(row=2 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    start_date_time_entry.insert(0, old_start_date_time)
    
    assign_to_entry = Entry(window_change_status)
    assign_to_entry.grid(row=3 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    assign_to_entry.insert(0, old_assign_to)

    category_entry = Entry(window_change_status)
    category_entry.grid(row=4 , column=1 , padx=(0,10) , pady=(0,10), sticky='we')
    category_entry.insert(0, old_category)
    status_label2 = Label(window_change_status , text=f"Old Status: {old_status}")
    status_label2.grid(row=5, column=1 , padx=10 , pady=(0,10), sticky='w')
    
    
    def change_status_pending():
        global new_status
        new_status_label = Label(window_change_status , text=f"Pending")
        new_status_label.grid(row=6, column=1 , padx=10 , pady=(0,10), sticky='w')
        new_status = 'pending'
        return
    def change_status_complete():
        global new_status
        new_status_label = Label(window_change_status , text=f"Completed")
        new_status_label.grid(row=6, column=1 , padx=10 , pady=(0,10), sticky='w')
        new_status = 'complete'
        return
    def change_status_cancel():
        global new_status
        new_status_label = Label(window_change_status , text=f"Cancelled")
        new_status_label.grid(row=6, column=1 , padx=10 , pady=(0,10), sticky='w')
        new_status = 'cancel'
        return
    pending_button = Button(window_change_status , text= 'Pending',command=change_status_pending)
    pending_button.grid(row= 7 , column=0, padx=(0,10) , pady=(0,10) , sticky='ew')
    cancel_button = Button(window_change_status , text= 'Cancel',command=change_status_cancel)
    cancel_button.grid(row= 7 , column=2, padx=(0,10) , pady=(0,10) , sticky='ew')
    complete_button = Button(window_change_status , text= 'Completed',command=change_status_complete)
    complete_button.grid(row= 7 , column=1, padx=(0,10) , pady=(0,10) , sticky='ew')
    
    def submit_change_status():
        global new_status
        confirm = messagebox.askyesno("Confirm Change Status", f"Are you sure you want to change status {old_status} to this {new_status}?")
        if confirm:
            result = update_database((current_number,old_title, old_duration,old_start_date_time,old_assign_to,old_category , new_status))
            print("result = ", result)
            print(new_status)
            load_info()
            window_change_status.destroy()
            return
    


    submit_button = Button(window_change_status , text= 'Submit',command= submit_change_status)
    submit_button.grid(row= 8 , column=0, padx=(0,10) , pady=(0,10) , sticky='ew')
    
    close_button = Button(window_change_status , text= 'Close',command=window_change_status.destroy)
    close_button.grid(row= 8 , column=1, padx=(0,10) , pady=(0,10) , sticky='ew')
    
    return
#========================================================================================================================
button_close = Button(Window, text='Close', command= Window.destroy)
button_close.grid(row=7 , column=3, padx=(0,10) , pady=(0,10) , sticky='we')

button_change_status = Button(Window, text='Change Status', command= change_status)
button_change_status.grid(row=2 , column=3, padx=(0,10) , pady=(0,10) , sticky='n')

#========================================================================================================================
def pending_stats():
    data = get_stats('pending')
    if data == []:
        print(f"There is no status for pending.")
        return
    
    
    selected_items = table_task.get_children()
    for item in selected_items:
        table_task.delete(item)
    for item in data:
        # print("+"*100)
        # print(item)
        id = item[0]
        title = item[1]
        duration = item[2]
        start_date = item[3]
        assign_to = item[4]
        category = item[5]
        status = item[6]
        try:
            date_obj = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
            formatted_date = date_obj.strftime("%d-%m-%Y")
        except:
            formatted_date = start_date
        
        table_task.insert("",'end' ,text=id ,values=(title , duration,formatted_date,assign_to,category,status))
# =-=-=-=-=-=-=-=-=-=-==-=-=-=-=-=-=-=-=-=-=
def pending_stats2():
    for item in table_task.get_children():
        print(item)
        if not item:
            messagebox.showerror('Error' , 'No data exist to show.')
            return
        values = table_task.item(item)['values']
        print(values)
        if values and( values[5].lower() == 'pending'):
            table_task.selection_add(item)
            table_task.see(item) 

#========================================================================================================================
def complete_stats():
    data = get_stats('complete')
    if data == []:
        print(f"There is no status for complete.")
        return
    
    
    selected_items = table_task.get_children()
    for item in selected_items:
        table_task.delete(item)
    for item in data:
        # print("+"*100)
        # print(item)
        id = item[0]
        title = item[1]
        duration = item[2]
        start_date = item[3]
        assign_to = item[4]
        category = item[5]
        status = item[6]
        try:
            date_obj = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
            formatted_date = date_obj.strftime("%d-%m-%Y")
        except:
            formatted_date = start_date
        
        table_task.insert("",'end' ,text=id ,values=(title , duration,formatted_date,assign_to,category,status))
#========================================================================================================================
def cancel_stats():
    data = get_stats('cancel')
    if data == []:
        print(f"There is no status for cancel.")
        return
    
    
    selected_items = table_task.get_children()
    for item in selected_items:
        table_task.delete(item)
    for item in data:
        id = item[0]
        title = item[1]
        duration = item[2]
        start_date = item[3]
        assign_to = item[4]
        category = item[5]
        status = item[6]
        try:
            date_obj = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
            formatted_date = date_obj.strftime("%d-%m-%Y")
        except:
            formatted_date = start_date
        
        table_task.insert("",'end' ,text=id ,values=(title , duration,formatted_date,assign_to,category,status))
#========================================================================================================================
def statistics():
    statistic_window = Toplevel()
    statistic_window.title('Statistics')
    #++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    def filter_duration():
        duration = duration_entry_statistics.get().strip()
        try:
            duration=float(duration)
        except ValueError:
            print('Value Error')
            messagebox.showerror('Wrong Input' , 'Duration must be a digit!')
            return
        data = get_duration(duration)
        if data == []:
            print(f"There is no status for pending.")
            messagebox.showerror('No Data' , 'With the specified duration , could not be found')
            return
        selected_item = statistics_table.get_children()
        for item in selected_item:
            statistics_table.delete(item)
        for item in data:
            id = item[0]
            title = item[1]
            duration = item[2]
            start_date = item[3]
            assign_to = item[4]
            category = item[5]
            status = item[6]
            try:
                date_obj = datetime.strptime(start_date, "%Y-%m-%d %H:%M:%S")
                formatted_date = date_obj.strftime("%d-%m-%Y")
            except:
                formatted_date = start_date
            
            statistics_table.insert("",'end' ,text=id ,values=(title , duration,formatted_date,assign_to,category,status))
    #++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    def filter_category():
        for item in statistics_table.get_children():
            statistics_table.delete(item)
        data = category_entry_statistics.get().strip().lower()
        if not data:
            print(f"There is no Category for to be searched.")
            messagebox.showerror('No Data' , 'You should enter your category to be searched')
            return
        for item in table_task.selection():
            table_task.selection_remove(item)
        found = False    
        for item in table_task.get_children():
            values = table_task.item(item)['values']
            current_id = table_task.item(item)['text']
            if values and data in str(values[4]).lower():
                statistics_table.insert("", 'end' , text=current_id , values=(values))
                found = True
        if not found:
            messagebox.showinfo('Info' , 'There is no category of your intend.')
            return
        return
    #++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    def filter_assign_to():
        for item in statistics_table.get_children():
            statistics_table.delete(item)
        data = assign_to_entry_statistics.get().strip().lower()
        if not data:
            print(f"There is no Category for to be searched.")
            messagebox.showerror('No Data' , 'You should enter your category to be searched')
            return
        for item in table_task.selection():
            table_task.selection_remove(item)
        found = False    
        for item in table_task.get_children():
            values = table_task.item(item)['values']
            current_id = table_task.item(item)['text']
            if values and data in str(values[3]).lower():
                statistics_table.insert("", 'end' , text=current_id , values=(values))
                found = True
        if not found:
            messagebox.showinfo('Info' , 'There is no Assign_to of your intend.')
            return
        return
    #++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
    duration_button_statistics= Button(statistic_window , text='Duration',command= filter_duration)
    duration_button_statistics.grid(row=0, column=0,padx=10 , pady=10, sticky='we')
    duration_entry_statistics = Entry(statistic_window)
    duration_entry_statistics.grid(row=0, column=1,padx=10 , pady=10, sticky='we')
    
    category_button_statistics= Button(statistic_window , text='Category', command= filter_category)
    category_button_statistics.grid(row=0, column=2,padx=10 , pady=10, sticky='we')
    category_entry_statistics = Entry(statistic_window)
    category_entry_statistics.grid(row=0, column=3,padx=10 , pady=10, sticky='we')
    
    assign_to_button_statistics= Button(statistic_window , text='Assign_to', command= filter_assign_to)
    assign_to_button_statistics.grid(row=1, column=0,padx=10 , pady=(0,10), sticky='we')
    assign_to_entry_statistics = Entry(statistic_window)
    assign_to_entry_statistics.grid(row=1, column=1,padx=10 , pady=(0,10), sticky='we')
    
    close_button_statistics = Button(statistic_window , text='Close' , command=statistic_window.destroy)
    close_button_statistics.grid(row=0 , column=4 , padx=10, pady=10)
    
    statistics_table = Treeview(statistic_window , columns=('title' , 'duration' , 'start_date_time' , 'assign_to','category','status'))
    statistics_table.grid(row=2 , column=0 , padx=10 , pady= (0,10) , columnspan=4 , rowspan=6 , sticky='news')
    statistics_table.heading("#0" , text='No')
    statistics_table.heading("title" , text='Title')
    statistics_table.heading("duration" , text='Duration(H)')
    statistics_table.heading("start_date_time" , text='Start Date Time')
    statistics_table.heading("assign_to" , text='Assign to')
    statistics_table.heading("category" , text='Category')
    statistics_table.heading("status" , text='Status')
    statistics_table.column("#0" , width=40)
    statistics_table.column("title" , width=200)
    statistics_table.column("duration" , width=70)
    statistics_table.column("start_date_time" , width=150)
    statistics_table.column("assign_to" , width=70)
    statistics_table.column("category" , width=60)
    statistics_table.column("status" , width=60)
#========================================================================================================================
button_statistics = Button(Window, text='Statistics', command=statistics)
button_statistics.grid(row=3 , column=3, padx=(0,10) , pady=(0,10) , sticky='news')
#========================================================================================================================
button_status_pending = Button(Window, text='Pending Stats', command=pending_stats)
button_status_pending.grid(row=4 , column=3, padx=(0,10) , pady=(0,10) , sticky='we')

button_status_complete = Button(Window, text='Complete Stats',command=complete_stats)
button_status_complete.grid(row=5 , column=3, padx=(0,10) , pady=(0,10) , sticky='we')

button_status_cancel = Button(Window, text='Cancel Stats',command=cancel_stats)
button_status_cancel.grid(row=6 , column=3, padx=(0,10) , pady=(0,10) , sticky='we')
#========================================================================================================================


load_info()
Window.mainloop()