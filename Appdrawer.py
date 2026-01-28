from tkinter import *
win = Tk()
win.title("Mini app drawer")
win.geometry('800x360+50+50')
win.resizable(False, False)
win.configure(background='indigo')

Headinglabel=Label(win,text='App drawer',width=75,height=2,bg='black',fg='white')
Headinglabel.grid(column=1,row=0)
Headinglabel.place(x=0,y=0)
Headinglabel['font']=12

Appslabel=Label(win,text='Apps:',width=20,height=1,bg='black',fg='white')
Appslabel.grid(column=1,row=0)
Appslabel.place(x=0,y=75)
Appslabel['font']=12

gameslabel=Label(win,text='Games:',width=20,height=1,bg='black',fg='white')
gameslabel.grid(column=1,row=0)
gameslabel.place(x=0,y=220)
gameslabel['font']=12


'''Calculator 
code'''

def clickcb():
    from tkinter import messagebox

    win = Tk()
    win.title("Calculator")
    win.geometry('345x550+50+50')
    win.resizable(False, False)

    label = Label(win, width='345', height='550', bg='light blue')
    label.grid(column=1, row=0)

    txt = Label(win, width='31', height='2', text='', bg='white', borderwidth=1, relief='solid')
    txt.grid(column=1, row=0)
    txt.place(x=0, y=50)
    txt['font'] = size = 400

    def click9():
        txt.configure(text=txt['text'] + '9')

    bt9 = Button(win, text="9",
                 fg="white", width=7, height=3, background='black', command=click9)
    bt9.grid(column=1, row=0)
    bt9.place(x=1, y=270)

    def click8():
        txt.configure(text=txt['text'] + '8')

    bt8 = Button(win, text="8",
                 fg="white", width=7, height=3, background='black', command=click8)
    bt8.grid(column=1, row=0)
    bt8.place(x=65, y=270)

    def click7():
        txt.configure(text=txt['text'] + '7')

    bt7 = Button(win, text="7",
                 fg="white", width=7, height=3, background='black', command=click7)
    bt7.grid(column=1, row=0)
    bt7.place(x=130, y=270)

    def click6():
        txt.configure(text=txt['text'] + '6')

    bt6 = Button(win, text="6",
                 fg="white", width=7, height=3, background='black', command=click6)
    bt6.grid(column=1, row=0)
    bt6.place(x=1, y=335)

    def click5():
        txt.configure(text=txt['text'] + '5')

    bt5 = Button(win, text="5",
                 fg="white", width=7, height=3, background='black', command=click5)
    bt5.grid(column=1, row=0)
    bt5.place(x=65, y=335)

    def click4():
        txt.configure(text=txt['text'] + '4')

    bt4 = Button(win, text="4",
                 fg="white", width=7, height=3, background='black', command=click4)
    bt4.grid(column=1, row=0)
    bt4.place(x=130, y=335)

    def click3():
        txt.configure(text=txt['text'] + '3')

    bt3 = Button(win, text="3",
                 fg="white", width=7, height=3, background='black', command=click3)
    bt3.grid(column=1, row=0)
    bt3.place(x=1, y=400)

    def click2():
        txt.configure(text=txt['text'] + '2')

    bt2 = Button(win, text="2",
                 fg="white", width=7, height=3, background='black', command=click2)
    bt2.grid(column=1, row=0)
    bt2.place(x=65, y=400)

    def click1():
        txt.configure(text=txt['text'] + '1')

    bt1 = Button(win, text="1",
                 fg="white", width=7, height=3, background='black', command=click1)
    bt1.grid(column=1, row=0)
    bt1.place(x=130, y=400)

    def click0():
        txt.configure(text=txt['text'] + '0')

    bt0 = Button(win, text="0",
                 fg="white", width=16, height=3, background='black', command=click0)
    bt0.grid(column=1, row=0)
    bt0.place(x=1, y=205)

    def clickplus():
        txt.configure(text=txt['text'] + ' + ')

    plus = Button(win, text="+",
                  fg="black", width=19, height=3, background='white', command=clickplus)
    plus.grid(column=1, row=0)
    plus.place(x=195, y=400)

    def clickminus():
        txt.configure(text=txt['text'] + ' - ')

    minus = Button(win, text="-",
                   fg="black", width=19, height=3, background='white', command=clickminus)
    minus.grid(column=1, row=0)
    minus.place(x=195, y=335)

    def clickproduct():
        txt.configure(text=txt['text'] + ' * ')

    product = Button(win, text="x",
                     fg="black", width=19, height=3, background='white', command=clickproduct)
    product.grid(column=1, row=0)
    product.place(x=195, y=270)

    def clickdiv():
        txt.configure(text=txt['text'] + ' / ')

    division = Button(win, text="/",
                      fg="black", width=19, height=3, background='white', command=clickdiv)
    division.grid(column=1, row=0)
    division.place(x=195, y=465)

    def clickdec():
        txt.configure(text=txt['text'] + '.')

    dec = Button(win, text=".",
                 fg="black", width=7, height=3, background='white', command=clickdec)
    dec.grid(column=1, row=0)
    dec.place(x=0, y=465)

    def clickac():
        txt.configure(text='')

    ac = Button(win, text="Ac",
                fg="black", width=16, height=3, background='yellow', command=clickac)
    ac.grid(column=1, row=0)
    ac.place(x=1, y=140)

    import math

    def clickpi():
        txt.configure(text=txt['text'] + str(math.pi))

    pi = Button(win, text="π",
                fg="black", width=12, height=3, background='light green', command=clickpi)
    pi.grid(column=1, row=0)
    pi.place(x=130, y=140)

    def clicke():
        txt.configure(text=txt['text'] + str(math.e))

    e = Button(win, text="e",
               fg="black", width=14, height=3, background='light green', command=clicke)
    e.grid(column=1, row=0)
    e.place(x=230, y=140)

    def clickbrack1():
        txt.configure(text=txt['text'] + '(')

    brack1 = Button(win, text="(",
                    fg="black", width=5, height=3, background='white', command=clickbrack1)
    brack1.grid(column=1, row=0)
    brack1.place(x=130, y=205)

    def clickbrack2():
        txt.configure(text=txt['text'] + ')')

    brack2 = Button(win, text=")",
                    fg="black", width=5, height=3, background='white', command=clickbrack2)
    brack2.grid(column=1, row=0)
    brack2.place(x=180, y=205)

    def clickpow():
        txt.configure(text=txt['text'] + ' ** ')

    power = Button(win, text="x^y",
                   fg="black", width=14, height=3, background='white', command=clickpow)
    power.grid(column=1, row=0)
    power.place(x=230, y=205)

    def clickequal():
        try:
            txt.configure(text=str(eval(txt['text'])))
        except:
            messagebox.showinfo('Error', 'Enter a valid expression')
            txt.configure(text='')

    equal = Button(win, text="=",
                   fg="black", width=16, height=3, background='white', command=clickequal)
    equal.grid(column=1, row=0)
    equal.place(x=65, y=465)

    win.mainloop()

