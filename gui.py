import tkinter as tk
import tkinter.filedialog
import tkinter.messagebox
from converter import convert
import os

class MainGUI():
    def __init__(self):
        self.file_name=""
        self.root = tk.Tk()
        self.root.geometry("500x500")
        self.button1 = tk.Button(self.root,text="参照",command=self.filedialog_popup)
        self.label = tk.Label(self.root,text="ファイルが未選択です")
        self.button2 = tk.Button(self.root,text="実行",command=self.execute)
        
        self.root.title("建設ニュース変換")
        self.button1.pack()
        self.label.pack()
        self.button2.pack()        
        
        self.root.mainloop()
        
    def execute(self):
        if self.file_name:
            try:
                convert(self.file_name)
                tkinter.messagebox.showinfo(title="実行完了",message="変換が完了しました")
                self.file_name=""
                self.label["text"] = "ファイルが未選択です"
            except Exception as e:
                tkinter.messagebox.showerror(title="エラー",message=f"エラーが発生しました:{e}")
        else:
            tkinter.messagebox.showerror(title='エラー', message='ファイルが選択されていません')
    
    def filedialog_popup(self):
        fTyp = [("データファイル", "*.xlsx;")]
        iDir = os.path.abspath(os.path.dirname(__name__))
        file_name = tkinter.filedialog.askopenfilename(filetypes=fTyp, initialdir=iDir)
        self.file_name = file_name
        self.label["text"]=f"{file_name}が選択されました。"
        
    
        
if __name__ == "__main__":
    MainGUI()