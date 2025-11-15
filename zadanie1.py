import random
import statistics
import datetime

WARUNKI = ["Słonecznie", "Deszczowo", "Zachmurzenie"]
MIN_TEMP = -10
MAX_TEMP = 35
OUTPUT_FILE = "raport.txt"

def generuj_temp_losowa():
    return random.randint(MIN_TEMP, MAX_TEMP)

def generuj_prognoze(miasto, temp=None, warunki=None):
    if temp is None:
        temp = generuj_temp_losowa()
    if warunki is None:
        warunki = random.choice(WARUNKI)
    return {"miasto": miasto.strip(), "temp": temp, "warunki": warunki}

def format_prognozy(p):
    return f"Miasto: {p['miasto']}, Temperatura: {p['temp']}°C, Warunki: {p['warunki']}"

def pokaz_prognozy(lista_prognoz):
    if not lista_prognoz:
        print("Brak prognoz do wyświetlenia.")
        return
    szer_miasto = max(len(p['miasto']) for p in lista_prognoz)
    print(f"{'Miasto'.ljust(szer_miasto)} | Temperatura | Warunki")
    print('-' * (szer_miasto + 3 + 12 + 3 + 10))
    for p in lista_prognoz:
        print(f"{p['miasto'].ljust(szer_miasto)} | {str(p['temp']).rjust(11)} | {p['warunki']}")

def analiza(lista_prognoz):
    temps = [p['temp'] for p in lista_prognoz]
    srednia = statistics.mean(temps)
    max_p = max(lista_prognoz, key=lambda x: x['temp'])
    min_p = min(lista_prognoz, key=lambda x: x['temp'])
    return srednia, max_p, min_p

def zapisz_do_pliku(lista_prognoz, srednia, max_p, min_p):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("Raport pogodowy\n")
        f.write(str(datetime.datetime.now()) + "\n\n")
        for p in lista_prognoz:
            f.write(format_prognozy(p) + "\n")
        f.write("\nAnaliza:\n")
        f.write(f"Średnia temperatura: {srednia:.2f}°C\n")
        f.write(f"Najwyższa temperatura: {max_p['temp']}°C, {max_p['miasto']}\n")
        f.write(f"Najniższa temperatura: {min_p['temp']}°C, {min_p['miasto']}\n")

def main():
    tryb = input("Tryb (1 = ręczny, 2 = losowy): ")
    if tryb == "1":
        miasto = input("Podaj miasto: ")
        temp = int(input("Podaj temperaturę: "))
        prognoza = generuj_prognoze(miasto, temp=temp)
        lista = [prognoza]
    else:
        miasta = input("Podaj miasta oddzielone przecinkami: ").split(',')
        lista = [generuj_prognoze(m) for m in miasta]
    pokaz_prognozy(lista)
    srednia, max_p, min_p = analiza(lista)
    print(f"Średnia temperatura: {srednia:.2f}°C")
    print(f"Najwyższa temperatura: {max_p['temp']}°C, {max_p['miasto']}")
    print(f"Najniższa temperatura: {min_p['temp']}°C, {min_p['miasto']}")
    zapisz_do_pliku(lista, srednia, max_p, min_p)

if __name__ == "__main__":
    main()
 