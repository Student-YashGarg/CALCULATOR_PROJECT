from customtkinter import *
from tkinter import*
from tkinter import messagebox
# import RBS
# from customtkinter import messagebox

myroot=CTk()
myroot.geometry('370x325')#'370x325'
myroot.resizable(0,0)
myroot.config(bg="#161c30")
myroot.title("Calculator-By-¥∆$# ₲@₹₲")
myroot.iconbitmap("calc_icon.ico")
#Entry_box
textfield=CTkEntry(myroot,justify="center",height=30,text_color="cyan",font=('verdana',25),border_color="cyan",fg_color="#161c30",bg_color='cyan')
textfield.pack(fill=X,padx=5,pady=10)


#Function
def click(event):
    b = event.widget.master  # Get the parent widget
    btn_text = b.cget("text")  # Get the text from the button using cget
    
    if btn_text=='Ans':
        try:
            result=eval(textfield.get())
            textfield.delete(0,END)
            textfield.insert(END,result)
        except SyntaxError:
            messagebox.showerror('Error','Invalid Syntax!') 
        except NameError:
             messagebox.showerror('Error','Invalid keyword!')    
        except ZeroDivisionError:
            messagebox.showerror("Error","Can't Divide by Zero")  
        return
    
    elif btn_text=="X":
        textfield.insert(END,"*")
        return
    elif btn_text=="C":
        textfield.delete(0,END)
        return
    elif btn_text=="<--":
        ex=textfield.get()
        ex=ex[0:len(ex)-1]
        textfield.delete(0,END)
        textfield.insert(0,ex)
        return
    else:
        textfield.insert(END, btn_text) 

 

#Button_Frame  
btnframe=CTkFrame(myroot,width=380,height=600,fg_color="#161c30",bg_color="#161c30")
btnframe.propagate(0)
btnframe.pack(side=TOP,anchor=W,padx=10)

temp=1
for i in range(0,3):
    for j in range(0,3):
        btn=CTkButton(btnframe,text=str(temp),width=80,height=50,bg_color="#161c30",fg_color="#005271",font=('verdana',25))
        btn.grid(row=i,column=j,pady=1,padx=1)
        temp+=1
        btn.bind('<Button-1>',click)
   
bracket1=CTkButton(btnframe,text="(",width=80,height=50,bg_color="#161c30",font=('verdana',25))
bracket1.grid(row=3,column=0,pady=1,padx=1)
bracket1.bind('<Button-1>',click)

zero=CTkButton(btnframe,text=0,width=80,height=50,bg_color="#161c30",fg_color="#005271",font=('verdana',25))
zero.grid(row=3,column=1,pady=1,padx=1)
zero.bind('<Button-1>',click)

bracket2=CTkButton(btnframe,text=")",width=80,height=50,bg_color="#161c30",font=('verdana',25))
bracket2.grid(row=3,column=2,pady=1,padx=1)
bracket2.bind('<Button-1>',click)

plus=CTkButton(btnframe,text="+",width=100,height=50,bg_color="#161c30",fg_color="palegoldenrod",font=('verdana',25,'bold'),text_color="black")
plus.grid(row=0,column=3,pady=1,padx=1) 
plus.bind('<Button-1>',click)

minus=CTkButton(btnframe,text="-",width=100,height=50,bg_color="#161c30",font=('verdana',25,'bold'),fg_color="orange",text_color="black")
minus.grid(row=1,column=3,pady=1,padx=1)
minus.bind('<Button-1>',click)

prod=CTkButton(btnframe,text="X",width=100,height=50,bg_color="#161c30",font=('verdana',25,'bold'),fg_color="palegoldenrod",text_color="black")
prod.grid(row=2,column=3,pady=1,padx=1)
prod.bind('<Button-1>',click)

div=CTkButton(btnframe,text="/",width=100,height=50,bg_color="#161c30",font=('verdana',25,'bold'),fg_color="orange",text_color="black")
div.grid(row=3,column=3,pady=1,padx=1)
div.bind('<Button-1>',click)

