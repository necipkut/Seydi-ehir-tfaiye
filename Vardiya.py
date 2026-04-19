import streamlit as st
import calendar
from datetime import date, timedelta

# Mobil ekran genişliğini zorla
st.set_page_config(page_title="İtfaiye Takvim", layout="wide")

# Kenar boşluklarını sıfırlayan CSS (Mobil uyum için kritik)
st.markdown("""
    <style>
    .reportview-container .main .block-container{ padding: 10px; }
    [data-testid="column"] { width: 14% !important; flex: 1 1 14% !important; min-width: 14% !important; padding: 2px !important; }
    div[data-testid="stVerticalBlock"] > div:has(div[data-testid="column"]) { flex-direction: row !important; display: flex !important; width: 100% !important; }
    </style>
    """, unsafe_allow_html=True)

# --- AYARLAR ---
ref_tarih = date(2026, 4, 19)
ref_v = 3
v_renkler = {1: "#FF4B4B", 2: "#FFFF00", 3: "#1C83E1"}

tatiller = {
    date(2026, 1, 1): "Yılbaşı", date(2026, 3, 19): "Bayram",
    date(2026, 3, 20): "Bayram", date(2026, 3, 21): "Bayram",
    date(2026, 3, 22): "Bayram", date(2026, 4, 23): "23 Nisan",
    date(2026, 5, 1): "1 Mayıs", date(2026, 5, 19): "19 Mayıs",
    date(2026, 5, 26): "Kurban", date(2026, 5, 27): "Kurban",
    date(2026, 5, 28): "Kurban", date(2026, 5, 29): "Kurban",
    date(2026, 5, 30): "Kurban"
}

def v_bul(t):
    return ((ref_v - 1 + (t - ref_tarih).days) % 3) + 1

# --- ARAYÜZ ---
st.title("🚒 Seydişehir İtfaiye")
statue = st.radio("Statü:", ("Memur", "İşçi"), horizontal=True)

# İzin Hesaplama (Daraltılmış)
with st.expander("📅 İzin Hesapla"):
    b_t = st.date_input("Başlangıç", date(2026, 4, 19))
    s_t = st.date_input("Bitiş", date(2026, 4, 25))
    fark = (s_t - b_t).days + 1
    paz = sum(1 for i in range(fark) if (b_t + timedelta(days=i)).weekday() == 6)
    bay = sum(1 for i in range(fark) if (b_t + timedelta(days=i)) in tatiller)
    dus = fark - (paz + bay) if statue == "İşçi" else fark
    st.write(f"**Düşülecek Gün: {dus}**")
    st.write(f"Göreve Dönüş: {(s_t + timedelta(days=1)).strftime('%d.%m.%Y')}")

# TAKVİM ÇİZİMİ
def takvim_ciz(y, a):
    aylar = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
    st.subheader(f"{aylar[a-1]} {y}")
    
    # Gün başlıkları
    cols = st.columns(7)
    gunler = ["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]
    for i in range(7):
        cols[i].markdown(f"<p style='text-align:center;font-size:10px;font-weight:bold;margin:0;'>{gunler[i]}</p>", unsafe_allow_html=True)
    
    cal = calendar.monthcalendar(y, a)
    for hafta in cal:
        cols = st.columns(7)
        for i, gun in enumerate(hafta):
            if gun != 0:
                t = date(y, a, gun)
                v = v_bul(t)
                bg = v_renkler[v]
                tx = "black" if v == 2 else "white"
                br = "2px solid black" if t in tatiller else "1px solid #ddd"
                
                cols[i].markdown(f"""
                    <div style="background:{bg}; color:{tx}; border:{br}; border-radius:3px; 
                    text-align:center; padding:2px 0; margin-bottom:4px; font-size:11px; line-height:1.2;">
                    {gun}<br><b>V{v}</b>
                    </div>""", unsafe_allow_html=True)

# Nisan ve Mayıs
takvim_ciz(2026, 4)
takvim_ciz(2026, 5)
