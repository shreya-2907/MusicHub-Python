from tkinter import *
import pygame
from PIL import ImageTk, Image
from tkinter import Label
import tkinter.messagebox as msgbox
import mysql.connector

mydb = mysql.connector.connect(host='localhost', user='root', passwd='YOUR_PASSWORD')
mycursor = mydb.cursor()
mycursor.execute('CREATE DATABASE IF NOT EXISTS Musichub')
mycursor.execute('USE Musichub')
mycursor.execute("""CREATE TABLE IF NOT EXISTS songs (
    songno varchar(40) PRIMARY KEY,
    songname VARCHAR(40),
    category varchar(40),
    singer varchar(40),
    writer varchar(40),
    release_date int,
    duration int,
    album varchar(40))""")
mycursor.execute('ALTER TABLE songs MODIFY COLUMN duration float')
mycursor.execute("""CREATE TABLE IF NOT EXISTS signin (
    idname varchar(40) PRIMARY KEY,
    password varchar(20))""")

st = "INSERT IGNORE INTO signin (idname, password) VALUES (%s, %s)"
mycursor.execute(st, ('shreya', 't10'))
mycursor.execute(st, ('prachi', 't20'))
mycursor.execute(st, ('pawani', 't30'))
mydb.commit()

def firstpage():
    global signup
    signup = Tk()
    signup.title("ADMIN-signIN")
    width = signup.winfo_screenwidth()
    height = signup.winfo_screenheight()
    signup.geometry("%dx%d" % (width, height))
    signup.resizable(width=FALSE, height=FALSE)

    bg = Image.open('logbg.png')
    bgnew = ImageTk.PhotoImage(bg.resize((1366, 768), Image.BILINEAR))
    logonew = ImageTk.PhotoImage(Image.open('logo.png').resize((400, 400)))
    welcomebg = ImageTk.PhotoImage(Image.open("welcomebg.png").resize((1366, 768)))
    benhurlogo = ImageTk.PhotoImage(Image.open("benhurlogo.png").resize((70, 70)))

    canvas1 = Canvas(signup, width=1280, height=720)
    canvas1.pack(fill="both", expand=True)
    canvas1.create_image(0, 0, image=bgnew, anchor="nw")

    canvas2 = Canvas(signup, width=500, height=510, bg='white')
    canvas2.place(x=400, y=120)
    canvas2.create_text(250, 50, text='WELCOME', font=('broadway', 50, 'bold'), fill='BLACK')

    def try_signup():
        canvas2 = Canvas(signup, width=500, height=510, bg='white')
        canvas2.place(x=400, y=120)
        canvas2.create_text(250, 50, text='SIGN UP', font=('broadway', 50, 'bold'), fill='BLACK')
        Label(canvas2, text="Full Name", font=('Garamond', 15, 'bold')).place(x=60, y=100)
        Label(canvas2, text="Phone Number", font=('Garamond', 15, 'bold')).place(x=60, y=160)
        Label(canvas2, text="New Username", font=('Garamond', 15, 'bold')).place(x=60, y=220)
        Label(canvas2, text="New Password", font=('Garamond', 15, 'bold')).place(x=60, y=280)
        Label(canvas2, text="Already Have An Account?", font=('Garamond', 15, 'bold')).place(x=140, y=405)

        fname1_entry = Entry(canvas2, width=30, font=('Garamond', 15, 'bold'))
        fname1_entry.place(x=200, y=100)
        number1_entry = Entry(canvas2, width=30, font=('Garamond', 15, 'bold'))
        number1_entry.place(x=200, y=160)
        name1_entry = Entry(canvas2, width=30, font=('Garamond', 15, 'bold'))
        name1_entry.place(x=200, y=220)
        password1_entry = Entry(canvas2, width=30, font=('Garamond', 15, 'bold'), show="*")
        password1_entry.place(x=200, y=280)

        def final_signup():
            a = name1_entry.get()
            b = password1_entry.get()
            c = fname1_entry.get()
            d = number1_entry.get()
            if len(a) == 0 or len(b) == 0 or len(c) == 0 or len(d) == 0:
                msgbox.showwarning('ALERT', "Input Fields cannot be left Empty!")
            elif len(d) != 10 or not d.isdigit():
                msgbox.showerror('ERROR', 'Phone Number entered is not Valid.\n\nPlease Re-check!')
            elif len(b) < 8:
                Label(canvas2, text="Password must contain atleast 8 characters",
                      font=('Garamond', 9, 'bold'), bg='white', fg='red').place(x=60, y=310)
            else:
                mycursor.execute("INSERT IGNORE INTO signin (idname, password) VALUES (%s, %s)", (a, b))
                mydb.commit()
                msgbox.showinfo('Successful', 'Account Created Successfully!')
                final_login()

        Button(canvas2, text="Log In", font=('broadway', 15, 'bold'), width=25, height=1,
               bg='#00a2ed', fg='white', command=final_login).place(x=60, y=450)
        Button(canvas2, text="Sign Up", font=('broadway', 15, 'bold'), width=25, height=1,
               bg='red', fg='white', command=final_signup).place(x=60, y=350)

    def try_login(A, B):
        a = A.get()
        b = B.get()
        if len(a) == 0 or len(b) == 0:
            msgbox.showwarning('ALERT', 'Please enter valid value')
        else:
            mycursor.execute('SELECT * FROM signin')
            record = mycursor.fetchall()
            c = sum(1 for i in record if a == i[0] and b == i[1])
            if c == 1:
                canvas3 = Canvas(signup, width=1366, height=768, bg='white')
                canvas3.place(x=0, y=0)
                canvas3.create_image(0, 0, image=welcomebg, anchor='nw')
                canvas3.create_image(50, 250, image=logonew, anchor='nw')
                canvas3.create_image(500, 50, image=benhurlogo)
                canvas3.create_text(950, 50, text='Ben-Hur Public School ; PILIBHIT',
                                    font=('Bauhaus 93', 40, 'bold'), fill='white')
                canvas3.create_text(250, 130, text='NEW LEVEL OF \n SOUND\n EXPERIENCE',
                                    font=('Bauhaus 93', 40, 'bold'), fill='white')
                canvas3.create_text(700, 200, text='Designed By -',
                                    font=('Bauhaus 93', 34, 'bold'), fill='BLACK')
                canvas3.create_text(1070, 250, text='Shreya Agarwal \nPrachi Gangwar \nPavani Gupta',
                                    font=('Bauhaus 93', 30, 'bold'), fill='white')
                canvas3.create_text(670, 410, text='Guided By -',
                                    font=('Bauhaus 93', 34, 'bold'), fill='BLACK')
                canvas3.create_text(1070, 430, text='Shaktirish Kumar\nAgrawal',
                                    font=('Bauhaus 93', 30, 'bold'), fill='white')
                canvas3.create_text(1060, 520, text='(Computer Science PGT)',
                                    font=('Bauhaus 93', 30, 'bold'), fill='white')

                def exit1():
                    signup.destroy()

                Button(canvas3, text='NEXT', font=('broadway', 15, 'bold'), width=17, height=1,
                       bg='red', fg='white', command=exit1).place(x=1000, y=620)
            elif c == 0:
                msgbox.showerror('ERROR', 'Incorrect Username or Password!\n\nPlease Retry')

