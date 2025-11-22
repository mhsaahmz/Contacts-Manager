from tkinter import *
from tkinter import messagebox
import mydata

win = Tk()
win.title('Contacts Manager')
win.geometry('783x500')
win.resizable(0,0)
win.config(bg= '#81DBC6')

db1 = mydata.Database('c:/files/python/mydatabase.db')

# Function
def insert():
    fname = ent_fname.get()
    lname = ent_lname.get()
    address = ent_address.get()
    tel = ent_tel.get()
    if fname =='' or lname =='':
        messagebox.showerror('Error','fname or lname cannot be empty!')
        return
    db1.insert_record(fname,lname,address,tel)
    result = messagebox.showinfo('Insert','Record Inserted successfully')
    clear()

def clear():
    ent_fname.delete(0,END)
    ent_lname.delete(0,END)
    ent_address.delete(0,END)
    ent_tel.delete(0,END)
    ent_fname.focus_set()

def delete():
    index = lst_contacts.curselection()
    data = lst_contacts.get(index)
    db1.delete_record(data[0])
    result = messagebox.askquestion('Delete',f'Do you want to delete {data[1]} {data[2]} {data[3]} {data[4]}?')
    if result == 'yes':
        lst_contacts.delete(0,END)
        show()

def show():
    lst_contacts.delete(0, END)    
    lst_contacts.config(fg= 'black') 
    records = db1.select_record()
    for rec in records:
        lst_contacts.insert(END, rec)

def search():
    lst_contacts.delete(0, END)      
    lst_contacts.config(fg='red')  
    input_ = ent_search.get().strip()

    records = db1.search_record(input_)
    if not records:
        messagebox.showerror('Error', 'Records Not Found!')
        return

    for i in records:
        lst_contacts.insert(END, i)
    
    ent_search.delete(0, END)       

def exit():
    result = messagebox.askquestion('Exit','Are you sure you want to exit?')
    if result == 'yes':
        win.destroy()

data = ()
def update():
    global data
    if not data:
        messagebox.showerror('Error', 'Please select a record first!')
        return
    
    db1.update_record(data[0],ent_fname.get(),ent_lname.get(),ent_address.get(),ent_tel.get())
    messagebox.showinfo('Update','Record updated successfully.')
    lst_contacts.delete(0, END)
    show()

def fetch(event):
    global data 
    clear()
    index = lst_contacts.curselection()
    data = lst_contacts.get(index)
    ent_fname.insert(0,data[1])
    ent_lname.insert(0,data[2])
    ent_address.insert(0,data[3])
    ent_tel.insert(0,data[4])
    
# Label & Entry
lbl_fname = Label(win,text='*Fname:',font='arial 16', fg = 'red')
lbl_fname.place(x= 20 , y= 5)

lbl_lname = Label(win, text='*Lname:',font='arial 16', fg = 'red')
lbl_lname.place(x= 340, y= 5)

lbl_address = Label(win, text='Address:',font='arial 16')
lbl_address.place(x= 20, y= 60)

lbl_tel = Label(win, text='Tel:',font='arial 16')
lbl_tel.place(x= 340, y= 60)

ent_fname= Entry(win,font='arial 16' , width = 15)
ent_fname.place(x= 120 , y= 5)

ent_lname = Entry(win,font='arial 16' , width = 15)
ent_lname.place(x=440, y= 5)

ent_address = Entry(win,font='arial 16' , width = 15)
ent_address.place(x=120, y= 60)

ent_tel = Entry(win,font='arial 16' , width = 15)
ent_tel.place(x=440, y= 60)

ent_search = Entry(win,font='arial 16',width=13)
ent_search.place(x=610, y= 380)

# Button 
btn_insert = Button(win, text= 'Insert',font='arial 14',width=10,command = insert)
btn_insert.place(x= 25, y= 375)

btn_clear= Button(win,text='Clear',font='arial 14',width= 10,command= clear)
btn_clear.place(x= 175,y= 375)

btn_delete= Button(win,text='Delete',font= 'arial 14',width = 10,command= delete)
btn_delete.place(x= 25,y= 435)

btn_show= Button(win,text='Show',font= 'arial 14',width=10,command= show)
btn_show.place(x= 330,y= 375)

btn_update= Button(win , text ='Update',font= 'arial 14',width= 10,command= update)
btn_update.place(x=174,y= 435)

btn_search= Button(win , text ='Search',font= 'arial 14',width= 10,command= search)
btn_search.place(x=480,y= 375)

btn_exit= Button(win , text ='Exit',font= 'arial 17',width= 20,fg='red',command= exit)
btn_exit.place(x=330,y= 430)

# Listbox 
lst_contacts = Listbox(win , width = 95,height=15)
lst_contacts.place(x = 20, y = 110)
lst_contacts.bind('<<ListboxSelect>>',fetch)

sb =Scrollbar(win)
sb.place(x=577, y= 110,height=243)
sb.config(command=lst_contacts.yview)
lst_contacts.config(yscrollcommand=sb.set)

win.mainloop()

    