dot=CTkButton(btnframe,text=".",width=80,height=50,bg_color="#161c30",font=('verdana',25))
dot.grid(row=4,column=0,pady=1,padx=1)  
dot.bind('<Button-1>',click)

back=CTkButton(btnframe,text="<--",width=80,height=50,bg_color="#161c30",fg_color="cyan3",font=('verdana',20,'bold'))
back.grid(row=4,column=1,pady=1,padx=1)
back.bind('<Button-1>',click)

clear=CTkButton(btnframe,text="C",width=80,height=50,bg_color="#161c30",fg_color="coral2",font=('verdana',25,'bold'))
clear.grid(row=4,column=2,pady=1,padx=1)
clear.bind('<Button-1>',click)

ans=CTkButton(btnframe,text="Ans",width=100,height=50,bg_color="#161c30",fg_color="green",font=('verdana',20,'bold'))
ans.grid(row=4,column=3,pady=1,padx=1)    
ans.bind('<Button-1>',click)

def enterclick(event):
            try:
                result=eval(textfield.get())
                textfield.delete(0,END)
            except SyntaxError:
                messagebox.showerror('Error','Invalid Syntax!') 
            except NameError:
                messagebox.showerror('Error','Invalid Keyword!')   
            except ZeroDivisionError:
                messagebox.showerror("Error","Can't Divide by Zero")
            finally:
                textfield.insert(END,result)
            return
        
textfield.bind('<Return>',enterclick)

#>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>.
import math as m
from tkinter import simpledialog, messagebox

# sci_calc_function
def sci_calc_function(event):
    c = event.widget.master
    btntext = c.cget("text")
    text_value = textfield.get()
    answer = ''
    
    try:
        if btntext == "ToDeg":
            answer = str(m.degrees(float(text_value)))
        elif btntext == "ToRed":
            answer = str(m.radians(float(text_value)))
        
        elif btntext == "X!":
            try:
                answer = str(m.factorial(int(text_value)))
            except ValueError:
                messagebox.showerror('Error', "Please Enter Int value Only!")
                return
        
        elif btntext == "Sinθ":
            answer = str(m.sin(m.radians(float(text_value))))
        elif btntext == "Cosθ":
            answer = str(m.cos(m.radians(float(text_value))))
        elif btntext == "Tanθ":
            answer = str(m.tan(m.radians(float(text_value))))
        
        elif btntext == "√":
            answer = str(m.sqrt(float(text_value)))
        
        elif btntext == "X²":
            answer = str(m.pow(float(text_value), 2))
        elif btntext == "X³":
            answer = str(m.pow(float(text_value), 3))
            
        elif btntext == "^":
            if text_value=='':
                messagebox.showerror('Error', "Invalid input! Please enter a Base value first.")
            else:
                power = simpledialog.askfloat("Power", "Enter Exponential Value")
                answer = str(m.pow(float(text_value), power))
        
        elif btntext == "X⁻¹":
            try:
                answer = str(1 / float(text_value))
            except ZeroDivisionError:
                messagebox.showerror('Error', "Division by zero is not allowed.")
                return
        
        elif btntext == "lg":
            answer = str(m.log10(float(text_value)))
    
    except ValueError:
        messagebox.showerror('Error', "Invalid input! Please enter a numeric value.")
        return

    # Update the text field with the result
    textfield.delete(0, 'end')
    textfield.insert(0, answer)

        
#Sci_Frame
sci_frame=CTkFrame(myroot,width=380,height=300,fg_color="#161c30",bg_color="#161c30")
sci_frame.propagate(0)
#SC_BUTTON CREATION
#to_red_button
to_red_btn=CTkButton(sci_frame,text="ToRed",font=("verdana",20),width=80,height=40)
to_red_btn.grid(row=0,column=0,padx=1)

