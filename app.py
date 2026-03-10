import streamlit as st

st.title("Fahrtkosten-Rechner")

# 1️⃣ Wer bin ich?
alle_personen = ["Saskia", "Gianluca", "Simon"]
person = st.selectbox("Wer bin ich?", alle_personen)

# Liste der übrigen Personen für Mitfahrer
andere_personen = [p for p in alle_personen if p != person]

# 2️⃣ Dieselpreis (Schieberegler 1,60 - 2,30 in 0,05)
dieselpreis = st.slider(
    "Dieselpreis €/L",
    min_value=1.60,
    max_value=2.30,
    step=0.05,
    value=1.70
)

# 3️⃣ Dieselverbrauch (6,0 - 6,5 L/100 km in 0,1)
verbrauch = st.slider(
    "Verbrauch L/100 km",
    min_value=6.0,
    max_value=6.5,
    step=0.1,
    value=6.3
)

# 4️⃣ Fahrtart
fahrtart = st.radio(
   "Fahrten auswählen",
    ["Hinfahrt", "Rückfahrt", "Hin- und Rückfahrt"]
)

# 5️⃣ Details Hin- und Rückfahrt
mitfahrer_hin = []
mitfahrer_rueck = []

if fahrtart in ["Hinfahrt", "Hin- und Rückfahrt"]:
    st.subheader("Hinweg")
    mitfahrer_hin = st.multiselect(
        "Mitfahrer Hinweg (andere Personen auswählen)",
        options=andere_personen
    )

if fahrtart in ["Rückfahrt", "Hin- und Rückfahrt"]:
    st.subheader("Rückweg")
    mitfahrer_rueck = st.multiselect(
        "Mitfahrer Rückweg (andere Personen auswählen)",
        options=andere_personen
    )





# 6️⃣ Berechnung der Fahrkosten

# Beispielstrecken in km
strecke_MS_B = 25
strecke_B_Ahaus = 29
gesamtdistanz = strecke_MS_B + strecke_B_Ahaus  # 54 km

# Kosten pro Strecke
kosten_pro_km = dieselpreis * (verbrauch / 100)

kosten_MS_Ahaus = (strecke_MS_B + strecke_B_Ahaus) * kosten_pro_km
kosten_MS_B = strecke_MS_B * kosten_pro_km
kosten_B_Ahaus = strecke_B_Ahaus * kosten_pro_km

#st.write("KostenMS_Ahaus:" + str(round(kosten_MS_Ahaus, 2)))
#st.write("KostenMS_B:" + str(round(kosten_MS_B, 2)))
#st.write("KostenB_Ahaus:" + str(round(kosten_B_Ahaus, 2)))
#st.write("Name: " + person)
#st.write("Mitfahrer hin :" + str(mitfahrer_hin))
#st.write("Mitfahrer rueck :" + str(mitfahrer_rueck))

Kosten_Saskia_hin = 0
Kosten_Saskia_rueck = 0
Kosten_Saskia_insgesamt = 0

Kosten_Gianluca_hin = 0
Kosten_Gianluca_rueck = 0 
Kosten_Gianluca_insgesamt = 0

Kosten_Simon_hin = 0
Kosten_Simon_rueck = 0
Kosten_Simon_insgesamt = 0


# Berechnung pro Fahrt

gesamt_kosten = {"Anna":0, "Bernd":0, "Casper":0}

# --- Berechnung Hinweg ---
if person == "Saskia" and (fahrtart == "Hinfahrt" or fahrtart == "Hin- und Rückfahrt"):
    if len(mitfahrer_hin) == 0:
        Kosten_Saskia_hin = kosten_B_Ahaus
    elif mitfahrer_hin == ["Gianluca"]:
        Kosten_Saskia_hin = kosten_B_Ahaus/2
        Kosten_Gianluca_hin = kosten_MS_B + kosten_B_Ahaus/2
    elif mitfahrer_hin == ["Simon"]:
        Kosten_Saskia_hin = kosten_B_Ahaus/2
        Kosten_Simon_hin = kosten_MS_B + kosten_B_Ahaus/2
    elif set(mitfahrer_hin) == {"Gianluca", "Simon"}:
        Kosten_Saskia_hin = kosten_B_Ahaus/3
        Kosten_Gianluca_hin = kosten_MS_B/2 + kosten_B_Ahaus/3
        Kosten_Simon_hin = kosten_MS_B/2 + kosten_B_Ahaus/3     
    

