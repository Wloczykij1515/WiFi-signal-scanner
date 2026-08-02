# 📡 ESP32 WiFi Range Sensor

## 📌 Opis projektu
Celem projektu jest stworzenie prostego i użytecznego na co dzień sensora zasięgu WiFi.
ESP32 odczytuje sieci z wbudowanego odbiornika 2.4GHz, przetwarza je i wypisuje w konsoli oraz sygnalizuje wynik wbudowaną diodą LED.

Projekt skierowany jest do użytku domowego, gdzie sieci mają unikatowe SSID. Aby wykorzystać projekt w środowisku, w którym różne routery mogą mieć tę samą nazwę sieci (np. sieci firmowe, mesh), skrypt trzeba zmodyfikować tak, aby identyfikował routery po adresie MAC zamiast po SSID — w takim przypadku konieczne będzie też stałe podłączenie laptopa do podglądu wyników.

## 🏗️ Architektura systemu
```
Sieć WiFi
    ↓
  ESP32  →  LED
    ↓
  Konsola
```

## ✨ Funkcje
* Odczyt wielu sieci WiFi 2.4GHz
* Pokazanie prawdziwego RSSI
* Sygnał świetlny diodą LED
* Zapis historii pomiarów do pliku CSV

## 🔧 Wymagania sprzętowe
* Płytka ESP32 (DEVKIT V1)
* Dioda LED — wbudowana
* Przycisk — wbudowany
* Kabel USB do zasilania i wgrania firmware

## 💡 Sygnały świetlne
Klasyfikacja jakości sygnału na podstawie wartości bezwzględnej RSSI (czyli RSSI bez znaku minus, w dBm):

| Jakość sygnału | Zakres \|RSSI\| (dBm) | Sygnalizacja LED |
|---|---|---|
| BARDZO DOBRY | ≤ 59 dBm | 2 sekundy stałego światła + 3 szybkie mignięcia |
| DOBRY | 60–70 dBm | 2 sekundy stałego światła + 5 szybkich mignięć |
| SŁABY | ≥ 71 dBm | 2 sekundy stałego światła + ciągłe miganie aż do kolejnego testu |


## ⚙️ Instalacja i konfiguracja

### 1. Wgranie MicroPython na ESP32
Pobierz odpowiednią wersję firmware MicroPython i wgraj ją na płytkę ESP32.

### 2. Konfiguracja urządzenia
Uzupełnij dane w pliku [config.py](config.py):
```python
WIFI_SSID = "NAZWA SIECI WIFI 2.4GHz"
NAZWA_PLIKU = "pomiary.csv"
```

### 3. Uruchomienie
Po podłączeniu ESP32 do zasilania urządzenie:
1. Czeka na wciśnięcie wbudowanego przycisku
2. Skanuje wybraną sieć WiFi
3. Wypisuje wartości w konsoli
4. Daje sygnały świetlne

## 🖥️ Przykładowy output konsoli
```shell
Skanowanie w poszukiwaniu: Tenda_866500...
SSID: Tenda_866500 | RSSI: -49 dBm | MAC: cc:2d:21:86:65:01 | ZASIĘG: BARDZO DOBRY
```

## 📊 Zapis do pliku CSV
Każdy pomiar jest dopisywany do pliku wskazanego przez `NAZWA_PLIKU` w [config.py](config.py). Przy pierwszym zapisie plik otrzymuje nagłówek, a kolejne pomiary są dodawane na końcu (dane nie są nadpisywane).

Format pliku:
```csv
ssid,rssi_dbm,mac,zasieg
```


## 📁 Struktura projektu
```
├── main.py
├── config.py
├── boot.py
├── pomiary.csv   ← generowany automatycznie przy pierwszym pomiarze
└── README.md
```

## 👤 Autor
Wloczykij1515
