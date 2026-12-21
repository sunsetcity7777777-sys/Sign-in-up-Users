# --- Sign-In/Up Usering [💻Technologic : Python [Tkinter]] 
import tkinter                     # 🎗️ استفاده از کتابخانه Tk
import re                          # 🎗️ برای استفاده از فرمت صحیح ایمیل کاربر
import random                      # 🎗️ برای رندوم گرفتن یک پسوورد یک بار مصرف کاربر
import json                        # 🎗️ برای سیو/لود کردن اطلاعات کاربران
from tkinter import messagebox     # 🎗️ برای نمایش دادن پیغام های GUI
from tkinter import ttk            # 🎗️ یک چیز اختیاری - برای راحتی بیشتر روی کدهای tk
from tkinter import*               # 🎗️ فراخوانی تمامی آیتم های tk مثل دکمه،لیبل و غیره..

# -- 🏛️Class --
class Saving_User :
    def __init__(self, NAME, MOBILE, GENDER, AGE, EMAIL, PASSWORD, CHILDERNS, SISTERS, BROTHERS):
        self.name,self.mobile,self.gender,self.age,self.email,self.password,self.childerns,self.sisters,self.brothers = NAME,MOBILE,GENDER,AGE,EMAIL,PASSWORD,CHILDERNS,SISTERS,BROTHERS
    def Save (self):
        data = self.__dict__
        try:
            with open ("Save_Users.json", "r", encoding="utf-8") as f:
                users = json.load(f)
                if not isinstance(users, list):  users = [users]
        except (FileNotFoundError, json.JSONDecodeError):
            users = []
        # بررسی ایمیل تکراری
        for i, user in enumerate(users):
            if user.get("email") == self.email:
                users[i] = data
                break
        else:
            users.append(data)
        with open ("Save_Users.json", "w", encoding="utf-8") as f:
            json.dump (users, f, ensure_ascii=False, indent=4)
        print ("✅Success Saved this user")
    def Load (self, email=None, name=None):
        try :
            with open ("Save_Users.json", "r", encoding="utf-8") as f:
                users = json.load(f)
                if not isinstance(users, list):  users = [users]
                for data in users:
                    if data.get("email") == email and data.get("name") == name:
                        self.name,self.mobile,self.gender,self.age,self.email,self.password,self.childerns,self.sisters,self.brothers = data.get("name", ""),data.get("mobile", ""),data.get("gender", ""),data.get("age", ""),data.get("email", ""),data.get("password", ""),data.get("childerns", ""),data.get("sisters", ""),data.get("brothers", "")
                        return True
                return False
        except FileNotFoundError :
            messagebox.showerror ("ERROR!","❌ظاهرا قبلا هیچ ثبت نامی نکردی!")
        return False

user_saved = Saving_User ("","","","","","","","","") # 🎗️ سیو نگه داشتن اطلاعات کاربران
# -- 🧩function --
def RandomPassword():
    new_password=random.choice(passwords)
    lab_password.config(text=new_password)

