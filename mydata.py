import sqlite3
class Database:
    def __init__(self,db):
        self.con = sqlite3.connect(db)
        self.cur = self.con.cursor()
        self.cur.execute("CREATE TABLE IF NOT EXISTS contacts (id INTEGER PRIMARY KEY,fname TEXT,lname TEXT,address TEXT,tel TEXT)")
        self.con.commit()

    def fetch_record(self):
        self.cur.execute("SELECT * FROM contacts")
        rows = self.cur.fetchall()
        return rows

    def insert_record(self,fname,lname,address,tel):
        self.cur.execute("INSERT INTO contacts (id,fname,lname,address,tel) VALUES (NULL,?,?,?,?)",(fname,lname,address,tel))
        self.con.commit()

    def select_record(self):
        self.cur.execute("SELECT * FROM contacts")
        return self.cur.fetchall()

    def delete_record(self,id):
        self.cur.execute("DELETE FROM contacts WHERE id = ?", (id,))
        self.con.commit()

    def update_record(self,id,fname,lname,address,tel):
        self.cur.execute("UPDATE contacts SET fname = ? , lname = ? , address = ? , tel = ?  WHERE id = ?", (fname,lname,address,tel,id))
        self.con.commit()

    def search_record(self, inp):
        inp = inp.strip().lower() 
        self.cur.execute("SELECT * FROM contacts WHERE lower(fname) = ? OR lower(lname) = ? OR lower(address) = ? OR lower(tel) = ?",(inp, inp, inp, inp))
        return self.cur.fetchall()