def final_login():        # <-- was "ef final_login():" missing the "d"
        canvas2 = Canvas(signup, width=500, height=510, bg='white')
        canvas2.place(x=400, y=120)
        canvas2.create_text(250, 50, text='WELCOME', font=('broadway', 50, 'bold'), fill='BLACK')
        Label(canvas2, text="USER NAME", font=('Garamond', 15, 'bold')).place(x=70, y=150)
        Label(canvas2, text="PASSWORD", font=('Garamond', 15, 'bold')).place(x=70, y=250)
        Label(canvas2, text="Don't Have An Account?", font=('Garamond', 15, 'bold')).place(x=140, y=405)

        name_entry = Entry(canvas2, width=30, font=('Garamond', 15, 'bold'))
        name_entry.place(x=200, y=150)
        password_entry = Entry(canvas2, width=30, font=('Garamond', 15, 'bold'), show="*")
        password_entry.place(x=200, y=250)

        Button(canvas2, text="Log In", font=('broadway', 15, 'bold'), width=25, height=1,
               bg='red', fg='white', command=lambda: try_login(name_entry, password_entry)).place(x=60, y=350)
        Button(canvas2, text="Sign Up", font=('broadway', 15, 'bold'), width=25, height=1,
               bg='#00a2ed', fg='white', command=try_signup).place(x=60, y=450)

        final_login()             
        signup.mainloop()         

firstpage()                   

# ─────────────────────────────────────────────
root = Tk()
root.geometry('1366x768')
root.configure(background='#CAE7DF')

st = "INSERT IGNORE INTO songs (songno,songname,category,singer,writer,release_date,duration,album) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"

val1  = ('s1',  'Ajabsi',      'romantic', 'krishnakumar kunnath', 'vishal dadlani',       2007, 4.01, 'om shanti om')
val2  = ('s2',  'Humdard',     'sad',      'arjit singh',          'mithoon sharma',       2014, 4.21, 'ek villian')
val3  = ('s3',  'Galliyan',    'romantic', 'ankit tiwari',         'manoj muntashir',      2014, 4.14, 'ek villian')
val4  = ('s4',  'Happier',     'sad',      'olivia rodrigo',       'olivia rodrigo',       2021, 3.55, 'sour')
val5  = ('s5',  'Perfect',     'pop',      'ed sheeran',           'ed sheeran',           2017, 4.23, 'divide')
val6  = ('s6',  'haule haule', 'romantic', 'sukhwinder singh',     'jaideep sahni',        2008, 4.23, 'rab ne bana di jodi')
val7  = ('s7',  'Char kadam',  'romantic', 'shaan',                'sawanand kirkire',     2014, 2.3,  'PK')
val8  = ('s8',  'Cupid',       'pop',      'fifty fifty',          'Keena',                2023, 3.54, 'the beginning')
val9  = ('s9',  'Musafir',     'sad',      'atif aslam',           'palak muchhal',        2017, 5.11, 'sweetie weds NRI')
val10 = ('s10', 'Mercy',       'party',    'badshah',              'badshah',              2017, 2.42, 'ONE')
val11 = ('s11', 'Khairiyat',   'sad',      'arjit singh',          'amitabh bhattacharya', 2019, 2.23, 'chhichhore')
val12 = ('s12', 'Hookah bar',  'party',    'himesh reshammiya',    'bunty rathore',        2012, 2.21, 'khiladi 789')

for val in [val1,val2,val3,val4,val5,val6,val7,val8,val9,val10,val11,val12]:
    mycursor.execute(st, val)
mydb.commit()