def SignIn(duration):
    global user_saved
    name,mobile,gender,age,email,password,chi,sis,bro = ent_name.get(),ent_mobile.get(),gender_var.get(),ent_age.get(),ent_email.get(),ent_password.get(),childern.get(),sister.get(),brother.get()
    if duration == "sign-in":
        if not name or not mobile or not gender or not age or not email or not password or not chi or not sis or not bro:
            messagebox.showerror("ERROR !"," فیلد هارا خالی نگذار ")
            return
        if not mobile.isdigit()or len (mobile) !=11:
            messagebox.showerror("ERROR !"," خطای (موبایل) باید 11 رقم باشد ")
            return
        if gender not in["مرد","زن"]:
            messagebox.showerror("ERROR !"," خطای (جنسیت) جنسیت باید انتخاب شود ")
            return
        if not age.isdigit():
            messagebox.showerror("ERROR !"," خطای (سن) باید شماره باشد ")
            return
        if not chi.isdigit() or not sis.isdigit() or not bro.isdigit(): 
            messagebox.showerror("ERROR !"," خطای (خانواده) باید عدد باشد ")
            return   
        pattern=r'^[\w\.-]+@[\w\.-]+\.\w+$'
        if not re.match (pattern,email):
            messagebox.showerror("ERROR !"," خطای (ایمیل) ایمیل وارد شده صحیح نیست ")
            return
        if len (password)!=8 or not (password)==raning_passwor: 
            messagebox.showerror("ERROR !"," خطای (رمز ورود) رمز ورود باید طبق شماره قرمز رنگ و 8 کاراکتر باشد ")
            return
        user_saved.name,user_saved.mobile,user_saved.gender,user_saved.age,user_saved.email,user_saved.password,user_saved.childerns,user_saved.sisters,user_saved.brothers = name,mobile,gender,age,email,password,chi,sis,bro
        user_saved.Save()
        but.config(text="$ ثبت با موفقیت انجام شد $",bg="green") 
        messagebox.showinfo("SUCCESS", "ثبت مشخصات با موفقیت انجام شد!")
    if duration == "sign-up":
        but_load_user.config (text="تایید",bg="green",fg="white",width=30)
        but.config(text="",bg="white",state="disabled")  #🎗️ غیرفعال شدن پشت صحفه
        login_email , login_name = email , name
        if not login_email or not login_name:
            messagebox.showinfo("INFO !"," کاربر عزیز فقط (نام و ایمیل) که ثبت نام کرده بودی،بدون فاصله اضافی وارد کن")
            return
        if user_saved.Load(login_email,login_name):
            messagebox.showinfo ("INFO", "✅بسیار خوب دوست عزیز، شما ثبت نام کرده بودی. باید منتظر پیام عالی از پیج تلگراممون باشی.!")
            #🎗️ پاک کردن اطلاعات قبلی Entryها
            ent_name.delete(0, END)
            ent_mobile.delete(0, END)
            ent_age.delete(0, END)
            ent_email.delete(0, END)
            ent_password.delete(0, END)
            childern.delete(0, END)
            sister.delete(0, END)
            brother.delete(0, END)
            #🎗️ نمایش اطلاعات کاربر ذخیره شده
            ent_name.insert(0, user_saved.name)
            ent_mobile.insert(0, user_saved.mobile)
            gender_var.set(user_saved.gender)
            ent_age.insert(0, user_saved.age)
            ent_email.insert(0, user_saved.email)
            ent_password.insert(0, user_saved.password)
            childern.insert(0, user_saved.childerns)
            sister.insert(0, user_saved.sisters)
            brother.insert(0, user_saved.brothers)
        else:
            messagebox.showerror("ERROR !","❌ ایمیل یا نام اشتباه است یا اصلا کاربری با این مشخصات ثبت نشده است!")

# -- Create Window🪟 --
window=tkinter.Tk()
window.geometry("400x600")
window.resizable(False,False)
window.title("ورودی کاربران")
fre=Frame(window) 
fre.place(relx=0.5,rely=0.5,anchor="center")

# -- Design Window🎨 --
Label(fre,text="↓ نام را وارد کن ",bg="red",fg="white").pack()
ent_name=Entry(fre)
ent_name.pack()

Label(fre,text="↓ شماره موبایل وارد کن ",bg="orange",fg="white").pack()
ent_mobile=Entry(fre)
ent_mobile.pack()

Label(fre,text="↓ جنسیت را وارد کن ",bg="black",fg="white").pack()
gender_var=tkinter.StringVar()
gender_menu=ttk.Combobox(fre,textvariable=gender_var,values=["مرد","زن"],state="readonly")
gender_menu.pack()

Label(fre,text="↓ سن را وارد کن ",bg="yellow").pack()
ent_age=Entry(fre)
ent_age.pack()

Label(fre,text="↓ اعضای خانواده را وارد کن,,, برای نداشتن 0 انتخاب کن",bg="green",fg="white").pack()
Label(fre,text=" ↓ فرزندان",bg="brown",fg="white").pack()
childern=Entry(fre)
childern.pack()
Label(fre,text=" ↓ خواهر",bg="pink").pack()
sister=Entry(fre)
sister.pack()
Label(fre,text=" ↓ برادر",bg="blue",fg="white").pack()
brother=Entry(fre)
brother.pack()

Label(fre,text=" ایمیل را وارد کن ",bg="purple",fg="white").pack()
ent_email=Entry(fre,width=50) 
ent_email.pack()

Label(fre,text="↓ ( برای ورود خود درج قرمز صحیح وارد کن) رمز ورود یک بار مصرف را وارد کن ",bg="white",fg="black").pack()
ent_password=Entry(fre,show="*")
ent_password.pack()

passwords=["178543699","47825439","84125763","47555847","55552316","66935788","02483400","46001470","11125476","56552488"]
raning_passwor=random.choice(passwords)

lab_password=Label(fre,text=raning_passwor,fg="red")
lab_password.pack() 

but_random_password = Button(fre, text=" تغییر رمز ", bg="gold", command= RandomPassword, border=5)
but_random_password.pack(pady= 10)

but=Button(fre,text=" ثبت مشخصات ", width=20 ,bg="navy",fg="white",command=lambda: SignIn("sign-in"), border=7)
but.pack(pady=20)

but_load_user = Button(fre,text=" از قبل ثبت نام کردم! ", fg="navy",command=lambda: SignIn("sign-up"), border=6)
but_load_user.pack(pady=7)

# -- Window Opens🪟 Run App --
window.mainloop()