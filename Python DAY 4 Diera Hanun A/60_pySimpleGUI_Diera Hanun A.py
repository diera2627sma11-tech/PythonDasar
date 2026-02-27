import PySimpleGUI as sg

layout = [[sg.Button('klik Saya')]]

window = sg.window('Contoh Program PySimpleGUI', layout)

while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED:
        break
    elif event =='Klil Saya':
        print('Tombol diklik')

        window.close()