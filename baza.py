import sqlite3

plik_bazy = 'waluty.db'

def polacz():
    return sqlite3.connect(plik_bazy)

def stworz_tabele():
    conn = polacz()
    cursor = conn.cursor()
    
    cursor.execute('''create table if not exists Kursy_Walut (
        id integer primary key autoincrement,
        waluta text not null,
        data text not null,
        kurs real not null,
        unique(waluta, data)
    )''')
    
    conn.commit()
    conn.close()
    print('Baza danych stworzona.')
    
def zapisz_kurs(waluta, lista_kursow):
    conn = polacz()
    cursor = conn.cursor()
    
    zapisane = 0
    for wpis in lista_kursow:
        try:
            cursor.execute('Insert or ignore into Kursy_Walut (waluta, data, kurs) values (?,?,?)',
                           (waluta, wpis['data'], wpis['mid']))
            if cursor.rowcount > 0:
                zapisane+=1
        except sqlite3.Error as e:
            print(f'Błąd zapisu: {e}')
            
    conn.commit()
    conn.close()
    print(f'Zapisano {zapisane} nowych kursów dla {waluta}.')
    
def pobierz_kursy(waluta,ile_dni=30):
    conn = polacz()
    cursor = conn.cursor()
    cursor.execute(''' select data, kurs
                   from Kursy_Walut
                   where waluta = ?
                   order by data desc
                   limit ?''', (waluta, ile_dni))
    wyniki = cursor.fetchall()
    conn.close()
    return list(reversed(wyniki))

def pokaz_statystyki(waluta):
    conn = polacz()
    cursor = conn.cursor()
    
    cursor.execute('''select 
                   min(kurs) as minimum,
                   max(kurs) as maksimum,
                   avg(kurs) as srednia,
                   count(*) as liczba_dni
                   from Kursy_Walut
                   where waluta = ?''', (waluta,))
    row = cursor.fetchone()
    conn.close()
    
    if row and row[0] is not None:
        print(f"\n--- Statystyki {waluta} ---")
        print(f"  Minimum:  {row[0]:.4f} PLN")
        print(f"  Maksimum: {row[1]:.4f} PLN")
        print(f"  Średnia:  {row[2]:.4f} PLN")
        print(f"  Dni danych: {row[3]}")
    else:
        print(f"Brak danych dla {waluta} w bazie.")