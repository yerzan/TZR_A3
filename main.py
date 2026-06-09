import numpy as np
import matplotlib.pyplot as plt

# Definicje funkcji przynależności i defuzzyfikacji (wg instrukcji)
def trimf(x, a, b, c):
    return np.maximum(0, np.minimum((x-a)/(b-a+1e-9), (c-x)/(c-b+1e-9)))

def trapmf(x, a, b, c, d):
    return np.maximum(0, np.minimum(np.minimum((x-a)/(b-a+1e-9), 1), (d-x)/(d-c+1e-9)))

def centroid(y, mu):
    if np.sum(mu) == 0: 
        return 0.0
    return np.sum(y * mu) / np.sum(mu)

# Przestrzenie rozwazan
x = np.linspace(0, 150, 500) # os wejsciowa PM2.5 [0, 150]
y = np.linspace(0, 100, 500) # os wyjsciowa Jakosc [0, 100]

# Zbiory lingwistyczne
# Wejscie (stezenie PM2.5)
pm_niskie = trimf(x, 0, 0, 35)
pm_umiarkowane = trimf(x, 15, 45, 75)
pm_wysokie = trapmf(x, 50, 100, 150, 150)

# Wyjscie (Jakosc powietrza)
jakosc_zla = trimf(y, 0, 0, 50)
jakosc_umiarkowana = trimf(y, 25, 50, 75)
jakosc_dobra = trimf(y, 75, 100, 100)

# Wykresy funkcji przynależności
plt.figure(figsize=(10, 8))

# Wykres zmiennej wejściowej
plt.subplot(2, 1, 1)
plt.plot(x, pm_niskie, label='Niskie (0-35)')
plt.plot(x, pm_umiarkowane, label='Umiarkowane (15-75)')
plt.plot(x, pm_wysokie, label='Wysokie (50-150)')
plt.title('Zbiory wejściowe: Stężenie PM2.5 [ug/m^3]')
plt.xlabel('Stężenie PM2.5')
plt.ylabel('Stopień przynależności')
plt.legend()
plt.grid(True)

# Wykres zmiennej wyjściowej
plt.subplot(2, 1, 2)
plt.plot(y, jakosc_zla, label='Zła')
plt.plot(y, jakosc_umiarkowana, label='Umiarkowana')
plt.plot(y, jakosc_dobra, label='Dobra')
plt.title('Zbiory wyjściowe: Ocena jakości powietrza [0-100]')
plt.xlabel('Jakość')
plt.ylabel('Stopień przynależności')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()

# Glowny system wnioskowania rozmytego (FIS)
def ocena_jakosci_powietrza(pm25_val):
    # Krok 1: Fuzzyfikacja
    stopien_niskie = trimf(pm25_val, 0, 0, 35)
    stopien_umiarkowane = trimf(pm25_val, 15, 45, 75)
    stopien_wysokie = trapmf(pm25_val, 50, 100, 150, 150)
    
    # Krok 2: Ewaluacja reguł i aktywacja
    # Reguła 1: IF PM2.5 IS niskie THEN jakość IS dobra
    alpha1 = stopien_niskie
    wyj_reg1 = np.minimum(alpha1, jakosc_dobra)
    
    # Reguła 2: IF PM2.5 IS umiarkowane THEN jakość IS umiarkowana
    alpha2 = stopien_umiarkowane
    wyj_reg2 = np.minimum(alpha2, jakosc_umiarkowana)
    
    # Reguła 3: IF PM2.5 IS wysokie THEN jakość IS zła
    alpha3 = stopien_wysokie
    wyj_reg3 = np.minimum(alpha3, jakosc_zla)
    
    # Krok 3: Agregacja (operator max)
    mu_wyj = np.maximum(wyj_reg1, np.maximum(wyj_reg2, wyj_reg3))
    
    # Krok 4: Defuzzyfikacja (centroid)
    wynik = centroid(y, mu_wyj)
    return wynik

# Obliczenia dla min. 5 wartości
wartosci_testowe = [10, 30, 45, 60, 120]
print("--- Wyniki systemu wnioskowania ---")
for val in wartosci_testowe:
    wynik = ocena_jakosci_powietrza(val)
    print(f'PM2.5 = {val:3.0f} ug/m^3 -> Ocena jakości: {wynik:.2f}/100')