import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
import numpy as np

st.set_page_config(page_title="Finans Analiz", layout="wide")
st.title("Küresel Ekonomik Risk ve İstatistik Analizörü")
st.markdown("### Hazırlayan: Sudenaz Başköy")

mapping = {
    "Afganistan (USD/AFN)": "AFN=X",
    "Almanya (EUR/USD)": "EURUSD=X",
    "Amerika Birleşik Devletleri (Dolar Endeksi)": "DX-Y.NYB",
    "Andorra (EUR/USD)": "EURUSD=X",
    "Angola (USD/AOA)": "AOA=X",
    "Antigua ve Barbuda (USD/XCD)": "XCD=X",
    "Arjantin (USD/ARS)": "ARS=X",
    "Arnavutluk (USD/ALL)": "ALL=X",
    "Avustralya (AUD/USD)": "AUDUSD=X",
    "Avusturya (EUR/USD)": "EURUSD=X",
    "Azerbaycan (USD/AZN)": "AZN=X",
    "Bahamalar (USD/BSD)": "BSD=X",
    "Bahreyn (USD/BHD)": "BHD=X",
    "Bangladeş (USD/BDT)": "BDT=X",
    "Barbados (USD/BBD)": "BBD=X",
    "Belçika (EUR/USD)": "EURUSD=X",
    "Belize (USD/BZD)": "BZD=X",
    "Benin (USD/XOF)": "XOF=X",
    "Beyaz Rusya (USD/BYN)": "BYN=X",
    "Birleşik Arap Emirlikleri (USD/AED)": "AED=X",
    "Birleşik Krallık (GBP/USD)": "GBPUSD=X",
    "Bolivya (USD/BOB)": "BOB=X",
    "Bosna-Hersek (USD/BAM)": "BAM=X",
    "Botsvana (USD/BWP)": "BWP=X",
    "Brezilya (USD/BRL)": "BRL=X",
    "Brunei (USD/BND)": "BND=X",
    "Bulgaristan (USD/BGN)": "BGN=X",
    "Burkina Faso (USD/XOF)": "XOF=X",
    "Burundi (USD/BIF)": "BIF=X",
    "Butan (USD/BTN)": "BTN=X",
    "Cezayir (USD/DZD)": "DZD=X",
    "Cibuti (USD/DJF)": "DJF=X",
    "Çad (USD/XAF)": "XAF=X",
    "Çekya (USD/CZK)": "CZK=X",
    "Çin (USD/CNY)": "CNY=X",
    "Danimarka (USD/DKK)": "DKK=X",
    "Doğu Timor (USD/USD)": "DX-Y.NYB",
    "Dominik Cumhuriyeti (USD/DOP)": "DOP=X",
    "Dominika (USD/XCD)": "XCD=X",
    "Ekvador (USD)": "DX-Y.NYB",
    "Ekvator Ginesi (USD/XAF)": "XAF=X",
    "El Salvador (USD)": "DX-Y.NYB",
    "Endonezya (USD/IDR)": "IDR=X",
    "Eritre (USD/ERN)": "ERN=X",
    "Ermenistan (USD/AMD)": "AMD=X",
    "Estonya (EUR/USD)": "EURUSD=X",
    "Esvatini (USD/SZL)": "SZL=X",
    "Etiyopya (USD/ETB)": "ETB=X",
    "Fas (USD/MAD)": "MAD=X",
    "Fiji (USD/FJD)": "FJD=X",
    "Fildişi Sahili (USD/XOF)": "XOF=X",
    "Filipinler (USD/PHP)": "PHP=X",
    "Finlandiya (EUR/USD)": "EURUSD=X",
    "Fransa (EUR/USD)": "EURUSD=X",
    "Gabon (USD/XAF)": "XAF=X",
    "Gambiya (USD/GMD)": "GMD=X",
    "Gana (USD/GHS)": "GHS=X",
    "Gine (USD/GNF)": "GNF=X",
    "Gine-Bissau (USD/XOF)": "XOF=X",
    "Grenada (USD/XCD)": "XCD=X",
    "Guatemala (USD/GTQ)": "GTQ=X",
    "Guyana (USD/GYD)": "GYD=X",
    "Güney Afrika (USD/ZAR)": "ZAR=X",
    "Güney Kore (USD/KRW)": "KRW=X",
    "Güney Sudan (USD/SSP)": "SSP=X",
    "Gürcistan (USD/GEL)": "GEL=X",
    "Haiti (USD/HTG)": "HTG=X",
    "Hırvatistan (EUR/USD)": "EURUSD=X",
    "Hindistan (USD/INR)": "INR=X",
    "Hollanda (EUR/USD)": "EURUSD=X",
    "Honduras (USD/HNL)": "HNL=X",
    "Irak (USD/IQD)": "IQD=X",
    "İran (USD/IRR)": "IRR=X",
    "İrlanda (EUR/USD)": "EURUSD=X",
    "İspanya (EUR/USD)": "EURUSD=X",
    "İsrail (USD/ILS)": "ILS=X",
    "İsveç (USD/SEK)": "SEK=X",
    "İsviçre (USD/CHF)": "CHF=X",
    "İtalya (EUR/USD)": "EURUSD=X",
    "İzlanda (USD/ISK)": "ISK=X",
    "Jamaika (USD/JMD)": "JMD=X",
    "Japonya (USD/JPY)": "JPY=X",
    "Kamboçya (USD/KHR)": "KHR=X",
    "Kamerun (USD/XAF)": "XAF=X",
    "Kanada (USD/CAD)": "CAD=X",
    "Karadağ (EUR/USD)": "EURUSD=X",
    "Katar (USD/QAR)": "QAR=X",
    "Kazakistan (USD/KZT)": "KZT=X",
    "Kenya (USD/KES)": "KES=X",
    "Kıbrıs (EUR/USD)": "EURUSD=X",
    "Kırgızistan (USD/KGS)": "KGS=X",
    "Kolombiya (USD/COP)": "COP=X",
    "Komorlar (USD/KMF)": "KMF=X",
    "Kongo Cumhuriyeti (USD/XAF)": "XAF=X",
    "Kongo DC (USD/CDF)": "CDF=X",
    "Kosta Rika (USD/CRC)": "CRC=X",
    "Kuveyt (USD/KWD)": "KWD=X",
    "Kuzey Kıbrıs Türk Cumhuriyeti (USD/TRY)": "TRY=X",
    "Kuzey Makedonya (USD/MKD)": "MKD=X",
    "Küba (USD/CUP)": "CUP=X",
    "Laos (USD/LAK)": "LAK=X",
    "Lesotho (USD/LSL)": "LSL=X",
    "Letonya (EUR/USD)": "EURUSD=X",
    "Liberya (USD/LRD)": "LRD=X",
    "Libya (USD/LYD)": "LYD=X",
    "Liechtenstein (USD/CHF)": "CHF=X",
    "Litvanya (EUR/USD)": "EURUSD=X",
    "Lübnan (USD/LBP)": "LBP=X",
    "Lüksemburg (EUR/USD)": "EURUSD=X",
    "Macaristan (USD/HUF)": "HUF=X",
    "Madagaskar (USD/MGA)": "MGA=X",
    "Malavi (USD/MWK)": "MWK=X",
    "Maldivler (USD/MVR)": "MVR=X",
    "Malezya (USD/MYR)": "MYR=X",
    "Mali (USD/XOF)": "XOF=X",
    "Malta (EUR/USD)": "EURUSD=X",
    "Mauritius (USD/MUR)": "MUR=X",
    "Meksika (USD/MXN)": "MXN=X",
    "Mısır (USD/EGP)": "EGP=X",
    "Moğolistan (USD/MNT)": "MNT=X",
    "Moldova (USD/MDL)": "MDL=X",
    "Monako (EUR/USD)": "EURUSD=X",
    "Moritanya (USD/MRU)": "MRU=X",
    "Mozambik (USD/MZN)": "MZN=X",
    "Myanmar (USD/MMK)": "MMK=X",
    "Namibya (USD/NAD)": "NAD=X",
    "Nauru (AUD/USD)": "AUDUSD=X",
    "Nepal (USD/NPR)": "NPR=X",
    "Nikaragua (USD/NIO)": "NIO=X",
    "Nijer (USD/XOF)": "XOF=X",
    "Nijerya (USD/NGN)": "NGN=X",
    "Norveç (USD/NOK)": "NOK=X",
    "Orta Afrika Cumhuriyeti (USD/XAF)": "XAF=X",
    "Özbekistan (USD/UZS)": "UZS=X",
    "Pakistan (USD/PKR)": "PKR=X",
    "Palau (USD)": "DX-Y.NYB",
    "Panama (USD/PAB)": "PAB=X",
    "Papua Yeni Gine (USD/PGK)": "PGK=X",
    "Paraguay (USD/PYG)": "PYG=X",
    "Peru (USD/PEN)": "PEN=X",
    "Polonya (USD/PLN)": "PLN=X",
    "Portekiz (EUR/USD)": "EURUSD=X",
    "Romanya (USD/RON)": "RON=X",
    "Ruanda (USD/RWF)": "RWF=X",
    "Rusya (USD/RUB)": "RUB=X",
    "Saint Kitts ve Nevis (USD/XCD)": "XCD=X",
    "Saint Lucia (USD/XCD)": "XCD=X",
    "Saint Vincent ve Grenadinler (USD/XCD)": "XCD=X",
    "Samoa (USD/WST)": "WST=X",
    "San Marino (EUR/USD)": "EURUSD=X",
    "Sao Tome ve Principe (USD/STN)": "STN=X",
    "Senegal (USD/XOF)": "XOF=X",
    "Seyşeller (USD/SCR)": "SCR=X",
    "Sırbistan (USD/RSD)": "RSD=X",
    "Sierra Leone (USD/SLL)": "SLL=X",
    "Singapur (USD/SGD)": "SGD=X",
    "Slovakya (EUR/USD)": "EURUSD=X",
    "Slovenya (EUR/USD)": "EURUSD=X",
    "Solomon Adaları (USD/SBD)": "SBD=X",
    "Somali (USD/SOS)": "SOS=X",
    "Sri Lanka (USD/LKR)": "LKR=X",
    "Sudan (USD/SDG)": "SDG=X",
    "Surinam (USD/SRD)": "SRD=X",
    "Suriye (USD/SYP)": "SYP=X",
    "Suudi Arabistan (USD/SAR)": "SAR=X",
    "Şili (USD/CLP)": "CLP=X",
    "Tacikistan (USD/TJS)": "TJS=X",
    "Tanzanya (USD/TZS)": "TZS=X",
    "Tayland (USD/THB)": "THB=X",
    "Tayvan (USD/TWD)": "TWD=X",
    "Togo (USD/XOF)": "XOF=X",
    "Tonga (USD/TOP)": "TOP=X",
    "Trinidad ve Tobago (USD/TTD)": "TTD=X",
    "Tunus (USD/TND)": "TND=X",
    "Tuvalu (AUD/USD)": "AUDUSD=X",
    "Türkiye (USD/TRY)": "TRY=X",
    "Türkmenistan (USD/TMT)": "TMT=X",
    "Uganda (USD/UGX)": "UGX=X",
    "Ukrayna (USD/UAH)": "UAH=X",
    "Umman (USD/OMR)": "OMR=X",
    "Uruguay (USD/UYU)": "UYU=X",
    "Ürdün (USD/JOD)": "JOD=X",
    "Vanuatu (USD/VUV)": "VUV=X",
    "Vatikan (EUR/USD)": "EURUSD=X",
    "Venezuela (USD/VES)": "VES=X",
    "Vietnam (USD/VND)": "VND=X",
    "Yemen (USD/YER)": "YER=X",
    "Yeni Zelanda (NZD/USD)": "NZDUSD=X",
    "Yeşil Burun Adaları (USD/CVE)": "CVE=X",
    "Yunanistan (EUR/USD)": "EURUSD=X",
    "Zambiya (USD/ZMW)": "ZMW=X",
    "Zimbabve (USD/ZWL)": "ZWL=X"
}

