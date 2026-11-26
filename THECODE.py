
spelar_namn= input ("HEJ,spleare jag heter Polly vad heter du?")
kon1= input (f"Hallå {spelar_namn} vad säger du.(Pasta pesto) eller (Pesto pasta)? ")
if kon1 == ("pasta pesto"):
    print ("va du är fan helt pantad varför skulle man säga det?")
else:
    print("Mongo är du pantad eller?")  

val1= input("Polly förloäpa dig hårt, Vad vill du göra åt saken ? prata ila om hennes (familj) (säga att hon är under utvcklad) eller (slå henne) ")

if val1== ("familj"):
    print ("Game on, Polly bitch slapa dig. Du har 90 HP och Polly 100HP")
if val1 == ("underutvecklad"):
    print ("Polly slår dig i magen ")
if val1 == ("slå henne"):
    print ("nu börjar fighten")

Pollysliv = 100
dit_liv = 90


while Pollysliv>0 and dit_liv>0:
    fråga1= input ("För att göra skada på Polly måste du svara rätt på några frågor. Fråga 1, har du rätt på denna fråga så kommer du kunna använda en pasta slev. Vilket år började första världskriget? (1901)(1939)(1914)")
    if fråga1 == 1914:
       print ("snyggt, med pasta sleven så river du upp Pollys ben och hon tappar mycket blod Polly tappar 30 liv. Du har 90 hon har 70 liv")
    else:
        print ("FEL, Polly hinner sparka dig i skrevet medans du tänker, - 20 hp ")
    
    fråga2 = input ("fråga 2, Säg ett bilmärke, ju mer ovanligt deso mer skada kommer du göra på polly, men tar du ett för vanligt bilmärke så kommer Polly göra skada på dig. Skriv ett bil märke")
    if fråga2== 2:
        print  



