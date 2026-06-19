import matplotlib.pyplot as plt
import yfinance as yf

# Apple (AAPL) şirketinin son 1 aylık borsa verilerini çekiyoruz
hisse = yf.Ticker("AAPL")
veri = hisse.history(period="1mo")

# Kapanış fiyatlarının grafiğini çiziyoruz
plt.figure(figsize=(10, 5))
plt.plot(veri.index, veri["Close"], label="Apple Kapanış Fiyatı", color="green")
plt.title("Apple (AAPL) Son 1 Aylık Hisse Fiyat Değişimi")
plt.xlabel("Tarih")
plt.ylabel("Fiyat ($)")
plt.legend()
plt.grid(True)

# Grafiği ekranda gösteriyoruz
plt.show()