from kivy.app import App
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.boxlayout import BoxLayout

class SpeedRun(App): 
    def build(self):
        self.dsds = 0
        lp = BoxLayout(orientation='vertical')
        
        self.ldld = Label(text="KOKOKKO") 
        
        btn = Button(text="Нажмите, чтобы обновить счетчик")
        btn.bind(on_press=self.ddd) 

        lp.add_widget(self.ldld)
        lp.add_widget(btn)

        return lp


    def ddd(self, instance):
        self.dsds += 843

        self.ldld.text = str(self.dsds) 

if __name__ == "__main__":

    SpeedRun().run()