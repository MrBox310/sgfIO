from kivy.app import App
from kivy.config import Config
Config.set("graphics", "resizable", 0)
Config.set("graphics", "width", 500)
Config.set("graphics", "height", 600)
Config.set('input', 'mouse', 'mouse,disable_multitouch')
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.togglebutton import ToggleButton
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.uix.modalview import ModalView
from tkinter import filedialog as fd
from kivy.uix.spinner import Spinner
from kivy.uix.switch import Switch
from kivy.clock import Clock
import os

class MainApp(App):
    def clilg(self,sociance):
        self.lang = sociance.text
        self.tert.text=self.lang

    def clolg(self,sociance):
        self.long = sociance.text
        
    def build(self):
        self.box = BoxLayout(orientation="vertical")

        self.lang="en" #ch
        self.long="ru" #en

        self.boxbut = BoxLayout(orientation="horizontal",size_hint=(1,0.1))
        but1 = ToggleButton(state="down",on_press=self.clic1,text="Output",group="q", allow_no_selection=False)
        but2 = ToggleButton(on_press=self.clic2,text="Input",group="q", allow_no_selection=False)
        self.boxbut.add_widget(but1)
        self.boxbut.add_widget(but2)
        
        self.box1 = BoxLayout(orientation="vertical",size_hint=(1,0.9))
        boxhor=BoxLayout(orientation="horizontal",size_hint=(1,0.05))
        self.buttn = Button(text="Выбрать папку",size_hint=(0.3,1),on_press=self.choicdir)
        self.w=Label(text="")
        sciruk = ScrollView(size_hint=(0.7,1))
        self.gridkl = GridLayout(cols=1)
        self.gridkl.add_widget(self.w)
        sciruk.add_widget(self.gridkl)
        
        boxhor.add_widget(self.buttn)
        boxhor.add_widget(sciruk)

        lanchg=BoxLayout(orientation="horizontal",size_hint=(1,0.05))
        labql=Label(text="Язык изъятия")
        self.toglen=ToggleButton(state="down",on_press=self.clilg,text="en",group="qw", allow_no_selection=False)
        self.toglch=ToggleButton(on_press=self.clilg,text="zh",group="qw", allow_no_selection=False)
        lanchg.add_widget(labql)
        lanchg.add_widget(self.toglen)
        lanchg.add_widget(self.toglch)

        self.boxls=ScrollView(size_hint=(1,0.7))
        self.gridl=GridLayout(cols=1)
        self.boxls.add_widget(self.gridl)
        self.cbx=[]

        self.mess = Label(text="",size_hint=(1,0.05))
        
        boxktert=BoxLayout(orientation="horizontal",size_hint=(1,0.05))
        self.tert = TextInput(text="en",multiline=False,hint_text="Название новой папки для вывода",size_hint=(0.8,1))
        butal1 = Button(text="ON",size_hint=(0.1,1),on_press=self.allk1)
        butal2 = Button(text="OFF",size_hint=(0.1,1),on_press=self.allk2)
        self.bytt = Button(disabled=True,text="Начать сбор информации",size_hint=(1,0.1),on_press=self.takeinf)
        boxktert.add_widget(self.tert)
        boxktert.add_widget(butal1)
        boxktert.add_widget(butal2)
        self.box1.add_widget(lanchg)
        self.box1.add_widget(boxhor)
        self.box1.add_widget(self.boxls)
        self.box1.add_widget(self.mess)
        self.box1.add_widget(boxktert)
        self.box1.add_widget(self.bytt)
        
        self.box2 = BoxLayout(orientation="vertical",size_hint=(1,0.9))

        boxha1=BoxLayout(orientation="horizontal",size_hint=(1,0.05))
        boxha2=BoxLayout(orientation="horizontal",size_hint=(1,0.05))
        self.butt1=Button(text="Выбрать папку",on_press=self.ways1,size_hint=(0.3,1))
        self.butt2=Button(text="Выбрать папку",on_press=self.ways2,size_hint=(0.3,1))
        self.batt1=Label(text="Редактируемые файлы")
        self.batt2=Label(text="Файлы с переводом")

        lonchg=BoxLayout(orientation="horizontal",size_hint=(1,0.05))
        self.toglen=ToggleButton(state="down",on_press=self.clolg,text="ru",group="qa", allow_no_selection=False)
        self.toglch=ToggleButton(on_press=self.clolg,text="en",group="qa", allow_no_selection=False)
        lobql=Label(text="Вставляемый язык")
        lonchg.add_widget(lobql)
        lonchg.add_widget(self.toglen)
        lonchg.add_widget(self.toglch)

        scrok1=ScrollView(size_hint=(1,0.7))
        scrok2=ScrollView(size_hint=(1,0.7))
        self.grijk1=GridLayout(cols=1)
        self.grijk2=GridLayout(cols=1)
        scrok1.add_widget(self.grijk1)
        scrok2.add_widget(self.grijk2)
        self.grijk1.add_widget(self.batt1)
        self.grijk2.add_widget(self.batt2)
        
        boxha1.add_widget(self.butt1)
        boxha1.add_widget(scrok1)
        boxha2.add_widget(self.butt2)
        boxha2.add_widget(scrok2)

        scrall=ScrollView(size_hint=(1,0.65))
        self.brid=GridLayout(cols=1)
        for i in range(10):
            self.brid.add_widget(Widget(size_hint=(1,0.1)))
        scrall.add_widget(self.brid)

        self.znas1=[]
        self.znas2=[]

        self.nm1=0
        self.nm2=0

        self.boxes=[]
        self.znos1=[]
        self.znos2=[]
        self.delsb=[]

        self.mes2 = Label(text="",size_hint=(1,0.05))
        self.ter2 = TextInput(text="done",multiline=False,hint_text="Название новой папки для результата",size_hint=(1,0.05))
        self.byt2 = Button(text="Начать добавление",size_hint=(1,0.1),on_press=self.startpr)

        self.box2.add_widget(lonchg)
        self.box2.add_widget(boxha1)
        self.box2.add_widget(boxha2)
        self.box2.add_widget(scrall)
        self.box2.add_widget(self.mes2)
        self.box2.add_widget(self.ter2)
        self.box2.add_widget(self.byt2)

        self.box.add_widget(self.boxbut)
        self.box.add_widget(self.box1)
        return self.box


    def allk1(self,sociance):
        for i in self.cbx:
            i.active=True

    def allk2(self,sociance):
        for i in self.cbx:
            i.active=False
    
    def make_dir(self,per1,per2):
        try:
            os.mkdir(per1+"/"+per2)
        except:
            pass
            
    def startpr(self,sociance):
        try:
            if self.ter2.text != len(self.ter2.text)*" ":
                if len(self.boxes)!=0:
                    if self.nm1 != 0:
                        if self.nm2 != 0:
                            self.make_dir(self.nm1,self.ter2.text)
                            file1=[]
                            file2=[]
                            itogs=[]
                            names=[]
                            for q in range(len(self.delsb)):
                                if self.delsb[q].active:
                                    fil1 = open(self.nm1+"/"+self.znos1[q].text,"r",encoding="utf8")
                                    fil2 = open(self.nm2+"/"+self.znos2[q].text,"r",encoding="utf8")
                                    file1.append(fil1.read().split("\n"))
                                    file2.append(fil2.read().split("\n"))
                                    fil1.close()
                                    fil2.close()
                                
                            for q in range(len(file1)):
                                ntex=[]
                                gfo=0
                                expl=file2[q]
                                for i in file1[q]:
                                    if f"__{self.long}:" in i:
                                        ntex.append(i.replace(f"__{self.long}:",f"__{self.long}: {expl[gfo]}"))
                                        gfo+=1

                                    elif f"\"{self.long}\":\"\"" in i:
                                        ntex.append(i.replace(f"\"{self.long}\":\"\"",f"\"{self.long}\":\"{expl[gfo]}\""))
                                        gfo+=1
                                    else:
                                        ntex.append(i)
                                itogs.append("\n".join(ntex))
                                
                            for q in range(len(self.znos1)):
                                nam=".".join(self.znos1[q].text.split(".")[:-1])+".sgf"
                                if nam == len(nam)*" ":
                                    nam = self.znos1[q]
                                file=open(self.nm1+"/"+self.ter2.text+"/"+nam,"w",encoding="utf8")
                                file.write(itogs[q])
                                file.close()
                            
                        else:
                            self.mes2.text="Не выбрана папка с переводом"
                    else:
                        self.mes2.text="Не выбрана папка с файлами"
                else:
                    self.mes2.text="Нет исполняемых файлов"
            else:
                self.mes2.text="Не введено имя будущей папки"

        except:
            self.modl=ModalView(auto_dismiss=False,size_hint=(0.8,0.7))
            box=BoxLayout(orientation="vertical")
            lab=Label(text=f"Возникла ошибка с файлом - {self.znos1[q].text}",size_hint=(1,0.8))
            but=Button(text="Закрыть",size_hint=(1,0.2),on_press=self.dism)
            box.add_widget(lab)
            box.add_widget(but)
            self.modl.add_widget(box)
            self.modl.open()
        finally:
            self.znas1=[]
            self.znas2=[]
            self.nm1=0
            self.nm2=0
            self.boxes=[]
            self.znos1=[]
            self.znos2=[]
            self.delsb=[]
            self.ter2.text="done"
            self.batt1.text="Редактируемые файлы"
            self.batt2.text="Файлы с переводом"
            self.brid.clear_widgets()
            for i in range(5):
                self.brid.add_widget(Widget(size_hint=(1,0.2)))
            self.brid.size_hint=(1,1)

    def delb(self,sociance):
        ind = self.delsb.index(sociance)
        del self.boxes[ind]
        del self.znos1[ind]
        del self.znos2[ind]
        del self.delsb[ind]

        self.brid.clear_widgets()
        for i in self.boxes:
            self.brid.add_widget(i)
        self.brid.add_widget(self.adbut)

        if len(self.boxes)<4:
            for i in range(4-len(self.boxes)):
                self.brid.add_widget(Widget(size_hint=(1,0.1)))
            self.brid.size_hint=(1,1)
        else:
            self.brid.size_hint=(1,0.2*len(self.boxes))
        
    def addzna(self,sociance):
        box=BoxLayout(orientation="horizontal",size_hint=(1,0.2),padding=2)
        bax=BoxLayout(orientation="vertical",size_hint=(0.9,1))
        spin1=Spinner(text="Обрабатываемый файл",size_hint=(1,1),values=self.znas1)
        spin2=Spinner(text="Файл с перевод",size_hint=(1,1),values=self.znas2)
        butdl=Button(text="У",size_hint=(0.1,1),on_press=self.delb)
        self.boxes.append(box)
        self.znos1.append(spin1)
        self.znos2.append(spin2)
        self.delsb.append(butdl)
        bax.add_widget(spin1)
        bax.add_widget(spin2)
        box.add_widget(bax)
        box.add_widget(butdl)

        self.brid.clear_widgets()
        for i in self.boxes:
            self.brid.add_widget(i)
        self.brid.add_widget(self.adbut)

        if len(self.boxes)<4:
            for i in range(4-len(self.boxes)):
                self.brid.add_widget(Widget(size_hint=(1,0.2)))
            self.brid.size_hint=(1,1)
        else:
            self.brid.size_hint=(1,0.2*len(self.boxes))

    def findobh(self,l1, l2):
        ls1=[]
        ls2=[]
        lkl=[]
        for u in range(len(l1)):
            try:
                if l1[u].split(".")[-1]=="sgf":
                    ls1.append(".".join(l1[u].split(".")[:-1]))
            except:
                pass
            try:
                if l2[u].split(".")[-1]=="txt":
                    ls2.append(".".join(l2[u].split(".")[:-1]))
            except:
                pass
        for i in ls1:
            for j in ls2:
                if i == j:
                    lkl.append(i)
                    break
        return lkl

    def rays1(self,soc=""):
        self.nm1=fd.askdirectory()
        self.butt1.disabled=False
        if self.nm1!="" and self.nm1!="Редактируемые файлы":
            self.nm2=self.nm1+f"/{self.long}"
            self.batt1.text=self.nm1
            self.grijk1.size_hint=(len(self.batt1.text)*0.02,1)
            self.znas1 = os.listdir(self.nm1)
            self.batt2.text=self.nm1+f"/{self.long}"
            self.grijk2.size_hint=(len(self.batt2.text)*0.02,1)
            self.znas2 = os.listdir(self.batt2.text)
            self.boxes=[]
            self.znos1=[]
            self.znos2=[]
            self.delsb=[]
            self.brid.clear_widgets()
            ls=self.findobh(self.znas1,self.znas2)
            for i in ls:
                bsx=BoxLayout(orientation="horizontal",size_hint=(1,0.1))
                lab1=Button(text=i+".sgf",size_hint=(0.4,1))
                lab2=Button(text=i+".txt",size_hint=(0.4,1))
                swit=Switch(size_hint=(0.2,1),active=True)
                bsx.add_widget(lab1)
                bsx.add_widget(lab2)
                bsx.add_widget(swit)
                self.boxes.append(bsx)
                self.znos1.append(lab1)
                self.znos2.append(lab2)
                self.delsb.append(swit)
                self.brid.add_widget(bsx)
            if len(ls)<10:
                for i in range(10-len(ls)):
                    self.brid.add_widget(Widget(size_hint=(1,0.1)))
            else:
                self.brid.size_hint=(1,0.1*len(ls))
                    
    def rays2(self,soc=""):
        self.nm2=fd.askdirectory()
        self.butt2.disabled=False
        if self.nm2!="":
            self.batt2.text=self.nm2
            self.grijk2.size_hint=(len(self.batt2.text)*0.02,1)
            self.znas2 = os.listdir(self.nm2)
            if self.nm1!=0:
                self.boxes=[]
                self.znos1=[]
                self.znos2=[]
                self.delsb=[]
                self.brid.clear_widgets()
                ls=self.findobh(self.znas1,self.znas2)
                for i in ls:
                    bsx=BoxLayout(orientation="horizontal",size_hint=(1,0.1))
                    lab1=Button(text=i+".sgf",size_hint=(0.4,1))
                    lab2=Button(text=i+".txt",size_hint=(0.4,1))
                    swit=Switch(size_hint=(0.2,1),active=True)
                    bsx.add_widget(lab1)
                    bsx.add_widget(lab2)
                    bsx.add_widget(swit)
                    self.boxes.append(bsx)
                    self.znos1.append(lab1)
                    self.znos2.append(lab2)
                    self.delsb.append(swit)
                    self.brid.add_widget(bsx)
                if len(ls)<10:
                    for i in range(10-len(ls)):
                        self.brid.add_widget(Widget(size_hint=(1,0.1)))
                else:
                    self.brid.size_hint=(1,0.1*len(ls))
            
    def ways1(self,sociance):
        sociance.disabled=True
        Clock.schedule_once(self.rays1,0.001)

    def ways2(self,sociance):
        sociance.disabled=True
        Clock.schedule_once(self.rays2,0.001)

    def takeinf(self,sociance):
        try:
            act = []
            for u in self.cbx:
                if u.active:
                    act.append(self.lab[self.cbx.index(u)].text)
            if len(act)!= 0:
                if self.tert.text != " "*len(self.tert.text):
                    self.make_dir(self.nm,self.tert.text)
                    
                    for y in act:
                        file=open(self.nm+"/"+y,"r")
                        tex = file.read()
                        text=tex.split(f"__{self.lang}")
                        texr=tex.split(f"\"{self.lang}\"")
                        colr=texr[-1].count(f"__{self.lang}")
                        del texr[0]
                        del text[0]
                        lisk=[]
                        for i in text:
                            srt = " ".join(i.split("\n")[0].split(" ")[1:])
                            lisk.append(srt)
                        cl=0
                        for i in texr:
                            rst=i.split("\"")[1]
                            lisk.insert(len(text)-colr+cl,rst)
                            cl+=1
                        nam=".".join(y.split(".")[:-1])+".txt"
                        if nam == len(nam)*" ":
                            nam = y
                        file.close()
                        stro="\n".join(lisk)
                        file=open(self.nm+"/"+self.tert.text+"/"+nam,"w")
                        file.write(stro)
                        file.close()
                        self.cbx=[]
                        
                else:
                    self.mess.text="Введите имя папки"
            else:
                self.mess.text="Не выбраны файлы"

        except Exception as e:
            os.rmdir(self.nm+"/"+self.tert.text)
            self.modl=ModalView(auto_dismiss=False,size_hint=(0.8,0.7))
            box=BoxLayout(orientation="vertical")
            lab=Label(text=f"Возникла ошибка чтения файлов - {y}",size_hint=(1,0.8))
            but=Button(text="Закрыть",size_hint=(1,0.2),on_press=self.dism)
            box.add_widget(lab)
            box.add_widget(but)
            self.modl.add_widget(box)
            self.modl.open()
        finally:
            self.mess.text=""
            self.tert.text=self.lang
            self.w.text=""
            self.cbx=[]
            self.bytt.disabled=True
            self.gridkl.size_hint=(0,0)
            self.gridl.clear_widgets()
            
    def dism(self,sociance):
        self.modl.dismiss()

    def thread(self,soc=""):
        self.nm=fd.askdirectory()
        self.buttn.disabled=False
        if self.nm!="":
            self.mess.text=""
            self.bytt.disabled=False
            self.w.text=self.nm
            self.gridkl.size_hint=(len(self.w.text)*0.021,1)
            self.gridl.clear_widgets()
            cl = os.listdir(self.nm)
            self.lab=[]
            self.cbx=[]
            self.gridl.size_hint=(1,len(cl)*0.1)
            for i in (cl):
                box=BoxLayout(orientation="horizontal",size_hint=(1,0.1))
                name=Label(text=i,size_hint=(0.8,1))
                try:
                    if i[-4:]==".sgf":
                        acr=True
                    else:
                        acr=False
                except:
                    acr=False
                chbx=Switch(size_hint=(0.2,1),active=acr)
                self.lab.append(name)
                self.cbx.append(chbx)
                box.add_widget(name)
                box.add_widget(chbx)
                self.gridl.add_widget(box)
            if len(cl)>10:
                for i in range(10-len(cl)):
                    self.gridl.add_widget(Widget(size_hint=(1,0.1)))

    def choicdir(self,sociance):
        try:
            sociance.disabled=True
            Clock.schedule_once(self.thread,0.001)
        except:
            self.modl=ModalView(auto_dismiss=False,size_hint=(0.8,0.7))
            box=BoxLayout(orientation="vertical")
            lab=Label(text="Ошибка пути к папке",size_hint=(1,0.8))
            but=Button(text="Закрыть",size_hint=(1,0.2),on_press=self.dism)
            box.add_widget(lab)
            box.add_widget(but)
            self.modl.add_widget(box)
            self.modl.open()
            self.clearinfo1()
        
    def clic1(self,sociance):
        self.box.clear_widgets()
        self.box.add_widget(self.boxbut)
        self.box.add_widget(self.box1)
        
    def clic2(self,sociance):
        self.box.clear_widgets()
        self.box.add_widget(self.boxbut)
        self.box.add_widget(self.box2)
        
MainApp().run()

