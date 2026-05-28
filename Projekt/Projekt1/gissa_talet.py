import os
import random
os.system('cls')

spelar=True
#huvudloopen
while spelar:
    os.system('cls')
    tries=7
    secret=random.randint(1,100)
    
    while tries >0:
        try:
            guess=int(input(f"Försök kvar: {tries}. Gissa det hemliga talet: "))

        except: 
            print(f"skriv endast med siffror") 
            continue
        if guess == secret:
            print("Grattis, du valde rätt tal!")
            break
        elif guess>secret:
            print("Din gissning är för hög.")
            tries-=1
        else:
            print("Din gissning är för låg.")
            tries-=1
    if tries == 0:
        print(f"Du fick tyvärr slut på försök, det hemliga talet var:{secret}.")
    svar=input("Vill du spela igen? (Ja/Nej):")
    if svar in ["Nej", "nej", "NEJ", "n", "no"]:
        spelar=False
        print("tack för att du spelade!")
    else:
        os.system('cls')