def turkce_siralama(ulke_adi):
    harfler = {
        "Ç": "Czz", "ç": "czz",
        "Ğ": "Gzz", "ğ": "gzz",
        "İ": "Izz", "ı": "hzz",
        "Ö": "Ozz", "ö": "ozz",
        "Ş": "Szz", "ş": "szz",
        "Ü": "Uzz", "ü": "uzz",
    }
    for tr, eng in harfler.items():
        ulke_adi = ulke_adi.replace(tr, eng)
    return ulke_adi.lower()

@st.cache_data(ttl=300)
def veri_cek(sembol, gun):
    df = yf.download(sembol, period=f"{gun}d", interval="1d", progress=False, auto_adjust=False)
    if df is None or df.empty or "Close" not in df:
        return pd.Series(dtype=float)
    seri = df["Close"]
    if isinstance(seri, pd.DataFrame):
        seri = seri.iloc[:, 0]
    seri = pd.to_numeric(seri, errors="coerce").dropna()
    return seri

st.sidebar.header("Analiz Parametreleri")
sirali_ulkeler = sorted(list(mapping.keys()), key=turkce_siralama)
choice = st.sidebar.selectbox("Analiz Edilecek Ülke/Bölge:", sirali_ulkeler)
ticker = mapping[choice]
days = st.sidebar.slider("Geçmiş Veri Aralığı (Gün)", 7, 365, 30)

