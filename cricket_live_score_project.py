from tkinter import *  #(tkinter for the GUI)
from tkinter.ttk import Combobox #(this is for the creation of combobox)
from PIL import ImageTk #(PIL for handling images)
from bs4 import BeautifulSoup #(is used for webscarping: parsing the HTML content and XML content)
import requests # (request is used for webscraping: to make http request)
import re #(this is for regular expressions usage)

class cricscore(): #(You define a class cricscore which handles the main functionality of your application.)

    def __init__(self,window): #(The __init__ method sets up the main window, including the background image and a combobox to select matches.)
        self.window=window
        self.window.title('LIVE CRICKET SCORE')
        self.window.geometry('913x803')
        
        self.bg=ImageTk.PhotoImage(file=r"C:\Users\teju\OneDrive\Desktop\python\python project\C_S1.png")
        bg=Label(self.window,image=self.bg).place(x=0,y=0)
        self.label=Label(self.window,text='LIVE MATCH',font=("times new roman",60),compound='center').pack(padx=100,pady=50)

        self.var=StringVar()
        self.matches=self.match_details()
        self.data=[j for j in self.matches.keys()]
        self.cb=Combobox(self.window,values=self.data,width=50)
        self.cb.place(x=250,y=200)

        self.b1=Button(self.window,text='score',font=('times new roman',20),command=self.show_match_details).place(x=10,y=380) #(this is for creation of the button)
    
    def show_match_details(self):# (show_match_details method fetches and displays the details of the selected match in a frame.)

        self.frame1=Frame(self.window,bg="#ADD8E6")
        self.frame1.place(x=100,y=280,width=800,height=200)

        y=self.matches[self.select()]

        Label(self.frame1,text=self.select()+"-"+ y['match_header'],font=("times new roman",15,"bold"),bd=0).place(x=10,y=10)
        
        Label(self.frame1,text='SCORE DETAILS: ',font=("times new roman",10,"bold"),bg="#ADD8E6",fg='black',bd=0).place(x=10,y=40)

        Label(self.frame1,text=y['score_card'],font=("times new roman",15,"bold"),bg="#ADD8E6",fg='black',bd=0).place(x=20,y=60)
        
        Label(self.frame1,text="SUMMARY: ",font=("times new roman",10,"bold"),bg="#ADD8E6",fg='black',bd=0).place(x=10,y=100)

        Label(self.frame1,text=y['summary'],font=("times new roman",15,"bold"),bg="#ADD8E6",bd=0).place(x=20,y=120)
    
    def select(self): #(Purpose: It gets the currently selected match from the Combobox widget.)    # 1

        return self.cb.get()

    
    def match_details(self): #(match_details method scraps the website for live match data and processes it to extract necessary information.)
        
        details = self.scrap()

        live_match = {}
        for i in details:

            live_team_details={}

            summary = self.match_summary(i)
            if summary is not None:
                match_header = self.match_header(i).text
                teams = self.team_name(i)
                score_card = self.team_score(i)

                live_team_details['summary'] = summary.text
                live_team_details['match_header'] = match_header
                live_team_details['score_card'] = score_card[0] +'::'+score_card[1]
                live_match[teams[0] + 'VS' +teams[1]] = live_team_details
        
        return live_match
#--------------------------------------------------------------------------------------------------------------------------------------------------------
    #(team_score, match_summary, match_header, and team_name methods extract specific details about each match)

    def team_score(self,i):
        t=[]
        team1=i.find("div",class_='cb-hmscg-bat-txt').text
        t.append(team1)
        team2=i.find("div",class_='cb-hmscg-bwl-txt').text
        t.append(team2)
        return t

    
    def match_summary(self,i):
        return i.find("div",class_='cb-mtch-crd-state')
    
    
    def match_header(self,i): 
        return i.find("div",class_='cb-mtch-crd-hdr')


    def team_name(self,i):
        t=[]
        team1=i.find("div",class_='cb-hmscg-bat-txt').text
        team1_index=re.search(r"\d",team1).start() if re.search(r"\d",team1) else len(team1)
        t.append(team1[:team1_index])

        team2=i.find("div",class_='cb-hmscg-bwl-txt').text
        team2_index=re.search(r"\d",team2).start() if re.search(r"\d",team2) else len(team2)    
        t.append(team2[:team2_index])
        print(t)
        return t
#---------------------------------------------------------------------------------------------------------------------------------------------------

    def scrap(self): #(scrap method makes an HTTP request to the website and parses the HTML content to find match details.),(used in match_detals.)
        URL='https://www.cricbuzz.com/'
        load_page = requests.get(URL) # ()
        #(Parsing the HTML Content: Breaking down the HTML content into a more accessible structure to find and extract specific data.)
        soup = BeautifulSoup(load_page.content,'html.parser')
        results = soup.find(id='match_menu_container')
        scrap_results = results.find_all("li",class_="cb-match-card")
        return scrap_results

def main():  #(The main function initializes the Tkinter window and runs the main event loop.)
    window=Tk()
    obj=cricscore(window)
    window.mainloop()

if __name__=='__main__':
    main()