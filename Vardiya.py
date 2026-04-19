import streamlit as st
import calendar
from datetime import date, timedelta

# Modern Web Tasarımı
st.set_page_config(page_title="Seydişehir İtfaiye", layout="centered")

# --- HESAPLAMA AYARLARI ---
ref_tarih = date(2026, 4, 19)
ref_v = 3
v_renkler = {1: "#FF4B4B", 2: "#FFFF00", 3: "#1C83E1"}

tatiller = {
    date(2026, 1, 1): "Yılbaşı", date(2026, 3, 19): "Ramazan Bayramı Arefesi",
    date(2026, 3, 20): "Ramazan Bayramı 1. Gün", date(2026, 3, 21): "Ramazan Bayramı 2. Gün",
    date(2026, 3, 22): "Ramazan Bayramı 3. Gün", date(2026, 4, 23): "23 Nisan Ulusal Egemenlik",
    date(2026, 5, 1): "1 Mayıs Emek ve Dayanışma", date(2026, 5, 19): "19 Mayıs Atatürk'ü Anma",
    date(2026, 5, 26): "Kurban Bayramı Arefesi", date(2026, 5, 27): "Kurban Bayramı 1. Gün",
    date(2026, 5, 28): "Kurban Bayramı 2. Gün", date(2026, 5, 29): "Kurban Bayramı 3. Gün",
    date(2026, 5, 30): "Kurban Bayramı 4. Gün", date(2026, 7, 15): "15 Temmuz Demokrasi Günü",
    date(2026, 8, 30): "30 Ağustos Zafer Bayramı", date(2026, 10, 28): "Cumhuriyet Bayramı Arefesi",
    date(2026, 10, 29): "29 Ekim Cumhuriyet Bayramı"
}

def v_bul(t):
    delta = (t - ref_tarih).days
    return ((ref_v - 1 + delta) % 3) + 1

# --- WEB ARAYÜZÜ ---
st.title("🚒 Seydişehir İtfaiye Paneli")
statue = st.radio("Statü Seçin:", ("Memur", "İşçi"), horizontal=True)

# İzin Hesaplama
with st.expander("📅 İzin Hesaplama Raporu", expanded=True):
    c1, c2 = st.columns(2)
    b_t = c1.date_input("İzin Başlangıç", date(2026, 4, 19))
    s_t = c2.date_input("İzin Bitiş", date(2026, 4, 25))
    
    if b_t <= s_t:
        fark = (s_t - b_t).days + 1
        paz = 0
        t_list = []
        g = b_t
        while g <= s_t:
            if g.weekday() == 6: paz += 1
            if g in tatiller: t_list.append(f"{g.strftime('%d.%m')}: {tatiller[g]}")
            g += timedelta(days=1)
        
        dus = fark - (paz + len(t_list)) if statue == "İşçi" else fark
        st.info(f"Göreve Dönüş (İşbaşı): {(s_t + timedelta(days=1)).strftime('%d.%m.%Y')}")
        st.success(f"**İZİNDEN DÜŞÜLECEK GÜN: {dus}**")
        if t_list:
            st.warning("Bayramlar:\n" + "\n".join(t_list))

# Takvim Çizimi
def ciz(y, a):
    aylar = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
    st.markdown(f"### {aylar[a-1]} {y}")
    cols = st.columns(7)
    for i, gun_adi in enumerate(["Pt","Sa","Ça","Pe","Cu","Ct","Pz"]):
        cols[i].markdown(f"<center><b>{gun_adi}</b></center>", unsafe_allow_html=True)
    
    cal = calendar.monthcalendar(y, a)
    for hafta in cal:
        cols = st.columns(7)
        for i, gun in enumerate(hafta):
            if gun != 0:
                t = date(y, a, gun)
                v = v_bul(t)
                border = "2px solid black" if t in tatiller else "1px solid #eee"
                cols[i].markdown(f"""
                <div style="background:{v_renkler[v]}; color:{'black' if v==2 else 'white'}; 
                border:{border}; border-radius:5px; text-align:center; padding:5px; font-size:12px;">
                {gun}<br><b>V{v}</b>
                </div>""", unsafe_allow_html=True)

ciz(2026, 4)
st.write("---")
ciz(2026, 5)

