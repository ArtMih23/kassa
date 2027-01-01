# Рисует машинки: фон приложения и аватарку
def wheel(x,y,r): return f'<circle cx="{x}" cy="{y}" r="{r}"/><circle cx="{x}" cy="{y}" r="{r*.38:.1f}"/>'
def sedan(): return '<path d="M4 34v-7q0-5 6-6l12-2 9-10q2-3 7-3h18q5 0 8 3l10 10 10 2q6 1 6 7v5q0 2-3 2h-5M21 36h40M9 36H6q-2 0-2-2"/><path d="M28 19l7-8h9v8zM49 19v-8h7q3 0 5 2l5 6z"/>'+wheel(15,36,6)+wheel(73,36,6)
def van(): return '<path d="M4 40V12q0-7 7-7h58q6 0 10 5l12 14q9 2 9 8v8q0 2-3 2h-6M25 42h50M11 42H6q-2 0-2-2"/><path d="M11 12h17v11H11zM34 12h17v11H34zM57 12h12q3 0 5 2l8 9H57z"/>'+wheel(18,42,7)+wheel(84,42,7)
def minibus(): return '<path d="M4 50V12q0-8 8-8h100q9 0 13 8l8 18q3 5 3 11v9q0 2-3 2h-5M29 52h82M13 52H6q-2 0-2-2"/><path d="M11 13h18v14H11zM35 13h18v14H35zM59 13h18v14H59zM83 13h18v14H83zM107 13h6q4 0 6 4l6 14h-18z"/>'+wheel(21,52,8)+wheel(120,52,8)
def coach(): return '<path d="M4 58V12q0-8 8-8h150q8 0 9 8l3 26v20q0 3-3 3h-12M52 61h87M34 61H7q-3 0-3-3"/><path d="M11 13h22v18H11zM38 13h22v18H38zM65 13h22v18H65zM92 13h22v18H92zM119 13h22v18h-22zM147 13h15l4 24h-19z"/><path d="M4 44h143"/>'+wheel(43,61,9)+wheel(149,61,9)
def at(s,x,y,k=1,flip=0): return f'<g transform="translate({x} {y}) scale({-k if flip else k} {k})">{s}</g>'
bg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="420" viewBox="0 0 400 420"><g fill="none" stroke="#475263" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
{at(van(),22,22)}{at(coach(),196,10)}{at(sedan(),150,128,1,1)}{at(minibus(),226,116)}{at(coach(),24,226)}{at(van(),352,232,1,1)}{at(sedan(),38,354)}{at(minibus(),330,340,1,1)}</g>
<g stroke="#4b4a33" stroke-width="3" stroke-linecap="round"><path d="M0 100h400M0 200h400M0 312h400M0 412h400" stroke-dasharray="26 24"/></g></svg>'''
open('bg.svg','w').write(bg)
av=f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="640" viewBox="0 0 640 640"><rect width="640" height="640" fill="#ffd400"/>
<rect y="428" width="640" height="212" fill="#23272e"/><path d="M-10 540h660" stroke="#ffd400" stroke-width="16" stroke-dasharray="76 54"/>
<path d="M112 408V232q0-38 38-38h262q30 0 48 24l54 72q44 8 44 46v72q0 14-14 14H126q-14 0-14-14z" fill="#23272e"/>
<path d="M150 232h78v60h-78zM250 232h78v60h-78zM350 232h56q12 0 20 10l36 50H350z" fill="#fff6c2"/>
<path d="M112 340h446" stroke="#ffd400" stroke-width="10"/>
<circle cx="204" cy="424" r="50" fill="#23272e" stroke="#ffd400" stroke-width="12"/><circle cx="204" cy="424" r="18" fill="#fff6c2"/>
<circle cx="462" cy="424" r="50" fill="#23272e" stroke="#ffd400" stroke-width="12"/><circle cx="462" cy="424" r="18" fill="#fff6c2"/></svg>'''
open('avatar.svg','w').write(av)
h=f'''<svg xmlns="http://www.w3.org/2000/svg" width="552" height="96" viewBox="0 0 552 96"><path d="M0 86h552" stroke="#ffd400" stroke-width="3" stroke-dasharray="26 18"/>
<g fill="none" stroke="#ffd400" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{at(sedan(),2,30)}{at(van(),104,23)}{at(minibus(),220,12)}{at(coach(),376,2)}</g></svg>'''
open('cars.svg','w').write(h)
