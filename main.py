import network
import time
import os
import machine
import ubinascii
from config import WIFI_SSID, NAZWA_PLIKU
from machine import Pin

led = machine.Pin(2, Pin.OUT)
zasieg = ''

# miganie dioda


def migniecie(x):
    for i in range(x):
        led.value(1)
        time.sleep(0.4)
        led.value(0)
        time.sleep(0.4)


def start_diody():
    led.value(1)
    time.sleep(2)
    led.value(0)
    time.sleep(2)


# zapis pomiaru do pliku CSV
def zapisz_do_csv(ssid, rssi, bssid, zasieg):
    naglowek_potrzebny = False
    try:
        os.stat(NAZWA_PLIKU)
    except OSError:
        naglowek_potrzebny = True

    with open(NAZWA_PLIKU, 'a') as plik:
        if naglowek_potrzebny:
            plik.write('ssid,rssi_dbm,mac,zasieg\n')
        plik.write(f"{ssid},{rssi},{bssid},{zasieg}\n")

# glowna logika


def skanowanie_sieci():
    # inicjowanie interfejsu sieciowego
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    szukana_siec = WIFI_SSID
    print(f"Skanowanie w poszukiwaniu: {szukana_siec}...\n")
    networks = wlan.scan()
    znaleziono = False
    for net in networks:
        ssid = net[0].decode('utf-8')
        if ssid == szukana_siec:
            rssi = net[3]
            bssid = ":".join("%02x" % b for b in net[1])
            znaleziono = True
            bezwzgledna = abs(rssi)
            if bezwzgledna <= 59:
                zasieg = 'BARDZO DOBRY'
            elif bezwzgledna >= 60 and bezwzgledna <= 70:
                zasieg = 'DOBRY'
            elif bezwzgledna >= 71:
                zasieg = 'SŁABY'
            print(
                f"SSID: {ssid} | RSSI: {rssi} dBm | MAC: {bssid} | ZASIĘG: {zasieg}")

            zapisz_do_csv(ssid, rssi, bssid, zasieg)

            if zasieg == 'BARDZO DOBRY':
                start_diody()
                migniecie(3)
            elif zasieg == 'DOBRY':
                start_diody()
                migniecie(5)
            elif zasieg == 'SŁABY':
                start_diody()
                while przycisk.value() == 1:
                    migniecie(2)
                    time.sleep(0.3)
    if not znaleziono:
        print(f"Nie znaleziono w pobliżu sieci '{szukana_siec}'.")


przycisk = Pin(0, Pin.IN, Pin.PULL_UP)

# petla czekajaca na wcisniecie przycisku
while True:
    time.sleep_ms(20)
    if przycisk.value() == 0:
        skanowanie_sieci()
    time.sleep_ms(20)