mycursor.execute('SELECT * FROM songs')
myresult = mycursor.fetchall()
def menu():
    menu_win = Toplevel()
    menu_win.geometry('1366x768')
    menu_win.title('Menu')
    m = Image.open('menubg.png')
    mnew = ImageTk.PhotoImage(m.resize((1366, 768)))
    Label(menu_win, image=mnew).place(x=0, y=0)
    Label(menu_win, text='>> M E N U', font=('Bauhaus 93', 40, 'bold'),
          bg='black', fg='white').place(x=0, y=5)

    def noti():
        k = Toplevel()
        k.geometry('1366x768')
        k.title('Notifications')
        C1 = Canvas(k, width=1366, height=768)
        C1.place(x=0, y=0)
        C1.create_image(0, 0, image=mnew, anchor='nw')
        C1.create_text(300, 40, text='N O T I F I C A T I O N S',
                       font=('Bauhaus 93', 40, 'bold'), fill='white')
        C1.create_text(500, 200, text='# Bored of old features? Check new Updates from\n play store right now',
                       font=('Bauhaus 93', 26, 'bold'), fill='white')
        C1.create_text(620, 220, text='http://play.google.com',
                       font=('helvetica', 26, 'underline'), fill='light blue')
        C1.create_text(500, 350, text='# OH! did you listen to this NEW SONG? NO? Go \nASAP and add it to your playlist !!',
                       font=('Bauhaus 93', 26, 'bold'), fill='white')
        C1.create_text(500, 500, text='# Listen to your favourite artist including Taylor \nSwift, Arjit Singh , Honey singh and many more \nad free all day',
                       font=('Bauhaus 93', 26, 'bold'), fill='white')

        def back2():
            k.destroy()

        Button(C1, text='BACK', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', width=20, height=2, command=back2).place(x=1000, y=600)
        k.mainloop()

    def policy():
        k = Toplevel()
        k.geometry('1366x768')
        k.title('Copyright Policy')
        C1 = Canvas(k, width=1366, height=768)
        C1.place(x=0, y=0)
        C1.create_image(0, 0, image=mnew, anchor='nw')
        C1.create_text(400, 40, text='C O P Y R I G H T  P O L I C Y',
                       font=('Bauhaus 93', 40, 'bold'), fill='white')
        C1.create_text(700, 400,
                       text='Hello, and thank you for visiting Music HUBs copyright policy page. Music Hub\n respects intellectual property rights and expects its users to do the same. If\nyou are a copyright holder and you believe that any of the copyrighted material,\nwhich is directly available via the Music Hub Service infringes your copyrighted\nwork, please let us know. A notice of alleged copyright infringement should\nbe sent to Music Hubs designated copyright agent at the following address:\nMusic Hub USA Inc.\nAttn: Legal Department, Copyright Agent\n4 World Trade Centre, 150 Greenwich Street,\n62nd Floor, New York, NY 10007\ninfringement-claim@MusicHub.com',
                       font=('Chilanka', 25, 'bold'), fill='white')

        def back2():
            k.destroy()

        Button(C1, text='BACK', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', width=20, height=2, command=back2).place(x=1000, y=600)

    def member():
        k = Toplevel()
        k.geometry('1366x768')
        k.title('Premium Membership')
        C1 = Canvas(k, width=1366, height=768)
        C1.place(x=0, y=0)
        C1.create_image(0, 0, image=mnew, anchor='nw')
        C1.create_text(400, 40, text='P R E M I U M  M E M B E R S H I P',
                       font=('Bauhaus 93', 40, 'bold'), fill='white')
        v = StringVar(k, "1")
        Radiobutton(C1, text="1 Month Gaana Plus 1.19$", variable=v, value=1, height=2,
                    font=("Bauhaus 93", 25, 'bold'), fg='black',
                    activebackground='powderblue', justify=LEFT).place(x=30, y=100)
        Radiobutton(C1, text="7 Month Gaana Plus 2.99$", variable=v, value=2, height=2,
                    font=("Bauhaus 93", 25, 'bold'), fg='black',
                    activebackground='powderblue', justify=LEFT).place(x=30, y=250)
        Radiobutton(C1, text="1 Year Gaana Plus 3.59$", variable=v, value=3, height=2,
                    font=("Bauhaus 93", 25, 'bold'), fg='black',
                    activebackground='powderblue', justify=LEFT).place(x=30, y=400)
        Radiobutton(C1, text="1 Month Gaana Plus(Trial) 0.12$", variable=v, value=4, height=2,
                    font=("Bauhaus 93", 25, 'bold'), fg='black',
                    activebackground='powderblue', justify=LEFT).place(x=30, y=550)

        def subs():
            p = Toplevel()
            p.geometry('1366x768')
            p.title('Premium Membership')
            C1 = Canvas(p, width=1366, height=768)
            C1.place(x=0, y=0)
            C1.create_image(0, 0, image=mnew, anchor='nw')
            C1.create_text(400, 40, text='>> PROCEED TO JOIN PREMIUMSHIP',
                           font=('Bauhaus 93', 40, 'bold'), fill='white')
            C1.create_text(200, 70, text='Choose How To Pay -->',
                           font=('Bauhaus 93', 20, 'bold'), fill='white')
            v1 = StringVar(p, "1")
            Radiobutton(C1, text="PhonePe", variable=v1, value=1,
                        font=("Bauhaus 93", 25, 'bold'), fg='black',
                        activebackground='powderblue', width=40, height=2).place(x=30, y=100)
            Radiobutton(C1, text="Googlepay", variable=v1, value=2,
                        font=("Bauhaus 93", 25, 'bold'), fg='black',
                        activebackground='powderblue', width=39, height=2).place(x=30, y=250)
            Radiobutton(C1, text="Paytm", variable=v1, value=3,
                        font=("Bauhaus 93", 25, 'bold'), fg='black',
                        activebackground='powderblue', width=40, height=2).place(x=30, y=400)
            Radiobutton(C1, text="Credit/Debit Card", variable=v1, value=4,
                        font=("Bauhaus 93", 25, 'bold'), fg='black',
                        activebackground='powderblue', width=40, height=2).place(x=30, y=550)

            def subs2():
                msgbox.showinfo('CONGRATS', 'Payment Successfull !\nEnjoy your ad-free music')
                p.after(1500, p.destroy)
                k.after(1500, k.destroy)

            def back2():
                p.destroy()

            Button(C1, text='C O N F I R M', font=('Bauhaus 93', 15, 'bold'),
                   bg='red', fg='white', command=subs2, width=40, height=3).place(x=850, y=520)
            Button(C1, text='B A C K', font=('Bauhaus 93', 15, 'bold'),
                   bg='black', fg='white', command=back2, width=40, height=3).place(x=850, y=620)
            p.mainloop()

        def back1():
            k.destroy()

        Button(C1, text='S U B S C R I B E', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', command=subs, width=40, height=3).place(x=850, y=520)
        Button(C1, text='B A C K', font=('Bauhaus 93', 15, 'bold'),
               bg='black', fg='white', command=back1, width=40, height=3).place(x=850, y=620)

    def EXIT():
        menu_win.destroy()

    Button(menu_win, text='NOTIFICATIONS', font=('Bauhaus 93', 25, 'bold'),
           fg='black', bg='#f9f9f9', command=noti, width=25, height=3).place(x=800, y=100)
    Button(menu_win, text='COPYRIGHT', font=('Bauhaus 93', 25, 'bold'),
           fg='black', bg='#f9f9f9', command=policy, width=25, height=3).place(x=800, y=300)
    Button(menu_win, text='MEMBERSHIP', font=('Bauhaus 93', 25, 'bold'),
           fg='black', bg='#f9f9f9', command=member, width=25, height=3).place(x=800, y=500)
    Button(menu_win, text='E X I T', font=('Bauhaus 93', 20, 'bold'),
           fg='WHITE', bg='red', command=EXIT, width=20, height=2).place(x=10, y=600)
    menu_win.mainloop()
def day():
    root.configure(background='#CAE7DF')
    C2.configure(bg='#020c1c')
    C5.configure(bg='#0ABAB5')
    C4.configure(bg='#B4F5F0')
    playbutton.configure(bg='#B4F5F0')
    mutebutton.configure(bg='#B4F5F0')
    sharebutton.configure(bg='#B4F5F0')
    lovebutton.configure(bg='#B4F5F0')
    aboutbutton.configure(bg='#B4F5F0')
    backbutton.configure(bg='#B4F5F0')
    nextbutton.configure(bg='#B4F5F0')
    Button(C1, text='Menu', font=('Bauhaus 93', 15, 'bold'), width=8,
           height=1, bg='cornsilk2', command=menu).place(x=1220, y=10)
    Button(C1, text='Playlists', font=('Bauhaus 93', 15, 'bold'), width=8,
           height=1, bg='cornsilk2', command=playlist).place(x=1220, y=70)
    Button(C1, text='Darkmode', font=('Bauhaus 93', 15, 'bold'), width=8,
           height=1, bg='cornsilk2', command=nyt).place(x=1220, y=130)
    Button(C1, text='Log Out', font=('Bauhaus 93', 15, 'bold'), width=8,
           height=1, bg='cornsilk2', command=logout).place(x=1220, y=190)


def nyt():
    root.configure(background='black')
    C2.configure(bg='black')
    C5.configure(bg='#C5C6D0')
    C4.configure(bg='#726E6D')
    playbutton.configure(bg='#726E6D')
    mutebutton.configure(bg='#726E6D')
    sharebutton.configure(bg='#726E6D')
    lovebutton.configure(bg='#726E6D')
    aboutbutton.configure(bg='#726E6D')
    backbutton.configure(bg='#726E6D')
    nextbutton.configure(bg='#726E6D')
    Button(C1, text='Menu', font=('Bauhaus 93', 15, 'bold'), bg='black',
           fg='white', width=8, height=1, command=menu).place(x=1220, y=10)
    Button(C1, text='Playlists', font=('Bauhaus 93', 15, 'bold'), bg='black',
           fg='white', width=8, height=1, command=playlist).place(x=1220, y=70)
    Button(C1, text='Daymode', font=('Bauhaus 93', 15, 'bold'), bg='black',
           fg='white', width=8, height=1, command=day).place(x=1220, y=130)
    Button(C1, text='Log Out', font=('Bauhaus 93', 15, 'bold'), bg='black',
           fg='white', width=8, height=1, command=logout).place(x=1220, y=190)


def logout():
    msgbox.showinfo('Success', 'Logged Out Successfully!')
    root.after(1000, root.destroy)


def playlist():
    k = Toplevel()
    k.geometry('1366x768')
    k.title('Playlists')
    pnew = ImageTk.PhotoImage(Image.open('playlistbg.png').resize((1366, 768)))
    canvas_bg = Canvas(k, width=1280, height=720)
    canvas_bg.pack(fill="both", expand=True)
    canvas_bg.create_image(0, 0, image=pnew, anchor="nw")
    canvas_bg.create_text(150, 40, text=' MY PLAYLIST',
                          font=('Bauhaus 93', 30, 'bold'), fill='white')

    def pop():
        pygame.mixer.stop()
        k.destroy()

    def play_1():
        top5.destroy()
        canvas_side1 = Canvas(k, width=500, height=450)
        canvas_side1.place(x=700, y=200)
        Label(k, text='R O M A N T I C', font=('Bauhaus 93', 18, 'bold'),
              fg='black', bg='white', width=40).place(x=700, y=100)
        Button(k, text='BACK', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', width=46, command=pop).place(x=700, y=600)
        Button(canvas_side1, text='Ajab Si', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s1).grid()
        Button(canvas_side1, text='Galliyan', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s3).grid()
        Button(canvas_side1, text='Haule Haule', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s6).grid()
        Button(canvas_side1, text='Char Kadam', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s7).grid()

    def play_2():
        top5.destroy()
        canvas_side2 = Canvas(k, width=500, height=450)
        canvas_side2.place(x=700, y=200)
        Label(k, text='H Y M N', font=('Bauhaus 93', 18, 'bold'),
              fg='black', bg='white', width=40).place(x=700, y=100)
        Button(k, text='BACK', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', width=46, command=pop).place(x=700, y=600)
        Button(canvas_side2, text='Happier', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s4).grid()
        Button(canvas_side2, text='Khairiyat', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s11).grid()
        Button(canvas_side2, text='Musafir', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s9).grid()
        Button(canvas_side2, text='Humdard', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s2).grid()

    def play_3():
        top5.destroy()
        canvas_side3 = Canvas(k, width=500, height=450)
        canvas_side3.place(x=700, y=200)
        Label(k, text='P A R T Y', font=('Bauhaus 93', 18, 'bold'),
              fg='black', bg='white', width=40).place(x=700, y=100)
        Button(k, text='BACK', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', width=46, command=pop).place(x=700, y=600)
        Button(canvas_side3, text='Mercy', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s10).grid()
        Button(canvas_side3, text='Hookah Bar', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s12).grid()
        Button(canvas_side3, text='---', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40).grid()
        Button(canvas_side3, text='---', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40).grid()

    def play_4():
        top5.destroy()
        canvas_side4 = Canvas(k, width=500, height=450)
        canvas_side4.place(x=700, y=200)
        Label(k, text='P O P', font=('Bauhaus 93', 18, 'bold'),
              fg='black', bg='white', width=40).place(x=700, y=100)
        Button(k, text='BACK', font=('Bauhaus 93', 15, 'bold'),
               bg='red', fg='white', width=46, command=pop).place(x=700, y=600)
        Button(canvas_side4, text='Perfect', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s5).grid()
        Button(canvas_side4, text='Cupid', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40, command=s8).grid()
        Button(canvas_side4, text='---', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40).grid()
        Button(canvas_side4, text='---', font=('Bauhaus 93', 18, 'bold'),
               bg='black', fg='white', width=40).grid()

    play1 = ImageTk.PhotoImage(Image.open("romantic.png"))
    play2 = ImageTk.PhotoImage(Image.open("sad.png"))
    play3 = ImageTk.PhotoImage(Image.open("party.png"))
    play4 = ImageTk.PhotoImage(Image.open("pop.png"))

    Button(k, image=play1, command=play_1).place(x=50, y=100)
    Button(k, image=play2, command=play_2).place(x=346, y=100)
    Button(k, image=play3, command=play_3).place(x=50, y=379)
    Button(k, image=play4, command=play_4).place(x=346, y=379)

    def EXIT():
        k.destroy()

    top5 = Button(k, text='EXIT', font=('Bauhaus 93', 15, 'bold'),
                  bg='red', fg='white', width=20, command=EXIT)
    top5.place(x=1000, y=620)
    k.mainloop()
# canvas for title
bg = ImageTk.PhotoImage(Image.open('menubg.png'))
C1 = Canvas(root, width=1400, height=240)
C1.pack(pady=10, padx=10)
C1.create_image(650, 2, image=bg)
C1.create_text(340, 40, text=' M U S I C  HUB', font=('Goudy Stout', 40, 'bold'), fill='white')

mb = Button(C1, text='Menu', font=('Bauhaus 93', 15, 'bold'),
            width=8, height=1, bg='cornsilk2', command=menu)
mb.place(x=1220, y=10)
Button(C1, text='Playlists', font=('Bauhaus 93', 15, 'bold'),
       width=8, height=1, bg='cornsilk2', command=playlist).place(x=1220, y=70)
Button(C1, text='Darkmode', font=('Bauhaus 93', 15, 'bold'),
       width=8, height=1, bg='cornsilk2', command=nyt).place(x=1220, y=130)
Button(C1, text='Log Out', font=('Bauhaus 93', 15, 'bold'),
       width=8, height=1, bg='cornsilk2', command=logout).place(x=1220, y=190)
# canvas for music display
C5 = Canvas(root, width=780, height=260, bg='#0ABAB5')
C5.create_text(290, 50, text='EVERYTHING', font=('broadway', 50, 'bold'),
               fill='white', activefill='black', tag='dlt')
C5.create_text(250, 125, text='BUT MUSIC', font=('broadway', 50, 'bold'),
               fill='black', activefill='white', tag='dlt')
C5.create_text(260, 220, text='Where words fail , music speaks...',
               font=('broadway', 15, 'bold'), fill='white', tag='dlt')
C5.place(x=570, y=268)

def prev():
    pygame.mixer.music.stop()
    C5.delete('dlt')
    C5.create_text(290, 50, text='EVERYTHING', font=('broadway', 50, 'bold'),
                   fill='white', activefill='black', tag='dlt')
    C5.create_text(250, 125, text='BUT MUSIC', font=('broadway', 50, 'bold'),
                   fill='black', activefill='white', tag='dlt')
    C5.create_text(260, 220, text='Where words fail , music speaks...',
                   font=('broadway', 15, 'bold'), fill='white', tag='dlt')

# song cover image
i0 = Image.open('cover 1.png') 
img0 = i0.resize((250,213),Image.BILINEAR) 
img1 = ImageTk.PhotoImage(img0) 
i0 = i0.resize((70, 70)) 
i1 = ImageTk.PhotoImage(i0) 
i2 = Image.open('cover 2.png') 
img2 = i2.resize((250,213),Image.BILINEAR) 
img3 = ImageTk.PhotoImage(img2) 
i2 = i2.resize((70, 70)) 
i3 = ImageTk.PhotoImage(i2) 
i4 = Image.open('cover 3.png') 
img4 = i4.resize((250,213),Image.BILINEAR) 
img5 = ImageTk.PhotoImage(img4) 
i4 = i4.resize((70, 70)) 
i5 = ImageTk.PhotoImage(i4) 
i6 = Image.open('cover 4.png') 
img6 = i6.resize((250,213),Image.BILINEAR) 
img7 = ImageTk.PhotoImage(img6) 
i6 = i6.resize((70, 70)) 
i7 = ImageTk.PhotoImage(i6)
i8 = Image.open('cover 5.png') 
img8 = i8.resize((250,213),Image.BILINEAR) 
img9 = ImageTk.PhotoImage(img8) 
i8 = i8.resize((70, 70)) 
i9 = ImageTk.PhotoImage(i8) 
iA = Image.open('cover 6.png') 
imgA = iA.resize((250,213),Image.BILINEAR) 
imgB = ImageTk.PhotoImage(imgA) 
iA = iA.resize((70, 70)) 
iB = ImageTk.PhotoImage(iA) 
iC = Image.open('cover 7.png') 
imgC = iC.resize((250,213),Image.BILINEAR) 
imgD = ImageTk.PhotoImage(imgC) 
iC = iC.resize((70, 70)) 
iD = ImageTk.PhotoImage(iC) 
iE = Image.open('cover 8.png') 
imgE = iE.resize((250,213),Image.BILINEAR) 
imgF = ImageTk.PhotoImage(imgE) 
iE = iE.resize((70, 70)) 
iF = ImageTk.PhotoImage(iE) 
iG = Image.open('cover 9.png') 
imgG = iG.resize((250,213),Image.BILINEAR) 
imgH = ImageTk.PhotoImage(imgG) 
iG = iG.resize((70, 70)) 
iH = ImageTk.PhotoImage(iG) 
iI = Image.open('cover 10.png') 
imgI = iI.resize((250,213),Image.BILINEAR) 
imgJ = ImageTk.PhotoImage(imgI) 
iI = iI.resize((70, 70)) 
iJ = ImageTk.PhotoImage(iI)
iK = Image.open('cover 11.png') 
imgK = iK.resize((250,213),Image.BILINEAR) 
imgL = ImageTk.PhotoImage(imgK) 
iK = iK.resize((70, 70)) 
iL = ImageTk.PhotoImage(iK) 
iM = Image.open('cover 12.png') 
imgM = iM.resize((250,213),Image.BILINEAR) 
imgN = ImageTk.PhotoImage(imgM) 
iM = iM.resize((70, 70)) 
iN = ImageTk.PhotoImage(iM) 
iO = Image.open('playB.png') 
iO = iO.resize((70, 70)) 
iP = ImageTk.PhotoImage(iO) 
iQ = Image.open('nextB.png') 
iQ = iQ.resize((70, 70)) 
iR = ImageTk.PhotoImage(iQ) 
iS = Image.open('backB.png') 
iS = iS.resize((70, 70)) 
iT = ImageTk.PhotoImage(iS) 
iU = Image.open('muteB.png') 
iU = iU.resize((70, 70)) 
iV = ImageTk.PhotoImage(iU) 
iW = Image.open('loveB.png') 
iW = iW.resize((70, 70)) 
iX = ImageTk.PhotoImage(iW) 
iY = Image.open('menuB.png') 
iY = iY.resize((70, 70)) 
iZ = ImageTk.PhotoImage(iY) 
IA = Image.open('unmuteB.png')
IA = IA.resize((70, 70)) 
IB = ImageTk.PhotoImage(IA) 
IC = Image.open('newloveB.png') 
IC = IC.resize((70, 70)) 
ID = ImageTk.PhotoImage(IC) 
IE = Image.open('shareB.png') 
IE = IE.resize((70, 70)) 
IF = ImageTk.PhotoImage(IE) 
IG = Image.open('share1.png') 
IG = IG.resize((70, 70)) 
IH = ImageTk.PhotoImage(IG) 
II = Image.open('share2.png') 
II = II.resize((70, 70)) 
IJ = ImageTk.PhotoImage(II) 
IK = Image.open('share3.png') 
IK = IK.resize((70, 70)) 
IL = ImageTk.PhotoImage(IK) 
IM = Image.open('share4.png') 
IM = IM.resize((70, 70)) 
IN = ImageTk.PhotoImage(IM) 
IO = Image.open('prevB.png') 
IO = IO.resize((30, 30)) 
IP = ImageTk.PhotoImage(IO) 
# song functions :- 
pygame.mixer.init() # initialise the pygame 
n,b=0,0 
length=0 
def play_song(num, title, duration_text, img):
    global n, b, loved
    n, b = num, num
    loved = True
    lovebutton.config(image=iX)
    pygame.mixer.music.load(f"song {num}.mp3")
    pygame.mixer.music.play(loops=0)
    C5.delete('dlt')
    C4.delete('dlt')
    C5.create_image(200, 130, image=img, tag='dlt')
    mycursor.execute(f"SELECT singer FROM songs WHERE songno='s{num}'")
    display = mycursor.fetchall()
    C5.create_text(600, 90, text=display[0][0], font=('verdana', 15, 'bold'), fill='white', tag='dlt')
    C5.create_text(420, 90, text='singer -', font=('verdana', 15, 'bold'), fill='black', tag='dlt')
    C5.create_text(550, 40, text=title, font=('verdana', 40, 'bold'), fill='white', tag='dlt')
    C4.create_text(750, 39, text=duration_text, font=('verdana', 20, 'bold'), tag='dlt')
    Button(C5, image=IP, command=prev).place(x=10, y=10)

def s1():
    play_song(1, 'Ajab Si', '4:01', img1)
    back()

def s2():
    play_song(2, 'Humdard', '4:21', img3)

def s3():
    play_song(3, 'Galliyan', '4:14', img5)

def s4():
    play_song(4, 'Happier', '3:55', img7)

def s5():
    play_song(5, 'Perfect', '4:23', img9)

def s6():
    play_song(6, 'Haule Haule', '4:23', imgB)

def s7():
    play_song(7, 'Char Kadam', '2:30', imgD)

def s8():
    play_song(8, 'Cupid', '3:54', imgF)

def s9():
    play_song(9, 'Musafir', '5:11', imgH)

def s10():
    play_song(10, 'Mercy', '2:42', imgJ)

def s11():
    play_song(11, 'Khairiyat', '2:23', imgL)

def s12():
    play_song(12, 'Hookah Bar', '2:21', imgN)
    abc()
############################################# def abc(): 
Button(C2, text=' char kadam ', 
font=('Bauhaus 93', 20, 'bold'), 
image=iD, 
compound=LEFT, 
command=s7, 
activebackground='black', 
activeforeground='white', 
highlightbackground='black', 
highlightcolor='white', 
width=500, 
height=40).place(x=25, y=20) 
Button(C2, text=' Cupid ', 
font=('Bauhaus 93', 20, 'bold'), 
image=iF, 
compound=LEFT, 
command=s8, 
activebackground='black', 
activeforeground='white', 
highlightbackground='black', 
highlightcolor='white', 
width=500, 
height=40).place(x=25, y=80) 
Button(C2, text=' Musafir ', 
font=('Bauhaus 93', 20, 'bold'), 
image=iH, 
compound=LEFT, 
command=s9,
activebackground='black', 
activeforeground='white', 
highlightbackground='black', 
highlightcolor='white', 
width=500, 
height=40).place(x=25, y=140) 
Button(C2, text=' Mercy ', font=('Bauhaus 93', 20, 'bold'), 
image=iJ, 
compound=LEFT, 
command=s10, 
activebackground='black', 
activeforeground='white', 
highlightbackground='black', 
highlightcolor='white', 
width=500, 
height=40).place(x=25, y=200) 
Button(C2, text=' Khairiyat ', font=('Bauhaus 93', 20, 'bold'), 
image=iL, 
compound=LEFT, 
command=s11, 
activebackground='black', 
activeforeground='white', 
highlightbackground='black', 
highlightcolor='white', 
width=500, 
height=40).place(x=25, y=260) 
Button(C2, text=' HookahBar ', font=('Bauhaus 93', 20, 'bold'), 
image=iN, 
compound=LEFT, 
command=s12, 
activebackground='black', 
activeforeground='white', 
highlightbackground='black', 
highlightcolor='white',
width=500, 
height=40).place(x=25, y=320) 
bck=Button(C2, text='B a c k', 
font=('helvetica',10,'bold'), 
width=10, 
fg='white', 
bg='black', 
command=back).place(x=450, y=390) 
def make_song_button(parent, text, img, command, y):
    Button(parent, text=text, font=('Bauhaus 93', 20, 'bold'),
           image=img, compound=LEFT, command=command,
           activebackground='black', activeforeground='white',
           highlightbackground='black', highlightcolor='white',
           width=500, height=40).place(x=25, y=y)

def back():
    make_song_button(C2, ' Ajab-Si ',   i1, s1, 20)
    make_song_button(C2, ' Humdard ',   i3, s2, 80)
    make_song_button(C2, ' Galliyaan ', i5, s3, 140)
    make_song_button(C2, ' Happier ',   i7, s4, 200)
    make_song_button(C2, ' Perfect ',   i9, s5, 260)
    make_song_button(C2, ' Haule ',     iB, s6, 320)
    Button(C2, text='N e x t', font=('helvetica', 10, 'bold'),
           width=10, bg='black', fg='white', command=abc).place(x=450, y=390)
#canvas for songs 
C2=Canvas(root,bg='#020c1c', width=550,height=480) 
C2.pack(side=BOTTOM,anchor='sw',pady=5,padx=15) 
nxt=Button(C2,text='N e x t',font=('helvetica',10,'bold'),width=10,bg='black',fg='white',command=abc ).place(x=450,y=390) 
# song button in C2 
# canvas for songs
C2 = Canvas(root, bg='#020c1c', width=550, height=480)
C2.pack(side=BOTTOM, anchor='sw', pady=5, padx=15)

Button(C2, text='N e x t', font=('helvetica', 10, 'bold'),
       width=10, bg='black', fg='white', command=abc).place(x=450, y=390)

# initial song buttons
make_song_button(C2, ' Ajab-Si ',   i1, s1, 20)
make_song_button(C2, ' Humdard ',   i3, s2, 80)
make_song_button(C2, ' Galliyaan ', i5, s3, 140)
make_song_button(C2, ' Happier ',   i7, s4, 200)
make_song_button(C2, ' Perfect ',   i9, s5, 260)
make_song_button(C2, ' Haule ',     iB, s6, 320)

def xyz():
    C3 = Canvas(root, width=700, height=500, bg='black')
    C3.pack(side=BOTTOM, anchor='se', pady=10, padx=10)

# canvas for play buttons
C4 = Canvas(root, width=780, height=150, bg='#B4F5F0')
C4.place(x=570, y=540)

def share():
    seet = Toplevel(background='lavender blush3', cursor='arrow')
    x = root.winfo_x()
    y = root.winfo_y()
    seet.geometry("%dx%d+%d+%d" % (350, 170, x + 500, y + 270))
    seet.maxsize(350, 170)
    seet.title('Share your favorites NOW')

    def sare():
        Label(seet, text='Shared successfully!',
              font=('chilanka', 13, 'bold')).place(x=105, y=95)
        seet.after(1500, seet.destroy)

    def stat():
        if shareb1['state'] == NORMAL:
            shareb1['state'] = DISABLED
        else:
            shareb1['state'] = NORMAL

    Button(seet, image=IH, command=stat,
           activebackground='grey', highlightcolor="gray").place(x=0, y=10)
    Button(seet, image=IJ, command=stat,
           highlightcolor="gray").place(x=90, y=10)
    Button(seet, image=IL, command=stat,
           highlightcolor="gray").place(x=180, y=10)
    Button(seet, image=IN, command=stat,
           highlightcolor="gray").place(x=270, y=10)

    shareb1 = Button(seet, text='SHARE', fg='white', font=('bold'),
                     bg='greenyellow', command=sare,
                     width=38, height=2, state=DISABLED)
    shareb1.place(x=0, y=120)
    seet.mainloop()
#PAUSE BUTTON 
global paused
paused = False

def play(is_paused):
    global paused
    paused = is_paused
    if paused:
        pygame.mixer.music.unpause()
        paused = False
    else:
        pygame.mixer.music.pause()
        paused = True

songs = [s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12]

def forward():
    if n != 0:
        songs[n % 12]()  

def backward():
    if b != 0:
        songs[(b - 2) % 12]() 
# Mute button
muted = False

def mute():
    global muted
    if muted:
        pygame.mixer.music.set_volume(0.8)
        muted = False
        mutebutton.config(image=IB)
    else:
        pygame.mixer.music.set_volume(0)
        muted = True
        mutebutton.config(image=iV)

loved = True

def love():
    global loved
    if n != 0:
        if loved:
            lovebutton.config(image=ID)
            loved = False
        else:
            lovebutton.config(image=iX)
            loved = True
def about():
    if n != 0:
        C5.create_text(420, 120, text='writer -', font=('verdana', 15, 'bold'), fill='black', tag='dlt')
        C5.create_text(420, 150, text='released -', font=('verdana', 15, 'bold'), fill='black', tag='dlt')
        C5.create_text(420, 180, text='duration -', font=('verdana', 15, 'bold'), fill='black', tag='dlt')
        C5.create_text(420, 210, text='album -', font=('verdana', 15, 'bold'), fill='black', tag='dlt')

        mycursor.execute(f"SELECT writer, release_date, duration, album FROM songs WHERE songno='s{n}'")
        display = mycursor.fetchall()
        C5.create_text(560, 120, text=display[0][0], font=('verdana', 15, 'bold'), fill='white', tag='dlt')
        C5.create_text(560, 150, text=display[0][1], font=('verdana', 15, 'bold'), fill='white', tag='dlt')
        C5.create_text(560, 180, text=display[0][2], font=('verdana', 15, 'bold'), fill='white', tag='dlt')
        C5.create_text(560, 210, text=display[0][3], font=('verdana', 15, 'bold'), fill='white', tag='dlt')


# player buttons
playbutton = Button(C4, image=iP, command=lambda: play(paused), bd=0, bg='#B4F5F0')
playbutton.place(x=350, y=80)

nextbutton = Button(C4, image=iR, command=forward, bd=0, bg='#B4F5F0')
nextbutton.place(x=450, y=80)

backbutton = Button(C4, image=iT, command=backward, bd=0, bg='#B4F5F0')
backbutton.place(x=250, y=80)

mutebutton = Button(C4, image=IB, command=mute, bd=0, activebackground='black', bg='#B4F5F0')
mutebutton.place(x=150, y=80)

lovebutton = Button(C4, image=iX, command=love, bd=0, bg='#B4F5F0')
lovebutton.place(x=550, y=80)

aboutbutton = Button(C4, image=iZ, command=about, bd=0, bg='#B4F5F0')
aboutbutton.place(x=650, y=80)

sharebutton = Button(C4, image=IF, command=share, bd=0, bg='#B4F5F0')
sharebutton.place(x=50, y=80)

scrollnew = PhotoImage(file="scroll.png")
C4.create_image(350, 25, image=scrollnew)

root.mainloop()