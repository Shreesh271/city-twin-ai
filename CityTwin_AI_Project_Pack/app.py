import streamlit as st
import pandas as pd
import numpy as np
import pydeck as pdk
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score

st.set_page_config(page_title="CityTwin AI", page_icon="🌆", layout="wide")
st.title("🌆 CityTwin AI")
st.subheader("Predictive Urban Digital Twin for What-If Simulation and Smart City Decision Support")
st.caption("Academic prototype using synthetic demonstration data; not for operational or emergency decisions.")

ZONES = pd.DataFrame([
 {"zone":"Shivajinagar","lat":18.5308,"lon":73.8475,"traffic":68,"aqi":112,"elevation":560,"drainage":.72,"energy":64},
 {"zone":"Hinjawadi","lat":18.5913,"lon":73.7389,"traffic":74,"aqi":128,"elevation":590,"drainage":.68,"energy":82},
 {"zone":"Kothrud","lat":18.5074,"lon":73.8077,"traffic":55,"aqi":96,"elevation":575,"drainage":.78,"energy":58},
 {"zone":"Hadapsar","lat":18.5089,"lon":73.9260,"traffic":71,"aqi":121,"elevation":545,"drainage":.55,"energy":76},
 {"zone":"Swargate","lat":18.5018,"lon":73.8636,"traffic":79,"aqi":135,"elevation":552,"drainage":.49,"energy":71},
 {"zone":"Baner","lat":18.5590,"lon":73.7868,"traffic":48,"aqi":91,"elevation":610,"drainage":.81,"energy":62},
])

@st.cache_resource
def build_models():
    rng=np.random.default_rng(42); n=1200
    hour=rng.integers(0,24,n); traffic=rng.uniform(10,100,n); rain=rng.uniform(0,180,n)
    temp=rng.uniform(15,45,n); elev=rng.uniform(520,630,n); drainage=rng.uniform(.2,1,n); event=rng.uniform(0,1,n)
    rush=np.where(((hour>=7)&(hour<=10))|((hour>=16)&(hour<=20)),14,0)
    X=pd.DataFrame({"hour":hour,"traffic_input":traffic,"rainfall_mm":rain,"temperature_c":temp,
                    "elevation_m":elev,"drainage_score":drainage,"event_factor":event})
    ys={
      "traffic":np.clip(.68*traffic+rush+18*event-.06*rain+rng.normal(0,5,n),0,100),
      "aqi":np.clip(38+.72*traffic+.7*(temp-20)-.12*rain+10*event+rng.normal(0,8,n),0,300),
      "flood":np.clip(.55*rain+45*(1-drainage)+.08*(600-elev)+rng.normal(0,6,n),0,100),
      "energy":np.clip(25+.58*traffic+1.1*(temp-20)+16*event+rng.normal(0,6,n),0,150)}
    models={}; metrics={}
    for key,y in ys.items():
        a,b,c,d=train_test_split(X,y,test_size=.2,random_state=42)
        m=RandomForestRegressor(n_estimators=80,max_depth=10,random_state=42,n_jobs=-1).fit(a,c)
        metrics[key]={"MAE":mean_absolute_error(d,m.predict(b)),"R2":r2_score(d,m.predict(b))}
        models[key]=m
    return models,metrics

models,metrics=build_models()
with st.sidebar:
    st.header("Scenario controls")
    zone_name=st.selectbox("Urban zone",ZONES.zone.tolist())
    scenario=st.selectbox("Scenario",["Baseline","Road closure","Major public event","Heavy rainfall"])
    added=st.slider("Additional traffic demand (%)",0,80,0,5)
    rain=st.slider("Rainfall over scenario window (mm)",0,180,20,5)
    temp=st.slider("Temperature (°C)",15,45,30)
    event=st.slider("Event intensity (%)",0,100,0,5)/100
    closure=st.slider("Road capacity removed (%)",0,70,0,5) if scenario=="Road closure" else 0
if scenario=="Major public event": event=max(event,.65); added=max(added,25)
if scenario=="Heavy rainfall": rain=max(rain,100)
z=ZONES[ZONES.zone==zone_name].iloc[0]
traffic=float(np.clip(z.traffic*(1+added/100)+closure*.55,0,100))
def row(t,r,tc,e,d,ev):
    return pd.DataFrame([{"hour":18,"traffic_input":t,"rainfall_mm":r,"temperature_c":tc,
                          "elevation_m":e,"drainage_score":d,"event_factor":ev}])
base=row(z.traffic,20,30,z.elevation,z.drainage,.1)
case=row(traffic,rain,temp,z.elevation,z.drainage,event)
basepred={k:float(m.predict(base)[0]) for k,m in models.items()}
pred={k:float(m.predict(case)[0]) for k,m in models.items()}
ranges={"traffic":(0,100),"aqi":(0,300),"flood":(0,100),"energy":(0,150)}
for k,(lo,hi) in ranges.items():
    basepred[k]=float(np.clip(basepred[k],lo,hi)); pred[k]=float(np.clip(pred[k],lo,hi))
st.markdown(f"### {zone_name} · {scenario}")
cols=st.columns(4)
for col,(label,key,suffix) in zip(cols,[("Traffic index","traffic","/100"),("AQI estimate","aqi",""),("Flood risk index","flood","/100"),("Energy demand index","energy","")]):
    col.metric(label,f"{pred[key]:.1f}{suffix}",delta=f"{pred[key]-basepred[key]:+.1f} vs baseline")
left,right=st.columns([1.1,1])
with left:
    mp=ZONES.copy(); mp["value"]=mp.traffic; mp.loc[mp.zone==zone_name,"value"]=pred["traffic"]
    mp["radius"]=250+mp.value*9
    mp["red"]=(80+mp.value*1.7).clip(0,255).astype(int); mp["green"]=(210-mp.value*1.7).clip(0,255).astype(int)
    layer=pdk.Layer("ScatterplotLayer",data=mp,get_position="[lon, lat]",get_radius="radius",
                    get_fill_color="[red, green, 70, 170]",pickable=True)
    st.pydeck_chart(pdk.Deck(layers=[layer],initial_view_state=pdk.ViewState(latitude=18.53,longitude=73.84,zoom=10.2),
                             tooltip={"text":"{zone}\\nTraffic index: {value}"}))
    st.caption("Illustrative zone markers, not a surveyed road-level map.")
with right:
    comp=pd.DataFrame({"Baseline":[basepred[k] for k in ranges],"Scenario":[pred[k] for k in ranges]},index=["Traffic","AQI","Flood risk","Energy demand"])
    st.bar_chart(comp); st.dataframe(comp.round(2),use_container_width=True)
st.markdown("### Scenario interpretation")
for k,label in [("traffic","traffic index"),("aqi","AQI estimate"),("flood","flood-risk index"),("energy","energy-demand index")]:
    st.write(f"- Estimated {label}: {pred[k]-basepred[k]:+.1f} points versus baseline.")
st.info("The models are trained on synthetic data generated for this prototype. These outputs demonstrate the software workflow, not validated real-world predictions. Replace the synthetic data with documented local datasets before making real-world claims.")
with st.expander("Synthetic hold-out model metrics"):
    st.write("These metrics describe synthetic data only.")
    st.dataframe(pd.DataFrame(metrics).T.round(3))
