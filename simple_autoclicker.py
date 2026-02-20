import pyautogui
from appJar import gui

def buttonPress(btn):
    if btn == "Start":
        try:
            amount = int(app.getEntry("amount"))
        except ValueError:
            app.errorBox("Erreur", "Veuillez entrer un nombre valide")
            return

        click_type = app.getRadioButton("click")

        if click_type == "Right Click":
            button_type = "right"
        else:
            button_type = "left"

        for _ in range(amount):
            pyautogui.click(button=button_type)

app = gui("simple_autoclicker")
app.setSize("400x300")

app.setSticky("new")
app.addLabel("label1", "Enter amount of clicks you want", row=0)
app.addEntry("amount", row=1)

app.addRadioButton("click", "Right Click", row=2)
app.addRadioButton("click", "Left Click", row=2)

app.addButton("Start", buttonPress, row=3)

app.go()