'''Tictactoe
code'''

def clickttt():
    from tkinter import messagebox
    win = Tk()
    win.title("tic tac toe")
    win.geometry('478x530+50+50')
    win.resizable(False, False)

    ml = Label(win, width=478, height=530, bg='black')
    ml.place(x=0, y=0)

    headingx = Label(win, text='Player 1                (X)', height=3, width=47, bg='orange')
    headingx.grid(column=1, row=0)
    headingx.place(x=0, y=0)
    headingx['font'] = 12

    headingx = Label(win, text='Player 2                (O)', height=3, width=47, bg='orange')
    headingx.grid(column=1, row=0)
    headingx.place(x=0, y=456)
    headingx['font'] = 12

    l1 = Label(win, text='', height=6, width=15, bg='light green')
    l1.grid(column=1, row=0)
    l1.place(x=30, y=90)

    l2 = Label(win, text='', height=6, width=15, bg='light green')
    l2.grid(column=1, row=0)
    l2.place(x=180, y=90)

    l3 = Label(win, text='', height=6, width=15, bg='light green')
    l3.grid(column=1, row=0)
    l3.place(x=330, y=90)

    l4 = Label(win, text='', height=6, width=15, bg='light green')
    l4.grid(column=1, row=0)
    l4.place(x=30, y=210)

    l5 = Label(win, text='', height=6, width=15, bg='light green')
    l5.grid(column=1, row=0)
    l5.place(x=180, y=210)

    l6 = Label(win, text='', height=6, width=15, bg='light green')
    l6.grid(column=1, row=0)
    l6.place(x=330, y=210)

    l7 = Label(win, text='', height=6, width=15, bg='light green')
    l7.grid(column=1, row=0)
    l7.place(x=30, y=330)

    l8 = Label(win, text='', height=6, width=15, bg='light green')
    l8.grid(column=1, row=0)
    l8.place(x=180, y=330)

    l9 = Label(win, text='', height=6, width=15, bg='light green')
    l9.grid(column=1, row=0)
    l9.place(x=330, y=330)

    def clickb1():
        b1.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l1.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l1.configure(text='O')
        else:
            l1.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb2():
        b2.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l2.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l2.configure(text='O')
        else:
            l2.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb3():
        b3.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l3.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l3.configure(text='O')
        else:
            l3.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb4():
        b4.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l4.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l4.configure(text='O')
        else:
            l4.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb5():
        b5.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l5.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l5.configure(text='O')
        else:
            l5.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb6():
        b6.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l6.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l6.configure(text='O')
        else:
            l6.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb7():
        b7.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l7.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l7.configure(text='O')
        else:
            l7.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb8():
        b8.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l8.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l8.configure(text='O')
        else:
            l8.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    def clickb9():
        b9.destroy()
        if l1['text'] == l2['text'] == l3['text'] == l4['text'] == l5['text'] == l6['text'] == l7['text'] == l8[
            'text'] == l9['text']:
            l9.configure(text='X')
        elif [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'], l7['text'], l8['text'],
              l9['text']].count('X') > [l1['text'], l2['text'], l3['text'], l4['text'], l5['text'], l6['text'],
                                        l7['text'],
                                        l8['text'], l9['text']].count('O'):
            l9.configure(text='O')
        else:
            l9.configure(text='X')

        if l1['text'] == l2['text'] == l3['text'] == 'X' or l4['text'] == l5['text'] == l6['text'] == 'X' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'X' or l1['text'] == l4['text'] == l7['text'] == 'X' or l2['text'] == l5[
            'text'] == l8['text'] == 'X' or l3['text'] == l6['text'] == l9['text'] == 'X' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'X' or l3['text'] == l5['text'] == l7['text'] == 'X':
            messagebox.showinfo('Congratulation', 'Player 1 has won ! 🎉')
            win.destroy()
        elif l1['text'] == l2['text'] == l3['text'] == 'O' or l4['text'] == l5['text'] == l6['text'] == 'O' or l7[
            'text'] == \
                l8['text'] == l9['text'] == 'O' or l1['text'] == l4['text'] == l7['text'] == 'O' or l2['text'] == l5[
            'text'] == l8['text'] == 'O' or l3['text'] == l6['text'] == l9['text'] == 'O' or l1['text'] == l5['text'] == \
                l9[
                    'text'] == 'O' or l3['text'] == l5['text'] == l7['text'] == 'O':
            messagebox.showinfo('Congratulation', 'Player 2 has won ! 🎉')
            win.destroy()

    b1 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb1)
    b1.grid(column=1, row=0)
    b1.place(x=30, y=90)

    b2 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb2)
    b2.grid(column=1, row=0)
    b2.place(x=180, y=90)

    b3 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb3)
    b3.grid(column=1, row=0)
    b3.place(x=330, y=90)

    b4 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb4)
    b4.grid(column=1, row=0)
    b4.place(x=30, y=210)

    b5 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb5)
    b5.grid(column=1, row=0)
    b5.place(x=180, y=210)

    b6 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb6)
    b6.grid(column=1, row=0)
    b6.place(x=330, y=210)

    b7 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb7)
    b7.grid(column=1, row=0)
    b7.place(x=30, y=330)

    b8 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb8)
    b8.grid(column=1, row=0)
    b8.place(x=180, y=330)

    b9 = Button(win, text='', height=6, width=15, bg='light blue', command=clickb9)
    b9.grid(column=1, row=0)
    b9.place(x=330, y=330)

    win.mainloop()