#to_deg_button
to_deg_btn=CTkButton(sci_frame,text="ToDeg",font=("verdana",20),width=80,height=40)
to_deg_btn.grid(row=0,column=1,padx=1)

#log button
log_btn=CTkButton(sci_frame,text="lg",font=("verdana",20),width=80,height=40)
log_btn.grid(row=0,column=2,padx=1)

#sin_button
sin_btn=CTkButton(sci_frame,text="Sinθ",font=("verdana",20,"bold"),width=100,height=40)
sin_btn.grid(row=0,column=3,padx=1,pady=1)


# #fact_button
fact_btn=CTkButton(sci_frame,text="X!",font=("verdana",20),width=80,height=40)
fact_btn.grid(row=1,column=0)

#sqrt_button
sqrt_btn=CTkButton(sci_frame,text="√",font=("verdana",20),width=80,height=40)
sqrt_btn.grid(row=1,column=1)

#Pow_button
pow_btn=CTkButton(sci_frame,text="^",font=("verdana",20),width=80,height=40)
pow_btn.grid(row=1,column=2)

#cos_button
cos_btn=CTkButton(sci_frame,text="Cosθ",font=("verdana",20,"bold"),width=100,height=40)
cos_btn.grid(row=1,column=3,padx=1,pady=1)

#X2 button
x2_btn=CTkButton(sci_frame,text="X²",font=("verdana",20),width=80,height=40)
x2_btn.grid(row=2,column=0)

#X3 button
x3_btn=CTkButton(sci_frame,text="X³",font=("verdana",20),width=80,height=40)
x3_btn.grid(row=2,column=1)

#X-1 button
x1_btn=CTkButton(sci_frame,text="X⁻¹",font=("verdana",20),width=80,height=40)
x1_btn.grid(row=2,column=2)

#tan_button
tan_btn=CTkButton(sci_frame,text="Tanθ",font=("verdana",20,"bold"),width=100,height=40)
tan_btn.grid(row=2,column=3,pady=1)

#..........................
#Sci_Button_Binding
sin_btn.bind('<Button-1>',sci_calc_function)
cos_btn.bind('<Button-1>',sci_calc_function)
tan_btn.bind('<Button-1>',sci_calc_function)
to_red_btn.bind('<Button-1>',sci_calc_function)
sqrt_btn.bind('<Button-1>',sci_calc_function)
fact_btn.bind('<Button-1>',sci_calc_function)
pow_btn.bind('<Button-1>',sci_calc_function)
to_deg_btn.bind('<Button-1>',sci_calc_function)
x2_btn.bind('<Button-1>',sci_calc_function)
x3_btn.bind('<Button-1>',sci_calc_function)
x1_btn.bind('<Button-1>',sci_calc_function)
log_btn.bind('<Button-1>',sci_calc_function)

#calc_function
normalcalc=True

def calc():
    global normalcalc
    if normalcalc:
        print("scicalc")
        btnframe.pack_forget()
        sci_frame.pack(side=TOP)
        btnframe.pack(pady=3)
        myroot.geometry('370x450')
        normalcalc=False
    else:
        print("normal calc")
        sci_frame.pack_forget()
        btnframe.pack()
        myroot.geometry('370x325')
        normalcalc=True
    


# Set the color options for the menu
myroot.option_add('*Menu.background', 'lightblue')  # Background color of the menu
myroot.option_add('*Menu.activeBackground', '#005271') # Background color when hovered
myroot.option_add('*Menu.foreground', 'black')      # Text color of the menu
myroot.option_add('*Menu.activeForeground', 'white')# Text color when hovered

#mainmenu
mainmenu=Menu(myroot)
myroot.config(menu=mainmenu)

#mode_menu
modemenu=Menu(myroot,tearoff=0,font=('verdana',20))
modemenu.add_checkbutton(label="Scientic mode",command=calc)

mainmenu.add_cascade(label="Mode",menu=modemenu)
myroot.mainloop()
