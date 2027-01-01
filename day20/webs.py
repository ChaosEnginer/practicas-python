#20day-1

#prueba de Webbrowser

import webbrowser

url = [
    'https://www.youtube.com/?app=desktop&hl=es',
    'https://claude.ai/new',   
]

for a in url:
    webbrowser.open(a)

for a in url:
    webbrowser.open_new_tab(a)