close_series = veri_cek(ticker, days)

if len(close_series) > 1:
    close = close_series.to_numpy(dtype=float)
    dates = close_series.index

    returns = np.diff(close) / close[:-1] * 100
    vol = float(np.std(returns))

    col1, col2, col3 = st.columns(3)
    col1.metric("Anlık Değer", f"{close[-1]:.4f}")
    col2.metric("İstatistiksel Risk (Volatilite)", f"%{vol:.2f}")
    col3.metric("Trend Yönü", "YÜKSELİŞ" if close[-1] > close[0] else "DÜŞÜŞ")

    st.subheader(f"{choice} Zaman Serisi ve İstatistiksel Dağılım")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=dates, y=close, line=dict(color="cyan", width=3), fill="toself", name="Fiyat"))
    fig.update_layout(template="plotly_dark", height=500, xaxis_title="Tarih", yaxis_title="Değer")
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.info("### Teknik Analiz Raporu")
    st.write(f"Seçilen **{choice}** verileri üzerinde yapılan analiz sonucunda;")
    st.write(f"- Ortalama Fiyat: **{np.mean(close):.4f}**")
    st.write(f"- Maksimum Seviye: **{np.max(close):.4f}**")
    st.write(f"- İstatistiksel Güven Aralığı: **%{vol*2:.2f}** (Piyasa Oynaklığı)")

    st.success("Analiz başarıyla tamamlandı.")
else:
    st.error("Bu ülke için yeterli ve kesintisiz veri çekilemedi. Lütfen listeden başka bir ülke seçin.")
