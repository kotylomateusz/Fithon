import sqlite3
from datetime import date 
class DataBaseManager:
    def __init__(self, db_name): 
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_tables()
        
    def create_tables(self):
        self.cursor.execute('''
            create table if not exists products (
                id integer primary key autoincrement,
                name text not null,
                kcal integer not null,
                protein real,
                fat real, 
                carbs real
            )
        ''')
        self.cursor.execute('''
            create table if not exists daily_log (
                id integer primary key autoincrement,
                product_id integer,
                amount real,
                meal_type text,           
                date text
            )
        ''')
        self.connection.commit()
    
    def add_product(self, name, kcal, protein, fat, carbs):
        self.cursor.execute('''
            insert into products (name, kcal, protein, fat, carbs)
            values (?, ?, ?, ?, ?)
        ''', (name, kcal, protein, fat, carbs))
        self.connection.commit()

    def get_products(self):
        self.cursor.execute("Select * from products order by name asc")
        return self.cursor.fetchall()
    
    def add_log_entry(self, product_id, amount, meal_type):
        today = str(date.today())
        self.cursor.execute('''
            insert into daily_log (product_id, amount, meal_type, date)
            values (?, ?, ?, ?)
        ''', (product_id, amount, meal_type, today))
        self.connection.commit()

    def get_today_summary(self): 
        today = str(date.today())
        self.cursor.execute('''
            select products.name, products.kcal, products.protein, products.fat, products.carbs, daily_log.amount, daily_log.meal_type
            from daily_log
            join products on daily_log.product_id = products.id
            where daily_log.date = ?
        ''', (today,))                
        return self.cursor.fetchall()
    
    def check_if_empty(self):
        self.cursor.execute("select count(*) from products")
        count = self.cursor.fetchone()[0]
        return count == 0
        
    

class User:
    def __init__(self, weight, height, age, sex, activity):
        self.weight = weight 
        self.height = height
        self.age = age
        self.sex = sex
        self.activity = activity 
    
    def calculate_bmr(self):
        if self.sex == "M":
            return (10 * self.weight) + (6.25 * self.height) - (5 * self.age) + 5
        else:
            return (10 * self.weight) + (6.25 * self.height) - (5 * self.age) - 161
    
    def calculate_total_calories(self):
            return self.calculate_bmr() * self.activity 