if person == "Gianluca" and (fahrtart == "Hinfahrt" or fahrtart == "Hin- und Rückfahrt"):
    if len(mitfahrer_hin) == 0:
        Kosten_Gianluca_hin = kosten_MS_Ahaus
    elif mitfahrer_hin == ["Saskia"]:
        Kosten_Saskia_hin = kosten_B_Ahaus/2
        Kosten_Gianluca_hin = kosten_MS_B + kosten_B_Ahaus/2
    elif mitfahrer_hin == ["Simon"]:
        Kosten_Gianluca_hin = kosten_MS_Ahaus/2
        Kosten_Simon_hin = kosten_MS_Ahaus/2
    elif set(mitfahrer_hin) == {"Saskia", "Simon"}:
        Kosten_Saskia_hin = kosten_B_Ahaus/3
        Kosten_Gianluca_hin = kosten_MS_B/2 + kosten_B_Ahaus/3
        Kosten_Simon_hin = kosten_MS_B/2 + kosten_B_Ahaus/3


if person == "Simon" and (fahrtart == "Hinfahrt" or fahrtart == "Hin- und Rückfahrt"):
    if len(mitfahrer_hin) == 0:
        Kosten_Simon_hin = kosten_MS_Ahaus
    elif mitfahrer_hin == ["Saskia"]:
        Kosten_Saskia_hin = kosten_B_Ahaus/2
        Kosten_Simon_hin = kosten_MS_B + kosten_B_Ahaus/2
    elif mitfahrer_hin == ["Simon"]:
        Kosten_Gianluca_hin = kosten_MS_Ahaus/2
        Kosten_Simon_hin = kosten_MS_Ahaus/2
    elif set(mitfahrer_hin) == {"Saskia", "Gianluca"}:
        Kosten_Saskia_hin = kosten_B_Ahaus/3
        Kosten_Gianluca_hin = kosten_MS_B/2 + kosten_B_Ahaus/3
        Kosten_Simon_hin = kosten_MS_B/2 + kosten_B_Ahaus/3



# --- Berechnung Rückweg ---
if person == "Saskia" and (fahrtart == "Rückfahrt" or fahrtart == "Hin- und Rückfahrt"):
    if len(mitfahrer_rueck) == 0:
        Kosten_Saskia_rueck = kosten_B_Ahaus
    elif mitfahrer_rueck == ["Gianluca"]:
        Kosten_Saskia_rueck = kosten_B_Ahaus/2
        Kosten_Gianluca_rueck = kosten_MS_B + kosten_B_Ahaus/2
    elif mitfahrer_rueck == ["Simon"]:
        Kosten_Saskia_rueck = kosten_B_Ahaus/2
        Kosten_Simon_rueck = kosten_MS_B + kosten_B_Ahaus/2
    elif set(mitfahrer_rueck) == {"Gianluca", "Simon"}:
        Kosten_Saskia_rueck = kosten_B_Ahaus/3
        Kosten_Gianluca_rueck = kosten_MS_B/2 + kosten_B_Ahaus/3
        Kosten_Simon_rueck = kosten_MS_B/2 + kosten_B_Ahaus/3     
    

