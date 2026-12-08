# Projekt: spotify (frfr)

## Bakgrund
Det är fredag eftermiddag. Din kollega Linus har precis vibekodat klart det nya systemet för att hantera användare, spellistor och utbetalningar till artister – och sedan gått på semester i tre veckor utan att lämna kvar något telefonnummer. 

Problemet? Han har inte skrivit **en enda rad felhantering**. 

Just nu kraschar hela programmet så fort en användare stavar fel, skriver bokstäver istället för siffror, eller försöker dela en spellista på 0 personer. Janne i supporten håller på att få ett sammanbrott.

## Ditt uppdrag
1. Klona ner detta repo till din dator.
2. Öppna `spotify_admin.py` och provkör programmet. Försök aktivt att få det att krascha på så många sätt som möjligt!
3. Bygg in felhantering (`try`, `except`, `raise`, `assert`) så att programmet **aldrig kraschar**, oavsett hur konstiga saker användaren matar in.

## Kravlista (Definition of Done (DoD))
För att din inlämning ska bli godkänd måste programmet hantera följande:

- [x] **Siffror & Text (`ValueError`):** Programmet får inte krascha om användaren skriver text där det förväntas ett heltal eller decimaltal.
- [x] **Listor & Index (`IndexError`):** Om användaren väljer en låt eller användare som inte finns i listan (inklusive negativa tal som `-1`!) ska ett tydligt felmeddelande visas.
- [x] **Rabattkoder (`KeyError`):** Om man skriver in en rabattkod som inte finns ska programmet fånga felet och meddela att koden är ogiltig.
- [x] **Rimlighetskontroller (`raise` / `assert`):**
  - Det ska inte gå att registrera en användare med tomt namn eller som är under 13 år (`raise ValueError`).
  - Det ska inte gå att skapa en låt med 0 eller negativa sekunder (`raise ValueError`).
  - Beräkning av artist-royalty (`beräkna_royalty`) får inte köras för årtal före Spotifys grundande 2006 (`assert` eller `raise`).
- [x] **Matematik (`ZeroDivisionError`):** Det ska inte gå att beräkna snittlängd på en tom spellista (0 låtar) eller dela artist-royalty på 0 artister.
- [x] **Avslut (`KeyboardInterrupt`):** Om någon trycker `Ctrl + C` i terminalen ska programmet avslutas snyggt med en hälsning istället för röd feltext.
