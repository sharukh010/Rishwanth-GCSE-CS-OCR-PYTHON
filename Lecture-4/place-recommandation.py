import random 

RIO_DE_JENIRO = 1 
PARIS = 2 
BEIJING = 3 
CUSCO = 4 
AGRA = 5 
ROME = 6 
NEW_YORK = 7 
GIZA = 8 
SYDNEY = 9 
PETRA = 10 

recommandation = random.randint(1,10)

if recommandation == RIO_DE_JENIRO: 
    print("Rio de Janeiro, Brazil")
elif recommandation == PARIS: 
    print("Paris, France")
elif recommandation == BEIJING: 
    print("Beijing, China")
elif recommandation == CUSCO: 
    print("Cusco, Peru")
elif recommandation == AGRA: 
    print("Agra, India")
elif recommandation == ROME: 
    print("Rome, Italy")
elif recommandation == NEW_YORK: 
    print("New York, USA")
elif recommandation == GIZA: 
    print("Giza, Egypt")
elif recommandation == SYDNEY: 
    print("Sydney, Australia")
elif recommandation == PETRA: 
    print("Petra, Jordan")