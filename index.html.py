<!DOCTYPE html>
<html lang="de">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Mein Python Terminal</title>
  <link rel="stylesheet" href="https://pyscript.net/releases/2024.11.1/core.css" />
  <script type="module" src="https://pyscript.net/releases/2024.11.1/core.js"></script>
</head>
<body>
  <h2>Mein Python Terminal</h2>
  <script type="py" terminal>
    

import time


anzahl=0
durchschnit=0
S2=str("Noten:")
print("maximale Punktzahl")
b=int(input(""))
a=0

S1=str(S2)
S2=str(S1)
repet=1
while repet>0:
    print(".","\033[1A\033[1C")
    print(".","\033[1A\033[2C")
    print(".","\033[1A\033[3C")
    print("Name des Schülers:")
    Schüler=input("")
    S1=S2,Schüler
    S2=S1
    print("   /",b,"\033[1A")
    a=int(input(""))
    S1=S2,a,"/",b
    S2=S1

    Note=(6-(a*(100/b))/(100/6)/1.2)
    if Note>0:
        Note=str(Note)
        rundung=Note[2]
    else:
        rundung=0
        Note=str(Note)
    Note1=Note[0]
    Note1=int(Note1)
    rundung=int(rundung)
    wert=int(0)

    if rundung<=2:
        ad=""
        wert=0
    else:
        if rundung<=7:
            ad="-"
            wert=-0.5
        else:
            ad="+"
            wert=0.5
            Note1=+1

    wert=int(wert)
    End=Note1,ad
    print(End)
    S1=(S2,"Note:",End,"_")
    S2=str(S1)
    wert=+Note1
    durchschnit=+wert
    anzahl=+1
    S1= S2.replace("'","").replace(",","").replace(")","").replace("(","")
    S2=S1
    print(S1.replace("_","\033[-1A"))
    print("Durchschnit:",durchschnit/anzahl)
    print("")
    print("")
    print("drücke Enter um fordzufahren","\033[1A")

    weiter="-",input(""),"-"
    if weiter==('-', '', '-'):
        time.sleep(3)
        repet=repet+1
    else:
        repet2=1
        print("")
        if repet2>30:
            print(S1)
        else:
            repet2+1
  </script>
</body>
</html>