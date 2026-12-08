# ==========================================
# SPOTIFY ADMIN PANEL v0.1 (UNSTABLE)
# Skriven av: Linus (på semester)
# ==========================================

användare = ["Janne", "Linus", "Sara", "Alex"]
användar_åldrar = [27, 24, 19, 31]

låtar = [
    "The Weeknd - Blinding Lights",
    "Avicii - Levels",
    "ABBA - Dancing Queen",
    "Darude - Sandstorm"
]
låt_längder = [200, 199, 230, 225]  # Längd i sekunder

min_spellista = []
min_spellista_längder = []

rabattkoder = {
    "WRAPPED26": 0.8,
    "STUDENT": 0.5,
    "INGEN": 1.0
}

def validera_ny_användare(namn, ålder):
    if namn == "":
        raise ValueError("Du måste ange ett namn")
    if ålder < 13:
        raise ValueError("Användaren måste vara 13 år eller äldre")
    användare.append(namn)
    användar_åldrar.append(ålder)

def beräkna_royalty(antal_spelningar, antal_artister, år):
    if år < 2020:
        raise ValueError("Året måste vara 2020 eller senare")
    if antal_artister <= 0:
        raise ValueError("Det måste finnas minst en artist")
    total_pott = antal_spelningar * 0.04
    return total_pott / antal_artister

def visa_användare():
    print("\n--- Registrerade användare ---")
    for i in range(len(användare)):
        print(f"{i}: {användare[i]}")
        
    val = int(input("Välj index för att se ålder: "))
    if val >= len(användare):
        raise IndexError()
    print(f"{användare[val]} är {användar_åldrar[val]} år gammal.")

def skapa_användare():
    namn = input("Ange namn på ny användare: ")
    ålder = int(input("Ange ålder: "))
    validera_ny_användare(namn, ålder)
    print(f"Användaren {namn} har lagts till!")

def lägg_till_i_spellista():
    print("\n--- Tillgängliga låtar ---")
    for i in range(len(låtar)):
        print(f"{i}: {låtar[i]} ({låt_längder[i]} sek)")
    
    val = int(input("Välj låtnummer att lägga till: "))
    try:
        min_spellista.append(låtar[val])
        min_spellista_längder.append(låt_längder[val])
        print(f"La till '{låtar[val]}' i din spellista.")
    except IndexError:
        print("Ogiltigt låtnummer, försök igen.")

def visa_spellista():
    print("\n--- Din spellista ---")
    for i in range(len(min_spellista)):
        print(f"- {min_spellista[i]} ({min_spellista_längder[i]} sek)")
    try:
        snitt = sum(min_spellista_längder) / len(min_spellista_längder)
    except:
        snitt = 0.0
    print(f"Totalt {len(min_spellista)} låtar. Snittlängd: {snitt:.1f} sekunder.")

def skapa_ny_låt():
    titel = input("Ange artist och låttitel: ")
    sekunder = int(input("Ange längd i sekunder: "))
    
    if sekunder <= 0:
        raise ValueError("Låten måste ha en längd.")
    låtar.append(titel)
    låt_längder.append(sekunder)
    print("Låten sparades!")

def köpa_premium():
    pris = 119
    kod = input("Ange rabattkod (t.ex. STUDENT eller INGEN): ").upper()
    try:
        slutpris = pris * rabattkoder[kod]
    except KeyError:
        print("Ogiltig rabattkod, standardpris gäller.")
        slutpris = pris
    print(f"Ditt pris för Spotify Premium blir: {slutpris:.2f} kr/mån.")

def hantera_royalty():
    spelningar = int(input("Antal spelningar: "))
    artister = int(input("Antal artister som delar på låten: "))
    år = int(input("Vilket år gäller utbetalningen? "))
    
    summa = beräkna_royalty(spelningar, artister, år)
    print(f"Utbetalning per artist: {summa:.2f} kr")

def main():
    try:
        while True:
            print("\n=== SPOTIFY ADMIN PANEL v0.1 ===")
            print("1. Visa användare")
            print("2. Registrera ny användare")
            print("3. Lägg till låt i spellista")
            print("4. Visa spellista & snittlängd")
            print("5. Lägg till ny låt i systemet")
            print("6. Köp Premium med rabattkod")
            print("7. Beräkna artist-royalty")
            print("0. Avsluta")

            val = input("\nVälj ett alternativ: ")
            try: 
                if val == "1":
                    visa_användare()
                elif val == "2":
                    skapa_användare()
                elif val == "3":
                    lägg_till_i_spellista()
                elif val == "4":
                    visa_spellista()
                elif val == "5":
                    skapa_ny_låt()
                elif val == "6":
                    köpa_premium()
                elif val == "7":
                    hantera_royalty()
                elif val == "0":
                    print("Stänger ner systemet. Bra jobbat!")
                    break
                else:
                    print("Ogiltigt menyval, försök igen.")
            except ValueError as e:
                if "invalid literal" in str(e):
                    print("Du måste ange ett giltigt tal!")
                else:
                    print(e)
            except ZeroDivisionError:
                print("Du kan inte dividera med noll!")
            except KeyError:
                print("Det elementet finns inte.")
            except IndexError:
                print("Indexet finns inte i listan!")
            except Exception as e:
                print(f"{type(e).__name__}: {e}")
    except KeyboardInterrupt:
        print("\nAvslutar programmet. Hejdå!")
main()