if person == "Gianluca" and (fahrtart == "Rückfahrt" or fahrtart == "Hin- und Rückfahrt"):
    if len(mitfahrer_rueck) == 0:
        Kosten_Gianluca_rueck = kosten_MS_Ahaus
    elif mitfahrer_rueck == ["Saskia"]:
        Kosten_Saskia_rueck = kosten_B_Ahaus/2
        Kosten_Gianluca_rueck = kosten_MS_B + kosten_B_Ahaus/2
    elif mitfahrer_rueck == ["Simon"]:
        Kosten_Gianluca_rueck = kosten_MS_Ahaus/2
        Kosten_Simon_rueck = kosten_MS_Ahaus/2
    elif set(mitfahrer_rueck) == {"Saskia", "Simon"}:
        Kosten_Saskia_rueck = kosten_B_Ahaus/3
        Kosten_Gianluca_rueck = kosten_MS_B/2 + kosten_B_Ahaus/3
        Kosten_Simon_rueck = kosten_MS_B/2 + kosten_B_Ahaus/3


if person == "Simon" and (fahrtart == "Rückfahrt" or fahrtart == "Hin- und Rückfahrt"):
    if len(mitfahrer_rueck) == 0:
        Kosten_Simon_rueck = kosten_MS_Ahaus
    elif mitfahrer_rueck == ["Saskia"]:
        Kosten_Saskia_rueck = kosten_B_Ahaus/2
        Kosten_Simon_rueck = kosten_MS_B + kosten_B_Ahaus/2
    elif mitfahrer_rueck == ["Simon"]:
        Kosten_Gianluca_rueck = kosten_MS_Ahaus/2
        Kosten_Simon_rueck = kosten_MS_Ahaus/2
    elif set(mitfahrer_rueck) == {"Saskia", "Gianluca"}:
        Kosten_Saskia_rueck = kosten_B_Ahaus/3
        Kosten_Gianluca_rueck = kosten_MS_B/2 + kosten_B_Ahaus/3
        Kosten_Simon_rueck = kosten_MS_B/2 + kosten_B_Ahaus/3






Kosten_Saskia_insgesamt = Kosten_Saskia_hin + Kosten_Saskia_rueck
Kosten_Gianluca_insgesamt = Kosten_Gianluca_hin + Kosten_Gianluca_rueck
Kosten_Simon_insgesamt = Kosten_Simon_hin + Kosten_Simon_rueck



#st.write(f"Kosten_Saskia_hin: {Kosten_Saskia_hin:.2f} €")
#st.write(f"Kosten_Gianluca_hin: {Kosten_Gianluca_hin:.2f} €")
#st.write(f"Kosten_Simon_hin: {Kosten_Simon_hin:.2f} €")

#st.write(f"Kosten_Saskia_rueck: {Kosten_Saskia_rueck:.2f} €")
#st.write(f"Kosten_Gianluca_rueck: {Kosten_Gianluca_rueck:.2f} €")
#st.write(f"Kosten_Simon_rueck: {Kosten_Simon_rueck:.2f} €")

#st.write(f"Kosten_Saskia_insgesamt: {Kosten_Saskia_insgesamt:.2f} €")
#st.write(f"Kosten_Gianluca_insgesamt: {Kosten_Gianluca_insgesamt:.2f} €")
#st.write(f"Kosten_Simon_insgesamt: {Kosten_Simon_insgesamt:.2f} €")

if person == "Saskia":
    st.header(f"Kosten Saskia: {Kosten_Saskia_insgesamt:.2f} €")
    st.write(f"Kosten Gianluca: {Kosten_Gianluca_insgesamt:.2f} €")
    st.write(f"Kosten Simon: {Kosten_Simon_insgesamt:.2f} €")

if person == "Gianluca":
    st.header(f"Kosten Gianluca: {Kosten_Gianluca_insgesamt:.2f} €")  
    st.write(f"Kosten Saskia: {Kosten_Saskia_insgesamt:.2f} €")
    st.write(f"Kosten Simon: {Kosten_Simon_insgesamt:.2f} €")

if person == "Simon":
    st.header(f"Kosten Simon: {Kosten_Simon_insgesamt:.2f} €")
    st.write(f"Kosten Saskia: {Kosten_Saskia_insgesamt:.2f} €")

    st.write(f"Kosten Gianluca: {Kosten_Gianluca_insgesamt:.2f} €")
