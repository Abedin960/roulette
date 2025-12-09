

import random

def roulette_med_saldo():
   
    saldo = 1000  
    
   
    svarta_nummer = {2, 4, 6, 8, 10, 11, 13, 15, 17, 20, 22, 24, 26, 28, 29, 31, 33, 35}
   

    print("--- Välkommen till Roulette med Saldo ---")
    print(f"Ditt startsaldo är: **{saldo} kr**")

    
    while saldo > 0:
        print("\n-------------------------------------------")
        print(f"Nuvarande saldo: {saldo} kr")
        
       
        while True:
            try:
                insats = int(input("Hur mycket vill du satsa? (Max insats = ditt saldo): "))
                
                if 0 < insats <= saldo:
                    break
                else:
                    print("Ogiltig insats. Du måste satsa mer än 0 och max ditt saldo.")
            except ValueError:
                print("Ogiltig inmatning. Ange ett heltal för insatsen.")
        

        while True:
            farg_satsning = input("Vill du satsa på **RÖD** eller **SVART**? ").upper()
           
            if farg_satsning in ("RÖD", "SVART"):
                break
            else:
                print("Ogiltigt val. Vänligen skriv 'RÖD' eller 'SVART'.")

  
        vinnande_nummer = random.randint(0, 36)
        
        vinnande_farg = ""
      
        if vinnande_nummer == 0:
            vinnande_farg = "GRÖN" 
        elif vinnande_nummer in svarta_nummer:
            vinnande_farg = "SVART"
        else: 
            vinnande_farg = "RÖD"

        print(f"\nKulan snurrar...")
        print(f"Det vinnande numret är **{vinnande_nummer}** ({vinnande_farg})!")
        
       
        if farg_satsning == vinnande_farg:
           
            saldo += insats
            print(f"🎉 VINST! {farg_satsning} vann! Du vinner {insats} kr.")
        else:
            
            saldo -= insats
            print(f"Tyvärr, du förlorade. Du satsade {insats} kr på {farg_satsning}.")

   
    print("\n-------------------------------------------")
    print("GAME OVER! Ditt saldo är slut. Tack för att du spelade!")


roulette_med_saldo()