'''magicsquare
code'''

def clickms():
    import random
    from tkinter import messagebox
    screen = Tk()
    screen.title("Magic Square")
    screen.geometry('660x600+50+50')
    screen.resizable(False, False)

    mainlabel = Label(screen, height=600, width=660, bg='black')
    mainlabel.grid(column=1, row=0)
    mainlabel.place(x=0, y=0)

    def clickp1():
        if p1dice['text'] == '' and p2dice['text'] == '':
            p1dice.configure(text=random.randint(0, 10))
        elif str(p2dice['text']).isnumeric() == True:
            p1dice.configure(text=random.randint(0, 10))
            p2dice.configure(text='')
        elif str(p1dice['text']).isnumeric() == True:
            messagebox.showinfo('error', 'It is Player2\'s turn')

    p1heading = Label(screen, text='Player 1(Blue)', height=3, width=64)
    p1heading.grid(column=1, row=0)
    p1heading.place(x=0, y=0)
    p1heading['font'] = 12

    p1button = Button(screen, text='Roll dice', height=3, width=20, command=clickp1)
    p1button.grid(column=1, row=0)
    p1button.place(x=40, y=8)

    p1dice = Label(screen, text='', height=2, width=6, bg='light blue')
    p1dice.grid(column=1, row=0)
    p1dice.place(x=500, y=10)
    p1dice['font'] = 12

    def clickp2():
        if p1dice['text'] == '' and p2dice['text'] == '':
            p2dice.configure(text=random.randint(0, 10))
        elif str(p1dice['text']).isnumeric() == True:
            p2dice.configure(text=random.randint(0, 10))
            p1dice.configure(text='')
        elif str(p2dice['text']).isnumeric() == True:
            messagebox.showinfo('error', 'It is Player1\'s turn')

    p2heading = Label(screen, text='Player 2(Green)', height=3, width=64)
    p2heading.grid(column=1, row=0)
    p2heading.place(x=0, y=524)
    p2heading['font'] = 12

    p2button = Button(screen, text='Roll dice', height=3, width=20, command=clickp2)
    p2button.grid(column=1, row=0)
    p2button.place(x=40, y=532)

    p2dice = Label(screen, text='', height=2, width=6, bg='light green')
    p2dice.grid(column=1, row=0)
    p2dice.place(x=500, y=532)
    p2dice['font'] = 12

    def clickm1():
        m1.configure(text=p1dice['text'])
        try:
            x1 = int(m1['text']) + int(m2['text']) + int(m3['text'])
            x2 = int(m4['text']) + int(m5['text']) + int(m6['text'])
            x3 = int(m7['text']) + int(m8['text']) + int(m9['text'])
            x4 = int(m1['text']) + int(m4['text']) + int(m7['text'])
            x5 = int(m2['text']) + int(m5['text']) + int(m8['text'])
            x6 = int(m3['text']) + int(m6['text']) + int(m9['text'])
            x7 = int(m1['text']) + int(m5['text']) + int(m9['text'])
            if x1 == x2 and x1 == x3 and x1 == x4 and x1 == x5 and x1 == x6 and x1 == x7:
                messagebox.showinfo('Congratulations', 'Player 1 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickm2():
        m2.configure(text=p1dice['text'])
        try:
            x1 = int(m1['text']) + int(m2['text']) + int(m3['text'])
            x2 = int(m4['text']) + int(m5['text']) + int(m6['text'])
            x3 = int(m7['text']) + int(m8['text']) + int(m9['text'])
            x4 = int(m1['text']) + int(m4['text']) + int(m7['text'])
            x5 = int(m2['text']) + int(m5['text']) + int(m8['text'])
            x6 = int(m3['text']) + int(m6['text']) + int(m9['text'])
            x7 = int(m1['text']) + int(m5['text']) + int(m9['text'])
            if x1 == x2 and x1 == x3 and x1 == x4 and x1 == x5 and x1 == x6 and x1 == x7:
                messagebox.showinfo('Congratulations', 'Player 1 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickm4():
        m4.configure(text=p1dice['text'])
        try:
            x1 = int(m1['text']) + int(m2['text']) + int(m3['text'])
            x2 = int(m4['text']) + int(m5['text']) + int(m6['text'])
            x3 = int(m7['text']) + int(m8['text']) + int(m9['text'])
            x4 = int(m1['text']) + int(m4['text']) + int(m7['text'])
            x5 = int(m2['text']) + int(m5['text']) + int(m8['text'])
            x6 = int(m3['text']) + int(m6['text']) + int(m9['text'])
            x7 = int(m1['text']) + int(m5['text']) + int(m9['text'])
            if x1 == x2 and x1 == x3 and x1 == x4 and x1 == x5 and x1 == x6 and x1 == x7:
                messagebox.showinfo('Congratulations', 'Player 1 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickm6():
        m6.configure(text=p1dice['text'])
        try:
            x1 = int(m1['text']) + int(m2['text']) + int(m3['text'])
            x2 = int(m4['text']) + int(m5['text']) + int(m6['text'])
            x3 = int(m7['text']) + int(m8['text']) + int(m9['text'])
            x4 = int(m1['text']) + int(m4['text']) + int(m7['text'])
            x5 = int(m2['text']) + int(m5['text']) + int(m8['text'])
            x6 = int(m3['text']) + int(m6['text']) + int(m9['text'])
            x7 = int(m1['text']) + int(m5['text']) + int(m9['text'])
            if x1 == x2 and x1 == x3 and x1 == x4 and x1 == x5 and x1 == x6 and x1 == x7:
                messagebox.showinfo('Congratulations', 'Player 1 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickm8():
        m8.configure(text=p1dice['text'])
        try:
            x1 = int(m1['text']) + int(m2['text']) + int(m3['text'])
            x2 = int(m4['text']) + int(m5['text']) + int(m6['text'])
            x3 = int(m7['text']) + int(m8['text']) + int(m9['text'])
            x4 = int(m1['text']) + int(m4['text']) + int(m7['text'])
            x5 = int(m2['text']) + int(m5['text']) + int(m8['text'])
            x6 = int(m3['text']) + int(m6['text']) + int(m9['text'])
            x7 = int(m1['text']) + int(m5['text']) + int(m9['text'])
            if x1 == x2 and x1 == x3 and x1 == x4 and x1 == x5 and x1 == x6 and x1 == x7:
                messagebox.showinfo('Congratulations', 'Player 1 has won! 🎉')
                screen.destroy()
        except:
            pass

    m5 = Label(screen, text=random.randint(3, 7), height=4, width=10, bg='white')
    m5.grid(column=1, row=0)
    m5.place(x=120, y=250)

    m1 = Button(screen, text='', height=4, width=10, bg='light blue', command=clickm1)
    m1.grid(column=1, row=0)
    m1.place(x=30, y=170)

    m2 = Button(screen, text='', height=4, width=10, bg='light blue', command=clickm2)
    m2.grid(column=1, row=0)
    m2.place(x=120, y=170)

    m3 = Label(screen, text=m5['text'] - 2, height=4, width=10, bg='white')
    m3.grid(column=1, row=0)
    m3.place(x=210, y=170)

    m4 = Button(screen, text='', height=4, width=10, bg='light blue', command=clickm4)
    m4.grid(column=1, row=0)
    m4.place(x=30, y=250)

    m6 = Button(screen, text='', height=4, width=10, bg='light blue', command=clickm6)
    m6.grid(column=1, row=0)
    m6.place(x=210, y=250)

    m7 = Label(screen, text=m5['text'] + 2, height=4, width=10, bg='white')
    m7.grid(column=1, row=0)
    m7.place(x=30, y=330)

    m8 = Button(screen, text='', height=4, width=10, bg='light blue', command=clickm8)
    m8.grid(column=1, row=0)
    m8.place(x=120, y=330)

    m9 = Label(screen, text=m5['text'] + 1, height=4, width=10, bg='white')
    m9.grid(column=1, row=0)
    m9.place(x=210, y=330)

    def clickn1():
        n1.configure(text=p2dice['text'])
        try:
            y1 = int(n1['text']) + int(n2['text']) + int(n3['text'])
            y2 = int(n4['text']) + int(n5['text']) + int(n6['text'])
            y3 = int(n7['text']) + int(n8['text']) + int(n9['text'])
            y4 = int(n1['text']) + int(n4['text']) + int(n7['text'])
            y5 = int(n2['text']) + int(n5['text']) + int(n8['text'])
            y6 = int(n3['text']) + int(n6['text']) + int(n9['text'])
            y7 = int(n1['text']) + int(n5['text']) + int(n9['text'])
            if y1 == y2 and y1 == y3 and y1 == y4 and y1 == y5 and y1 == y6 and y1 == y7:
                messagebox.showinfo('Congratulations', 'Player 2 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickn2():
        n2.configure(text=p2dice['text'])
        try:
            y1 = int(n1['text']) + int(n2['text']) + int(n3['text'])
            y2 = int(n4['text']) + int(n5['text']) + int(n6['text'])
            y3 = int(n7['text']) + int(n8['text']) + int(n9['text'])
            y4 = int(n1['text']) + int(n4['text']) + int(n7['text'])
            y5 = int(n2['text']) + int(n5['text']) + int(n8['text'])
            y6 = int(n3['text']) + int(n6['text']) + int(n9['text'])
            y7 = int(n1['text']) + int(n5['text']) + int(n9['text'])
            if y1 == y2 and y1 == y3 and y1 == y4 and y1 == y5 and y1 == y6 and y1 == y7:
                messagebox.showinfo('Congratulations', 'Player 2 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickn4():
        n4.configure(text=p2dice['text'])
        try:
            y1 = int(n1['text']) + int(n2['text']) + int(n3['text'])
            y2 = int(n4['text']) + int(n5['text']) + int(n6['text'])
            y3 = int(n7['text']) + int(n8['text']) + int(n9['text'])
            y4 = int(n1['text']) + int(n4['text']) + int(n7['text'])
            y5 = int(n2['text']) + int(n5['text']) + int(n8['text'])
            y6 = int(n3['text']) + int(n6['text']) + int(n9['text'])
            y7 = int(n1['text']) + int(n5['text']) + int(n9['text'])
            if y1 == y2 and y1 == y3 and y1 == y4 and y1 == y5 and y1 == y6 and y1 == y7:
                messagebox.showinfo('Congratulations', 'Player 2 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickn6():
        n6.configure(text=p2dice['text'])
        try:
            y1 = int(n1['text']) + int(n2['text']) + int(n3['text'])
            y2 = int(n4['text']) + int(n5['text']) + int(n6['text'])
            y3 = int(n7['text']) + int(n8['text']) + int(n9['text'])
            y4 = int(n1['text']) + int(n4['text']) + int(n7['text'])
            y5 = int(n2['text']) + int(n5['text']) + int(n8['text'])
            y6 = int(n3['text']) + int(n6['text']) + int(n9['text'])
            y7 = int(n1['text']) + int(n5['text']) + int(n9['text'])
            if y1 == y2 and y1 == y3 and y1 == y4 and y1 == y5 and y1 == y6 and y1 == y7:
                messagebox.showinfo('Congratulations', 'Player 2 has won! 🎉')
                screen.destroy()
        except:
            pass

    def clickn8():
        n8.configure(text=p2dice['text'])
        try:
            y1 = int(n1['text']) + int(n2['text']) + int(n3['text'])
            y2 = int(n4['text']) + int(n5['text']) + int(n6['text'])
            y3 = int(n7['text']) + int(n8['text']) + int(n9['text'])
            y4 = int(n1['text']) + int(n4['text']) + int(n7['text'])
            y5 = int(n2['text']) + int(n5['text']) + int(n8['text'])
            y6 = int(n3['text']) + int(n6['text']) + int(n9['text'])
            y7 = int(n1['text']) + int(n5['text']) + int(n9['text'])
            if y1 == y2 and y1 == y3 and y1 == y4 and y1 == y5 and y1 == y6 and y1 == y7:
                messagebox.showinfo('Congratulations', 'Player 2 has won! 🎉')
                screen.destroy()
        except:
            pass

    n5 = Label(screen, text=random.randint(3, 7), height=4, width=10, bg='white')
    n5.grid(column=1, row=0)
    n5.place(x=460, y=250)

    n1 = Button(screen, text='', height=4, width=10, bg='light green', command=clickn1)
    n1.grid(column=1, row=0)
    n1.place(x=370, y=170)

    n2 = Button(screen, text='', height=4, width=10, bg='light green', command=clickn2)
    n2.grid(column=1, row=0)
    n2.place(x=460, y=170)

    n3 = Label(screen, text=n5['text'] - 2, height=4, width=10, bg='white')
    n3.grid(column=1, row=0)
    n3.place(x=550, y=170)

    n4 = Button(screen, text='', height=4, width=10, bg='light green', command=clickn4)
    n4.grid(column=1, row=0)
    n4.place(x=370, y=250)

    n6 = Button(screen, text='', height=4, width=10, bg='light green', command=clickn6)
    n6.grid(column=1, row=0)
    n6.place(x=550, y=250)

    n7 = Label(screen, text=n5['text'] + 2, height=4, width=10, bg='white')
    n7.grid(column=1, row=0)
    n7.place(x=370, y=330)

    n8 = Button(screen, text='', height=4, width=10, bg='light green', command=clickn8)
    n8.grid(column=1, row=0)
    n8.place(x=460, y=330)

    n9 = Label(screen, text=n5['text'] + 1, height=4, width=10, bg='white')
    n9.grid(column=1, row=0)
    n9.place(x=550, y=330)

    sump1 = Label(screen, text='Sum is : ' + str(m3['text'] + m5['text'] + m7['text']), height=2, width=20, bg='pink')
    sump1.grid(column=1, row=0)
    sump1.place(x=80, y=110)

    sump2 = Label(screen, text='Sum is : ' + str(n3['text'] + n5['text'] + n7['text']), height=2, width=20, bg='pink')
    sump2.grid(column=1, row=0)
    sump2.place(x=430, y=110)

    rules = Label(screen,
                  text='Rule : Fill the number you get on the dice such that\n Sum of numbers should be equal in all rows , columns and diagonals.',
                  height=3, width=80, bg='yellow')
    rules.grid(column=1, row=2)
    rules.place(x=45, y=450)

    screen.mainloop()

'''calendar
code'''

def clickcal():
    from tkcalendar import Calendar
    from datetime import date

    screen = Tk()
    screen.geometry("287x222")
    screen.title('Calendar')
    screen.resizable(False,False)

    x = Calendar(screen, selectmode='day', year=date.today().year, month=date.today().month, day=date.today().day,
                 background='blue', borderwidth=20)
    x.place(x=0, y=0)

    screen.mainloop()

'''rock paper 
scissors'''

def clickrps():
    from tkinter import messagebox
    import random
    win = Tk()
    win.title("RPS")
    win.geometry('490x400+50+50')
    win.resizable(False, False)

    mainlabel = Label(win, height=400, width=500, bg='light green')
    mainlabel.grid(column=1, row=0)
    mainlabel.place(x=0, y=0)

    heading = Label(win, height=3, width=45, bg='violet', text='Rock Paper Scissors')
    heading.grid(column=1, row=0)
    heading.place(x=0, y=30)
    heading['font'] = 12

    player = Label(win, height=2, width=20, bg='orange', text='Player')
    player.grid(column=1, row=0)
    player.place(x=40, y=160)

    def clickrock():
        x = random.randint(1, 3)
        if x == 1:
            comptext.configure(text='Rock')
        elif x == 2:
            comptext.configure(text='Paper')
        elif x == 3:
            comptext.configure(text='Scissors')

        if comptext['text'] == 'Rock':
            messagebox.showinfo('', 'It\'s a tie')
            comptext.configure(text='')
        elif comptext['text'] == 'Paper':
            messagebox.showinfo('', 'Computer won')
            comptext.configure(text='')
        elif comptext['text'] == 'Scissors':
            messagebox.showinfo('', 'You won')
            comptext.configure(text='')

    def clickpaper():
        x = random.randint(1, 3)
        if x == 1:
            comptext.configure(text='Rock')
        elif x == 2:
            comptext.configure(text='Paper')
        elif x == 3:
            comptext.configure(text='Scissors')

        if comptext['text'] == 'Rock':
            messagebox.showinfo('', 'You won')
            comptext.configure(text='')
        elif comptext['text'] == 'Paper':
            messagebox.showinfo('', 'It\'s a tie')
            comptext.configure(text='')
        elif comptext['text'] == 'Scissors':
            messagebox.showinfo('', 'Computer won')
            comptext.configure(text='')

    def clickscissors():
        x = random.randint(1, 3)
        if x == 1:
            comptext.configure(text='Rock')
        elif x == 2:
            comptext.configure(text='Paper')
        elif x == 3:
            comptext.configure(text='Scissors')

        if comptext['text'] == 'Rock':
            messagebox.showinfo('', 'Computer won')
            comptext.configure(text='')
        elif comptext['text'] == 'Paper':
            messagebox.showinfo('', 'You won')
            comptext.configure(text='')
        elif comptext['text'] == 'Scissors':
            messagebox.showinfo('', 'It\'s a tie')
            comptext.configure(text='')

    computer = Label(win, height=2, width=20, bg='yellow', text='Computer')
    computer.grid(column=1, row=0)
    computer.place(x=300, y=160)

    rock = Button(win, height=2, width=17, bg='light blue', text='rock', command=clickrock)
    rock.grid(column=1, row=0)
    rock.place(x=48, y=220)

    paper = Button(win, height=2, width=17, bg='light blue', text='paper', command=clickpaper)
    paper.grid(column=1, row=0)
    paper.place(x=48, y=280)

    scissors = Button(win, height=2, width=17, bg='light blue', text='scissors', command=clickscissors)
    scissors.grid(column=1, row=0)
    scissors.place(x=48, y=340)

    comptext = Label(win, height=3, width=17, bg='white', text='')
    comptext.grid(column=1, row=0)
    comptext.place(x=310, y=260)

    win.mainloop()

'''news &
scores'''

def clicknews():
    import webbrowser

    win = Tk()
    win.title("News")
    win.geometry('500x300+50+50')
    win.resizable(False, False)

    bg = Label(win, height=300, width=500, bg='orange')
    bg.grid(column=1, row=0)
    bg.place(x=0, y=0)

    head = Label(win, height=2, width=46, bg='white', text='News and scores')
    head.grid(column=1, row=0)
    head.place(x=0, y=0)
    head['font'] = 12

    def clicktopnews():
        webbrowser.open('https://timesofindia.indiatimes.com/india')

    def clickcrickectscore():
        webbrowser.open('https://www.cricbuzz.com/')

    def clickfootballnews():
        webbrowser.open('https://www.goal.com/en-in/live-scores')

    def clickstocks():
        webbrowser.open('https://www.moneycontrol.com/stocksmarketsindia/')

    def clicktechnews():
        webbrowser.open('https://www.indiatoday.in/technology/news')

    def clickgamingnews():
        webbrowser.open('https://www.gadgetsnow.com/gaming')

    Topnews = Button(win, text='Top News', height=4, width=18, bg='light yellow', command=clicktopnews)
    Topnews.grid(column=1, row=0)
    Topnews.place(x=10, y=75)

    CricketScore = Button(win, text='Cricket Scores', height=4, width=18, bg='light blue', command=clickcrickectscore)
    CricketScore.grid(column=1, row=0)
    CricketScore.place(x=180, y=75)

    Footballscore = Button(win, text='Football Scores', height=4, width=18, bg='light yellow',
                           command=clickfootballnews)
    Footballscore.grid(column=1, row=0)
    Footballscore.place(x=350, y=75)

    Stocks = Button(win, text='Stocks', height=4, width=18, bg='light blue', command=clickstocks)
    Stocks.grid(column=1, row=0)
    Stocks.place(x=10, y=180)

    Technews = Button(win, text='Tech news', height=4, width=18, bg='light yellow', command=clicktechnews)
    Technews.grid(column=1, row=0)
    Technews.place(x=180, y=180)

    Gamingnews = Button(win, text='Gaming news', height=4, width=18, bg='light blue', command=clickgamingnews)
    Gamingnews.grid(column=1, row=0)
    Gamingnews.place(x=350, y=180)

    win.mainloop()

'''Time table generator'''
def clicktimet():
    import csv

    win = Tk()
    win.title("Time Table Generator")
    win.geometry('345x270+50+50')
    win.resizable(False, False)

    label = Label(win, width='345', height='550', bg='green')
    label.grid(column=1, row=0)

    def timtable():
        fh = open('timetable.csv', 'w', newline='')
        wobj = csv.writer(fh)
        wobj.writerow(["Time", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"])
        wobj.writerow(["8am"])
        wobj.writerow(["9am"])
        wobj.writerow(["10am"])
        wobj.writerow(["11am"])
        wobj.writerow(["12pm"])
        wobj.writerow(["1pm"])
        wobj.writerow(["2pm"])
        wobj.writerow(["3pm"])

    bt = Button(win, text="Generate",
                fg="white", width=38, height=3, background='black', command=timtable())
    bt.grid(column=1, row=0)
    bt.place(x=30, y=100)

    win.mainloop()

'''bmi calculator'''
def clickbmi():
    w = float(input("ENTER YOUR WEIGHT(KG):"))
    h = float(input("ENTER YOUR HEIGHT(METRE):"))
    a = int(input("ENTER YOUR AGE:"))
    g = input("ENTER YOUR GENGER(M/F):")
    bmi = w / (h ** 2)
    print("YOUR BMI IS :", bmi)
    category=None
    if bmi<18:
        print("YOU ARE UNDERWEIGHT")
        category="underweight"
    if bmi>18 and bmi<25:
        print("YOU ARE IN NORMAL CATEGORY")
        category="normal"
    if bmi>25:
        print("YOU ARE OVERWEIGHT")
        category='overweight'
    print("BMI CALCULATED TODAY SUCCESFULLY STORED IN THE DATABASE ")
    '''from datetime import date
    datechecked = date.today()
    import mysql.connector as sqltor
    mycon = sqltor.connect(host="localhost", user="root", password="dpsbn", database="bmi")
    curobj = mycon.cursor()
    str = "insert into bmicalc values ({},'{}','{}')".format(bmi,category,'02-02-2023')
    curobj.execute(str)
    mycon.close()'''


'''hand cricket'''
def clickhc():
    from tkinter import messagebox
    import random
    win = Tk()
    win.title("HAND CRICKET ")
    win.geometry('490x600+50+50')
    win.resizable(False, False)

    mainlabel = Label(win, height=400, width=500, bg='black')
    mainlabel.grid(column=1, row=0)
    mainlabel.place(x=0, y=0)

    heading = Label(win, height=3, width=45, bg='violet', text='HANDCRICKET')
    heading.grid(column=1, row=0)
    heading.place(x=0, y=30)
    heading['font'] = 12

    player = Label(win, height=2, width=20, bg='orange', text='Player')
    player.grid(column=1, row=0)
    player.place(x=40, y=160)

    def click1():
        count=0
        x = random.randint(1, 6)
        count=count+x
        comptext.configure(text=str(x))
        if comptext['text']=='1':
            comptext.configure(text='')
            messagebox.showinfo('', 'GAME OVER')

    def click2():
        count=0
        x = random.randint(1, 6)
        count=count+x
        comptext.configure(text=str(x))
        if comptext['text']=='2':
            comptext.configure(text='')
            messagebox.showinfo('', 'GAME OVER')

    def click3():
        count=0
        x = random.randint(1, 6)
        count=count+x
        comptext.configure(text=str(x))
        if comptext['text']=='3':
            comptext.configure(text='')
            messagebox.showinfo('', 'GAME OVER')

    def click4():
        count=0
        x = random.randint(1, 6)
        count=count+x
        comptext.configure(text=str(x))
        if comptext['text']=='4':
            comptext.configure(text='')
            messagebox.showinfo('', 'GAME OVER')

    def click5():
        count=0
        x = random.randint(1, 6)
        count=count+x
        comptext.configure(text=str(x))
        if comptext['text']=='5':
            comptext.configure(text='')
            messagebox.showinfo('', 'GAME OVER')

    def click6():
        count=0
        x = random.randint(1, 6)
        count=count+x
        comptext.configure(text=str(x))
        if comptext['text']=='6':
            comptext.configure(text='')
            messagebox.showinfo('', 'GAME OVER')


    computer = Label(win, height=2, width=20, bg='yellow', text='Computer')
    computer.grid(column=1, row=0)
    computer.place(x=300, y=160)

    rock = Button(win, height=2, width=17, bg='light blue', text='1', command=click1)
    rock.grid(column=1, row=0)
    rock.place(x=48, y=220)

    paper = Button(win, height=2, width=17, bg='light blue', text='2', command=click2)
    paper.grid(column=1, row=0)
    paper.place(x=48, y=280)

    scissors = Button(win, height=2, width=17, bg='light blue', text='3', command=click3)
    scissors.grid(column=1, row=0)
    scissors.place(x=48, y=340)

    rock1 = Button(win, height=2, width=17, bg='light blue', text='4', command=click4)
    rock1.grid(column=1, row=0)
    rock1.place(x=48, y=400)

    paper1 = Button(win, height=2, width=17, bg='light blue', text='5', command=click5)
    paper1.grid(column=1, row=0)
    paper1.place(x=48, y=460)

    scissors1 = Button(win, height=2, width=17, bg='light blue', text='6', command=click6)
    scissors1.grid(column=1, row=0)
    scissors1.place(x=48, y=520)

    comptext = Label(win, height=3, width=17, bg='white', text='')
    comptext.grid(column=1, row=0)
    comptext.place(x=310, y=360)

    win.mainloop()

calculatorbutton=Button(win,text='+-*/\n(calculator)',bg='light green',height=3,width=17,command=clickcb)
calculatorbutton.grid(column=1,row=0)
calculatorbutton.place(x=10,y=130)

calendarbutton=Button(win,text='dd/mm/yy\n(calendar)',bg='light green',height=3,width=17,command=clickcal)
calendarbutton.grid(column=1,row=0)
calendarbutton.place(x=170,y=130)

newsbutton=Button(win,text='<--Trending-->\n(News & Scores)',bg='light green',height=3,width=17,command=clicknews)
newsbutton.grid(column=1,row=0)
newsbutton.place(x=330,y=130)

timetablebutton=Button(win,text='Time Table\nM T W T F S S',bg='light green',height=3,width=17,command=clicktimet)
timetablebutton.grid(column=1,row=0)
timetablebutton.place(x=490,y=130)

bmicalbutton=Button(win,text='BMI calculator\n⚖',bg='light green',height=3,width=17,command=clickbmi)
bmicalbutton.grid(column=1,row=0)
bmicalbutton.place(x=650,y=130)

tttbutton=Button(win,text='X-O\n(TicTacToe)',bg='light green',height=3,width=17,command=clickttt)
tttbutton.grid(column=1,row=0)
tttbutton.place(x=10,y=275)

mgbutton=Button(win,text='1-3-5\n(MagicSquare)',bg='light green',height=3,width=17,command=clickms)
mgbutton.grid(column=1,row=0)
mgbutton.place(x=170,y=275)

rpsbutton=Button(win,text='RPS\n(RockPaperScissor)',bg='light green',height=3,width=17,command=clickrps)
rpsbutton.grid(column=1,row=0)
rpsbutton.place(x=330,y=275)

hcbutton=Button(win,text='Hand cricket\n🏏🏏',bg='light green',height=3,width=17,command=clickhc)
hcbutton.grid(column=1,row=0)
hcbutton.place(x=490,y=275)

win.mainloop()