if __name__ == "__main__":
    db = DataBaseManager("diet_app.db")

    print(r"""
  _____ _ _   _   _             
 |  ___(_) |_| | | | ___  _ __  
 | |_  | | __| |_| |/ _ \| '_ \ 
 |  _| | | |_|  _  | (_) | | | |
 |_|   |_|\__|_| |_|\___/|_| |_|
    """)
    print("   Witaj w FitHon - kalkulatorze dietetycznym!\n")

    lista_produktow = [
        ("Pomidor (sztuka ok. 170g)", 34, 1.6, 0.3, 7.0),
        ("Ogórek (100g)", 14, 0.7, 0.1, 2.9),
        ("Papryka czerwona (100g)", 32, 1.3, 0.5, 6.6),
        ("Marchew (100g)", 41, 0.9, 0.2, 9.6),
        ("Brokuł (surowy, 100g)", 34, 2.8, 0.4, 7.0),
        ("Cebula (100g)", 40, 1.1, 0.1, 9.3),
        ("Szpinak (świeży, 100g)", 23, 2.9, 0.4, 3.6),
        ("Ziemniaki (surowe, 100g)", 77, 2.0, 0.1, 17.5),
        ("Cukinia (100g)", 17, 1.2, 0.3, 3.1),
        ("Sałata lodowa (100g)", 14, 0.9, 0.1, 2.9),
        ("Jabłko (średnie, ok. 180g)", 94, 0.5, 0.3, 25.0),
        ("Banan (średni, ok. 120g)", 105, 1.3, 0.4, 27.0),
        ("Pomarańcza (100g)", 47, 0.9, 0.1, 11.8),
        ("Truskawki (100g)", 32, 0.7, 0.3, 7.7),
        ("Borówki (100g)", 57, 0.7, 0.3, 14.5),
        ("Gruszka (średnia, ok. 160g)", 91, 0.6, 0.2, 24.0),
        ("Cytryna (100g)", 29, 1.1, 0.3, 9.3),
        ("Maliny (100g)", 52, 1.2, 0.7, 11.9),
        ("Kiwi (sztuka ok. 75g)", 46, 0.8, 0.4, 11.0),
        ("Winogrona (100g)", 69, 0.7, 0.2, 18.1),
        ("Pierś z kurczaka (surowa, 100g)", 99, 21.5, 1.3, 0.0),
        ("Wołowina (polędwica, 100g)", 125, 22.0, 4.0, 0.0),
        ("Schab wieprzowy (surowy, 100g)", 126, 23.0, 3.5, 0.0),
        ("Indyk (pierś, 100g)", 84, 19.2, 0.7, 0.0),
        ("Łosoś świeży (100g)", 208, 20.0, 13.0, 0.0),
        ("Dorsz świeży (100g)", 82, 18.0, 0.7, 0.0),
        ("Tuńczyk (w wodzie, 100g)", 116, 26.0, 1.0, 0.0),
        ("Jajko kurze (sztuka, ok. 60g)", 84, 7.5, 5.8, 0.4),
        ("Twaróg chudy (100g)", 86, 19.8, 0.5, 3.5),
        ("Twaróg półtłusty (100g)", 133, 18.7, 4.7, 3.7),
        ("Ryż biały (suchy, 100g)", 344, 6.7, 0.7, 78.9),
        ("Ryż brązowy (suchy, 100g)", 354, 7.5, 2.7, 76.2),
        ("Płatki owsiane (100g)", 366, 13.5, 7.0, 58.0),
        ("Kasza gryczana (sucha, 100g)", 336, 12.6, 3.1, 69.3),
        ("Makaron pełnoziarnisty (suchy, 100g)", 333, 14.0, 2.5, 62.0),
        ("Makaron jasny (suchy, 100g)", 357, 12.0, 1.4, 74.0),
        ("Kasza jaglana (sucha, 100g)", 348, 10.5, 2.9, 71.6),
        ("Komosa ryżowa (Quinoa, 100g)", 368, 14.1, 6.1, 64.2),
        ("Chleb żytni razowy (kromka ok. 35g)", 78, 2.1, 0.6, 15.5),
        ("Bułka kajzerka (sztuka ok. 50g)", 148, 4.1, 2.3, 28.5),
        ("Oliwa z oliwek (łyżka 10g)", 88, 0.0, 10.0, 0.0),
        ("Olej rzepakowy (łyżka 10g)", 88, 0.0, 10.0, 0.0),
        ("Masło (10g)", 74, 0.1, 8.2, 0.1),
        ("Orzechy włoskie (30g)", 196, 4.5, 19.5, 4.1),
        ("Migdały (30g)", 172, 6.0, 15.0, 6.0),
        ("Awokado (sztuka ok. 140g)", 224, 2.8, 21.0, 11.8),
        ("Wiórki kokosowe (10g)", 66, 0.6, 6.5, 2.4),
        ("Masło orzechowe (łyżeczka 15g)", 94, 3.8, 8.1, 3.1),
        ("Soczewica czerwona (sucha, 100g)", 341, 25.4, 3.0, 57.5),
        ("Cieciorka (sucha, 100g)", 364, 19.0, 6.0, 61.0)
    ]

    if db.check_if_empty():
        print("Baza jest pusta. Dodaję produkty startowe...")
        for p in lista_produktow:
            db.add_product(p[0], p[1], p[2], p[3], p[4])
        
        print("Produkty dodane!")
    
    else:
        print("Produkty już istnieją w bazie. Pomijam dodawanie.")

    while True: 
        print("\n--- MENU ---")
        print("1. Dodaj posiłek")
        print("2. Dodaj nowy produkt do bazy")
        print("3. Zobacz dzisiejsze podsumowanie")
        print("4. Oblicz swoje zapotrzebowanie")
        print("5. Wyjście")

        choice = input("Wybierz opcję: ")

        if choice == "5":
            print("Kończymy na dziś!")
            break


        elif choice == "2":
            try: 
                name = input("Podaj nazwę produktu: ")
                kcal = int(input("Podaj kalorie: "))
                protein = float(input("Podaj białko: "))
                fat = float(input("Podaj tłuszcz: "))
                carbs = float(input("Podaj węglowodany: "))

                db.add_product(name, kcal, protein, fat, carbs)
                print("Produkt dodany!")
            except ValueError:
                print("!!! Błąd: Podana wartość musi być liczbą.")
        
        elif choice == "4":
            print("\n--- Kalkulator zapotrzebowania (BMR) ---")
            try:
                weight = float(input("Podaj swoją wagę (kg): "))
                height = int(input("Podaj swój wzrost (cm): "))
                age = int(input("Podaj swój wiek (w latach): "))
                sex = input("Wybierz swoją płeć (M/K): ").upper()
               
                print("\n--- Poziomy aktywności (PAL) ---")
                print("1.2 - Brak aktywności (praca siedząca)")
                print("1.4 - Lekka aktywność (trening 1-3 razy w tyg.)")
                print("1.6 - Średnia aktywność (trening 3-5 razy w tyg.)")
                print("1.8 - Wysoka aktywność (codzienne treningi)")
                print("2.0 - Zawodowy sport lub ciężka praca fizyczna")
                activity = float(input("Podaj swój poziom aktywności (PAL): "))

                user = User(weight, height, age, sex, activity)
                
                wynik = user.calculate_total_calories()
                print(f"twoje zapotrzebowanie to {wynik} kcal.")

            except ValueError:
                print("\n!!! Błąd: Podałeś błędne dane! (Waga, wzrost i wiek muszą być liczbami.) ")
        


        elif choice == "1":
            print("\n--- Wybierz posiłek ---")
            print("1. Śniadanie")
            print("2. II Śniadanie")
            print("3. Obiad")
            print("4. Podwieczorek")
            print("5. Kolacja")

            m_choice = input("Numer posiłku: ")
            meal_type = "Przekąska" 

            if m_choice == "1": meal_type = "Śniadanie"
            elif m_choice == "2": meal_type = "II Śniadanie"
            elif m_choice == "3": meal_type = "Obiad"
            elif m_choice == "4": meal_type = "Podwieczorek"
            elif m_choice == "5": meal_type = "Kolacja"

            while True:
                print(f"\n--- Dodajesz do: {meal_type} ---")
                products = db.get_products()

                for index, p in enumerate(products, 1):
                    print(f"{index}. {p[1]} ({p[2]} kcal)")

                try:
                    wybor_uzytkownika = int(input("Podaj numer z listy: "))
                    if wybor_uzytkownika < 1:
                        raise ValueError
                    wybrany_produkt = products[wybor_uzytkownika - 1]
                    product_id = wybrany_produkt[0]

                    amount = float(input("Ile zjadłeś? (ilość sztuk lub wielokrotność gramatury np. 1.5 lub 0.6): "))
                    db.add_log_entry(product_id, amount, meal_type)
                    print(f"Dodano: {wybrany_produkt[1]}!")

                except (ValueError, IndexError):
                    print("!!! Błąd: Nieprawidłowy numer lub ilość.")

                decyzja = input("Czy chcesz dodać kolejny produkt do tego posiłku? (t/n): ").lower()
                if decyzja != 't':
                    break


        elif choice == "3": 
            print("\n--- Podsumowanie dnia ---")
            summary = db.get_today_summary()

            posilki = {
                "Śniadanie": [],
                "II Śniadanie": [],
                "Obiad": [], 
                "Podwieczorek": [],
                "Kolacja": [],
                "Przekąska": []
            }

            suma_dnia = 0
            suma_bialka = 0
            suma_tluszczow = 0
            suma_weglowodanow = 0

            for r in summary:
                name = r[0]
                kcal_100g = r[1]
                protein = r[2]
                fat = r[3]
                carbs = r[4]
                amount = r[5]
                meal_type = r[6]

                suma_dnia += kcal_100g * amount
                suma_bialka += protein * amount
                suma_tluszczow += fat * amount
                suma_weglowodanow += carbs * amount
                
                opis = f" - {name} ({amount}x): {kcal_100g*amount:.1f} kcal (B: {protein*amount:.1f}g, T: {fat*amount:.1f}g, W: {carbs*amount:.1f}g)"

                if meal_type in posilki:
                    posilki[meal_type].append(opis)
                else:
                    posilki["Przekąska"].append(opis)

            for nazwa, lista_produktow in posilki.items():
                if len(lista_produktow) > 0:
                    print(f"\n{nazwa}:")
                    for p in lista_produktow:
                        print(p)

            print(f"\n=== Łącznie dziś: {suma_dnia:.1f} kcal | B: {suma_bialka:.1f} g | T: {suma_tluszczow:.1f} g | W: {suma_weglowodanow:.1f} g ===")

