"""
FurniSense — End-to-End Case Study Demo
Tek dosyada çalışır. Gerekli: pip install streamlit plotly pandas
Çalıştır: streamlit run furnisense_demo.py
"""

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time

# ─────────────────────────────────────────────
# SAYFA AYARLARI
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="FurniSense",
    page_icon="🛋️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# MOCK VERİ
# ─────────────────────────────────────────────

AUDIENCE_SCORES = pd.DataFrame({
    "state": ["NJ", "CT", "MA", "NY", "CA", "TX", "FL", "WA", "CO", "VA",
               "GA", "NC", "OH", "PA", "IL", "AZ", "OR", "MN", "MD", "UT"],
    "state_name": ["New Jersey", "Connecticut", "Massachusetts", "New York",
                    "California", "Texas", "Florida", "Washington", "Colorado",
                    "Virginia", "Georgia", "North Carolina", "Ohio",
                    "Pennsylvania", "Illinois", "Arizona", "Oregon",
                    "Minnesota", "Maryland", "Utah"],
    "audience_score": [91, 88, 86, 83, 79, 72, 70, 85, 82, 78,
                        65, 63, 61, 74, 69, 66, 80, 76, 84, 77],
    "median_income": [89703, 83771, 84385, 72108, 78672, 64034, 59227,
                       82400, 77127, 80963, 61224, 57341, 58116, 63627,
                       69187, 62055, 67058, 73382, 86738, 74197],
    "owner_occ_rate": [0.64, 0.66, 0.62, 0.55, 0.55, 0.62, 0.66,
                        0.63, 0.65, 0.67, 0.63, 0.65, 0.67, 0.69,
                        0.66, 0.64, 0.62, 0.71, 0.67, 0.70],
    "wfh_rate": [0.18, 0.20, 0.22, 0.19, 0.24, 0.16, 0.14,
                  0.26, 0.25, 0.21, 0.15, 0.14, 0.12, 0.15,
                  0.17, 0.15, 0.22, 0.19, 0.22, 0.21],
})

AMAZON_CAMPAIGNS = [
    {"id": "C001", "name": "Shadesu – Standing Desk [Exact]",
     "spend": 4820, "revenue": 11200, "acos": 0.431, "target_acos": 0.25,
     "bid": 1.45, "impressions": 142000, "clicks": 890, "budget_util": 0.94,
     "trend": "declining"},
    {"id": "C002", "name": "Shadesu – Monitor Arm [Broad]",
     "spend": 1240, "revenue": 6800, "acos": 0.182, "target_acos": 0.25,
     "bid": 0.78, "impressions": 98000, "clicks": 610, "budget_util": 0.91,
     "trend": "stable"},
    {"id": "C003", "name": "Shadesu – Ergonomic Chair [Phrase]",
     "spend": 3100, "revenue": 7900, "acos": 0.392, "target_acos": 0.25,
     "bid": 1.12, "impressions": 76000, "clicks": 430, "budget_util": 0.72,
     "trend": "declining"},
    {"id": "C004", "name": "Shadesu – Cable Management [Auto]",
     "spend": 560, "revenue": 3200, "acos": 0.175, "target_acos": 0.25,
     "bid": 0.42, "impressions": 34000, "clicks": 210, "budget_util": 0.88,
     "trend": "growing"},
    {"id": "C005", "name": "Shadesu – Laptop Stand [Exact]",
     "spend": 890, "revenue": 1100, "acos": 0.809, "target_acos": 0.25,
     "bid": 0.95, "impressions": 12000, "clicks": 140, "budget_util": 0.45,
     "trend": "declining"},
]

GOOGLE_CAMPAIGNS = [
    {"id": "G001", "name": "Anora – Living Room PMax",
     "spend": 8200, "revenue": 26800, "roas": 3.27, "target_roas": 4.5,
     "bid": None, "impressions": 312000, "clicks": 1840, "budget_util": 0.96,
     "trend": "stable"},
    {"id": "G002", "name": "Anora – Bedroom Furniture PMax",
     "spend": 3400, "revenue": 19200, "roas": 5.65, "target_roas": 4.5,
     "bid": None, "impressions": 128000, "clicks": 720, "budget_util": 0.93,
     "trend": "growing"},
    {"id": "G003", "name": "Anora – Home Office [Search]",
     "spend": 2100, "revenue": 11400, "roas": 5.43, "target_roas": 4.5,
     "bid": 2.10, "impressions": 87000, "clicks": 540, "budget_util": 0.89,
     "trend": "growing"},
    {"id": "G004", "name": "Anora – Outdoor Furniture [Search]",
     "spend": 1900, "revenue": 4200, "roas": 2.21, "target_roas": 4.5,
     "bid": 1.85, "impressions": 54000, "clicks": 290, "budget_util": 0.61,
     "trend": "declining"},
]

MIDMOD_CAMPAIGNS = [
    {"id": "M001", "name": "Mid & Mod – Sofas [Exact]",
     "spend": 3200, "revenue": 14800, "acos": 0.216, "target_acos": 0.25,
     "bid": 1.30, "impressions": 118000, "clicks": 760, "budget_util": 0.97,
     "trend": "growing"},
    {"id": "M002", "name": "Mid & Mod – Dining Tables [Broad]",
     "spend": 1850, "revenue": 4200, "acos": 0.440, "target_acos": 0.25,
     "bid": 0.88, "impressions": 64000, "clicks": 380, "budget_util": 0.82,
     "trend": "declining"},
    {"id": "M003", "name": "Mid & Mod – Accent Chairs [Phrase]",
     "spend": 2400, "revenue": 11600, "acos": 0.207, "target_acos": 0.25,
     "bid": 1.05, "impressions": 93000, "clicks": 590, "budget_util": 0.91,
     "trend": "stable"},
    {"id": "M004", "name": "Mid & Mod – Bedroom [Auto]",
     "spend": 980, "revenue": 5400, "acos": 0.181, "target_acos": 0.25,
     "bid": 0.52, "impressions": 41000, "clicks": 270, "budget_util": 0.88,
     "trend": "growing"},
    {"id": "M005", "name": "Mid & Mod – Lighting [Exact]",
     "spend": 620, "revenue": 740, "acos": 0.838, "target_acos": 0.25,
     "bid": 0.72, "impressions": 9800, "clicks": 110, "budget_util": 0.38,
     "trend": "declining"},
]

def compute_recommendations(campaigns: list, platform: str) -> list:
    recs = []
    for c in campaigns:
        if platform == "amazon":
            acos = c["acos"]
            target = c["target_acos"]
            if acos > target * 1.20:
                if c["impressions"] < 15000:
                    action = "⚠️ Duraklat"
                    change = -100
                    new_val = 0
                    rationale = f"ACOS %{acos*100:.1f} — hedefin çok üzerinde, yetersiz trafik. Kampanya duraklatılmalı."
                    confidence = 0.88
                    color = "red"
                else:
                    pct = -0.12 if acos > target * 1.5 else -0.08
                    action = "⬇️ Teklif Düşür"
                    change = pct * 100
                    new_val = round(c["bid"] * (1 + pct), 2)
                    rationale = f"ACOS %{acos*100:.1f} — hedefin (%{target*100:.0f}) üzerinde. Teklif azaltılmalı."
                    confidence = 0.85
                    color = "orange"
            elif acos < target * 0.80:
                if c["budget_util"] > 0.88:
                    action = "💰 Bütçe Artır"
                    change = 20
                    new_val = round(c["spend"] / 30 * 1.20, 0)
                    rationale = f"ACOS %{acos*100:.1f} — hedef altında ve bütçe tükeniyor. Bütçe artışı fırsatı."
                    confidence = 0.91
                    color = "green"
                else:
                    pct = 0.08
                    action = "⬆️ Teklif Artır"
                    change = pct * 100
                    new_val = round(c["bid"] * (1 + pct), 2)
                    rationale = f"ACOS %{acos*100:.1f} — verimli çalışıyor. Daha fazla trafik çekilebilir."
                    confidence = 0.76
                    color = "green"
            else:
                action = "✅ Aksiyon Yok"
                change = 0
                new_val = c["bid"]
                rationale = f"ACOS %{acos*100:.1f} — hedef aralığında."
                confidence = 0.95
                color = "gray"

            recs.append({
                "id": c["id"],
                "name": c["name"],
                "action": action,
                "metric_label": "ACOS",
                "current_metric": f"%{acos*100:.1f}",
                "target_metric": f"%{target*100:.0f}",
                "current_val": c["bid"] if c["bid"] else "–",
                "new_val": new_val,
                "change": change,
                "rationale": rationale,
                "confidence": confidence,
                "color": color,
                "status": "pending",
            })
        else:
            roas = c["roas"]
            target = c["target_roas"]
            if roas < target * 0.80:
                if c["budget_util"] < 0.70:
                    action = "⬇️ Teklif Düşür"
                    change = -10
                    new_val = round(c.get("bid", 0) * 0.90, 2) if c.get("bid") else "–"
                    rationale = f"ROAS {roas:.2f}x — hedefin altında, bütçe kullanımı da düşük. Teklif azalt."
                    confidence = 0.80
                    color = "orange"
                else:
                    action = "🎯 Hedef Kitle Daralt"
                    change = 0
                    new_val = "–"
                    rationale = f"ROAS {roas:.2f}x — hedefin altında. Kitle segmentasyonu gözden geçirilmeli."
                    confidence = 0.72
                    color = "orange"
            elif roas > target * 1.10:
                if c["budget_util"] > 0.88:
                    action = "💰 Bütçe Artır"
                    change = 25
                    new_val = round(c["spend"] / 30 * 1.25, 0)
                    rationale = f"ROAS {roas:.2f}x — hedefin üzerinde, bütçe tükeniyor. Büyüme fırsatı."
                    confidence = 0.93
                    color = "green"
                else:
                    action = "✅ Aksiyon Yok"
                    change = 0
                    new_val = "–"
                    rationale = f"ROAS {roas:.2f}x — hedefin üzerinde, kapasite mevcut."
                    confidence = 0.95
                    color = "gray"
            else:
                action = "✅ Aksiyon Yok"
                change = 0
                new_val = "–"
                rationale = f"ROAS {roas:.2f}x — hedef aralığında."
                confidence = 0.95
                color = "gray"

            recs.append({
                "id": c["id"],
                "name": c["name"],
                "action": action,
                "metric_label": "ROAS",
                "current_metric": f"{roas:.2f}x",
                "target_metric": f"{target:.1f}x",
                "current_val": c.get("bid", "Auto"),
                "new_val": new_val,
                "change": change,
                "rationale": rationale,
                "confidence": confidence,
                "color": color,
                "status": "pending",
            })
    return recs

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "rec_status" not in st.session_state:
    st.session_state.rec_status = {}
if "brief_generated" not in st.session_state:
    st.session_state.brief_generated = False
if "active_page" not in st.session_state:
    st.session_state.active_page = "overview"

# ─────────────────────────────────────────────
# SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.image("https://via.placeholder.com/200x60/1a1a2e/white?text=🛋️+FurniSense",
             use_column_width=True)
    st.markdown("---")

    account = st.selectbox(
        "Hesap",
        ["Shadesu (Amazon US)", "Anora Furniture (Google/Meta)", "Mid & Mod (Amazon US)"],
        label_visibility="collapsed"
    )

    st.markdown("---")

    pages = {
        "overview": "📊  Genel Bakış",
        "audience": "🗺️  Kitle Skoru Haritası",
        "recommendations": "💡  Teklif Önerileri",
        "brief": "📝  Haftalık AI Brief",
    }

    for key, label in pages.items():
        if st.button(label, use_container_width=True,
                      type="primary" if st.session_state.active_page == key else "secondary"):
            st.session_state.active_page = key
            st.rerun()

    st.markdown("---")
    st.caption(f"📅 Hafta: {(datetime.now() - timedelta(days=7)).strftime('%d %b')} – {datetime.now().strftime('%d %b %Y')}")
    st.caption("🔄 Son güncelleme: Bugün 07:00")

# ─────────────────────────────────────────────
# VERİ HAZIRLIK
# ─────────────────────────────────────────────
if "Shadesu" in account:
    campaigns = AMAZON_CAMPAIGNS
    platform = "amazon"
elif "Mid & Mod" in account:
    campaigns = MIDMOD_CAMPAIGNS
    platform = "amazon"
else:
    campaigns = GOOGLE_CAMPAIGNS
    platform = "google"
is_amazon = platform == "amazon"
recommendations = compute_recommendations(campaigns, platform)

# ─────────────────────────────────────────────
# SAYFA: GENEL BAKIŞ
# ─────────────────────────────────────────────
if st.session_state.active_page == "overview":
    st.title(f"📊 {account}")
    st.caption("Son 30 günlük performans özeti")

    st.markdown("---")

    if is_amazon:
        total_spend = sum(c["spend"] for c in campaigns)
        total_rev = sum(c["revenue"] for c in campaigns)
        avg_acos = total_spend / total_rev
        pending = len([r for r in recommendations if r["action"] != "✅ Aksiyon Yok"])

        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Toplam Harcama", f"${total_spend:,.0f}", delta="-$320 vs önceki ay")
        col2.metric("Toplam Gelir", f"${total_rev:,.0f}", delta="+$1,840 vs önceki ay")
        col3.metric("Ortalama ACOS", f"%{avg_acos*100:.1f}", delta="-3.2%", delta_color="inverse")
        col4.metric("ROAS", f"{total_rev/total_spend:.2f}x", delta="+0.4x")
        col5.metric("Bekleyen Öneri", str(pending), delta=None)
    else:
        total_spend = sum(c["spend"] for c in campaigns)
        total_rev = sum(c["revenue"] for c in campaigns)
        avg_roas = total_rev / total_spend
        pending = len([r for r in recommendations if r["action"] != "✅ Aksiyon Yok"])

        col1, col2, col3, col4, col5 = st.columns(5)
        col1.metric("Toplam Harcama", f"${total_spend:,.0f}", delta="+$400 vs önceki ay")
        col2.metric("Toplam Gelir", f"${total_rev:,.0f}", delta="+$6,200 vs önceki ay")
        col3.metric("Ortalama ROAS", f"{avg_roas:.2f}x", delta="+0.6x")
        col4.metric("Impression", f"{sum(c['impressions'] for c in campaigns)/1000:.0f}K", delta="+12K")
        col5.metric("Bekleyen Öneri", str(pending), delta=None)

    st.markdown("---")

    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.subheader("Kampanya Performansı")

        df = pd.DataFrame(campaigns)
        if is_amazon:
            df["Durum"] = df["acos"].apply(
                lambda x: "🔴 Yüksek ACOS" if x > 0.35 else ("🟢 Verimli" if x < 0.22 else "🟡 Normal")
            )
            df["ACOS"] = df["acos"].apply(lambda x: f"%{x*100:.1f}")
            df["Harcama"] = df["spend"].apply(lambda x: f"${x:,.0f}")
            df["Gelir"] = df["revenue"].apply(lambda x: f"${x:,.0f}")
            st.dataframe(
                df[["name", "Harcama", "Gelir", "ACOS", "Durum"]].rename(
                    columns={"name": "Kampanya"}
                ),
                use_container_width=True,
                hide_index=True
            )
        else:
            df["Durum"] = df["roas"].apply(
                lambda x: "🔴 Düşük ROAS" if x < 3.0 else ("🟢 Hedef Üstü" if x > 4.5 else "🟡 Normal")
            )
            df["ROAS"] = df["roas"].apply(lambda x: f"{x:.2f}x")
            df["Harcama"] = df["spend"].apply(lambda x: f"${x:,.0f}")
            df["Gelir"] = df["revenue"].apply(lambda x: f"${x:,.0f}")
            st.dataframe(
                df[["name", "Harcama", "Gelir", "ROAS", "Durum"]].rename(
                    columns={"name": "Kampanya"}
                ),
                use_container_width=True,
                hide_index=True
            )

    with col_right:
        st.subheader("Harcama Dağılımı")

        fig = px.pie(
            pd.DataFrame(campaigns),
            values="spend",
            names="name",
            hole=0.4,
            color_discrete_sequence=px.colors.sequential.Blues_r
        )
        fig.update_traces(textposition='inside', textinfo='percent')
        fig.update_layout(
            showlegend=False,
            margin=dict(t=0, b=0, l=0, r=0),
            height=300,
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.subheader("📅 30 Günlük Trend")

    dates = pd.date_range(end=datetime.now(), periods=30, freq="D")
    np.random.seed(42)

    if is_amazon:
        base_acos = 0.38
        trend_data = pd.DataFrame({
            "Tarih": dates,
            "ACOS": base_acos + np.cumsum(np.random.normal(-0.003, 0.015, 30)),
        })
        trend_data["ACOS"] = trend_data["ACOS"].clip(0.15, 0.60)

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=trend_data["Tarih"], y=trend_data["ACOS"] * 100,
            mode="lines+markers", name="ACOS",
            line=dict(color="#2196F3", width=2),
            marker=dict(size=4)
        ))
        fig.add_hline(y=25, line_dash="dash", line_color="green",
                       annotation_text="Hedef ACOS: %25")
        fig.update_layout(
            yaxis_title="ACOS (%)",
            yaxis_tickformat=".0f",
            height=250,
            margin=dict(t=20, b=20),
            showlegend=False
        )
    else:
        base_roas = 3.6
        trend_data = pd.DataFrame({
            "Tarih": dates,
            "ROAS": base_roas + np.cumsum(np.random.normal(0.02, 0.08, 30)),
        })
        trend_data["ROAS"] = trend_data["ROAS"].clip(2.0, 7.0)

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=trend_data["Tarih"], y=trend_data["ROAS"],
            mode="lines+markers", name="ROAS",
            line=dict(color="#4CAF50", width=2),
            marker=dict(size=4)
        ))
        fig.add_hline(y=4.5, line_dash="dash", line_color="orange",
                       annotation_text="Hedef ROAS: 4.5x")
        fig.update_layout(
            yaxis_title="ROAS",
            height=250,
            margin=dict(t=20, b=20),
            showlegend=False
        )

    st.plotly_chart(fig, use_container_width=True)

# ─────────────────────────────────────────────
# SAYFA: KİTLE SKORU HARİTASI
# ─────────────────────────────────────────────
elif st.session_state.active_page == "audience":
    st.title("🗺️ Kitle Skoru Haritası")
    st.caption("Census ACS verisi ile hesaplanan mobilya alıcısı potansiyeli")

    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    col1.metric("Analiz Edilen Eyalet", "50")
    col2.metric("En Yüksek Skor", f"{AUDIENCE_SCORES['audience_score'].max():.0f} / 100",
                delta="New Jersey")
    col3.metric("Son Güncelleme", "Census ACS 2022")

    st.markdown("---")

    # Harita
    fig = px.choropleth(
        AUDIENCE_SCORES,
        locations="state",
        locationmode="USA-states",
        color="audience_score",
        scope="usa",
        color_continuous_scale=[
            [0, "#e8f4f8"],
            [0.4, "#7ec8e3"],
            [0.7, "#2196F3"],
            [1.0, "#0d47a1"]
        ],
        title="",
        labels={"audience_score": "Potansiyel Skoru"},
        hover_data={
            "state_name": True,
            "audience_score": True,
            "median_income": ":$,.0f",
            "owner_occ_rate": ":.1%",
            "wfh_rate": ":.1%",
        },
        hover_name="state_name",
    )
    fig.update_layout(
        geo=dict(
            showlakes=False,
            bgcolor="rgba(0,0,0,0)"
        ),
        margin=dict(l=0, r=0, t=0, b=0),
        height=450,
        coloraxis_colorbar=dict(title="Skor"),
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.subheader("🏆 En Yüksek Potansiyelli Eyaletler")

        top = AUDIENCE_SCORES.nlargest(10, "audience_score").reset_index(drop=True)
        top.index = top.index + 1

        for _, row in top.iterrows():
            score = row["audience_score"]
            bar_color = "#0d47a1" if score >= 85 else "#2196F3" if score >= 75 else "#7ec8e3"

            c1, c2, c3, c4 = st.columns([3, 2, 2, 2])
            c1.write(f"**{row['state_name']}**")
            c2.write(f"${row['median_income']:,.0f}")
            c3.write(f"%{row['owner_occ_rate']*100:.0f} ev sahibi")
            c4.progress(int(score), text=f"{score:.0f}")

    with col_right:
        st.subheader("📊 Skor Dağılımı")

        score_bins = pd.cut(
            AUDIENCE_SCORES["audience_score"],
            bins=[0, 60, 70, 80, 90, 100],
            labels=["0-60", "60-70", "70-80", "80-90", "90+"]
        ).value_counts().sort_index()

        fig2 = px.bar(
            x=score_bins.index.astype(str),
            y=score_bins.values,
            labels={"x": "Skor Aralığı", "y": "Eyalet Sayısı"},
            color=score_bins.values,
            color_continuous_scale="Blues",
        )
        fig2.update_layout(
            showlegend=False,
            coloraxis_showscale=False,
            margin=dict(t=10, b=20),
            height=280
        )
        st.plotly_chart(fig2, use_container_width=True)

        st.subheader("🔍 Skor Faktörleri")
        factors = {
            "Ev Sahipliği Oranı": 35,
            "Medyan Hanehalkı Geliri": 30,
            "WFH Nüfus Oranı": 20,
            "Ortalama Yatak Odası Sayısı": 15,
        }
        for factor, weight in factors.items():
            st.write(f"**{factor}**")
            st.progress(weight, text=f"%{weight} ağırlık")

# ─────────────────────────────────────────────
# SAYFA: TEKLİF ÖNERİLERİ
# ─────────────────────────────────────────────
elif st.session_state.active_page == "recommendations":
    st.title("💡 Teklif Önerileri")
    st.caption("AI tarafından üretildi — her öneriyi inceleyip onayla veya reddet")

    st.markdown("---")

    approved = sum(1 for r in recommendations
                   if st.session_state.rec_status.get(r["id"]) == "approved")
    rejected = sum(1 for r in recommendations
                   if st.session_state.rec_status.get(r["id"]) == "rejected")
    pending_count = len(recommendations) - approved - rejected

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Toplam Öneri", len(recommendations))
    col2.metric("✅ Onaylanan", approved)
    col3.metric("❌ Reddedilen", rejected)
    col4.metric("⏳ Bekleyen", pending_count)

    if approved > 0:
        acceptance_rate = approved / (approved + rejected) * 100 if (approved + rejected) > 0 else 0
        st.info(f"📈 Kabul oranı: **%{acceptance_rate:.0f}** — Hedef: >%60 (ilk ay), >%80 (otomasyon için)")

    st.markdown("---")

    # Öneri kartları
    for rec in recommendations:
        status = st.session_state.rec_status.get(rec["id"], "pending")

        border_color = {
            "pending": "#444",
            "approved": "#4CAF50",
            "rejected": "#f44336"
        }[status]

        with st.container():
            cols = st.columns([4, 2, 2])

            with cols[0]:
                action_icons = {
                    "⬇️ Teklif Düşür": "🔴",
                    "⬆️ Teklif Artır": "🟢",
                    "💰 Bütçe Artır": "🟢",
                    "🎯 Hedef Kitle Daralt": "🟡",
                    "⚠️ Duraklat": "🔴",
                    "✅ Aksiyon Yok": "⚫",
                }

                st.markdown(f"### {rec['name']}")
                st.write(f"**Öneri:** {rec['action']}")
                st.write(rec["rationale"])

                # Güven skoru bar
                conf = rec["confidence"]
                conf_label = "Yüksek" if conf > 0.85 else "Orta" if conf > 0.70 else "Düşük"
                conf_color = "green" if conf > 0.85 else "orange" if conf > 0.70 else "red"
                st.markdown(f"**Güven:** :{conf_color}[**{conf_label} ({conf*100:.0f}%)**]")

            with cols[1]:
                st.metric(
                    f"Mevcut {rec['metric_label']}",
                    rec["current_metric"],
                    delta=f"Hedef: {rec['target_metric']}",
                    delta_color="off"
                )
                if rec["current_val"] != "–" and rec["current_val"] != "Auto":
                    st.metric(
                        "Mevcut Teklif",
                        f"${rec['current_val']}" if rec["current_val"] else "–",
                        delta=f"→ ${rec['new_val']}" if rec["new_val"] and rec["new_val"] != "–" else None,
                    )

            with cols[2]:
                if status == "pending":
                    if rec["action"] != "✅ Aksiyon Yok":
                        if st.button("✅ Onayla", key=f"approve_{rec['id']}",
                                      use_container_width=True, type="primary"):
                            st.session_state.rec_status[rec["id"]] = "approved"
                            st.rerun()
                        if st.button("❌ Reddet", key=f"reject_{rec['id']}",
                                      use_container_width=True):
                            st.session_state.rec_status[rec["id"]] = "rejected"
                            st.rerun()
                    else:
                        st.success("Aksiyon gerekmiyor")
                elif status == "approved":
                    st.success("✅ Onaylandı")
                    if st.button("↩️ Geri Al", key=f"undo_{rec['id']}", use_container_width=True):
                        del st.session_state.rec_status[rec["id"]]
                        st.rerun()
                else:
                    st.error("❌ Reddedildi")
                    if st.button("↩️ Geri Al", key=f"undo_{rec['id']}", use_container_width=True):
                        del st.session_state.rec_status[rec["id"]]
                        st.rerun()

            st.divider()

# ─────────────────────────────────────────────
# SAYFA: HAFTALIK AI BRİEF
# ─────────────────────────────────────────────
elif st.session_state.active_page == "brief":
    st.title("📝 Haftalık AI Brief")
    st.caption(f"Hazırlanma: {datetime.now().strftime('%d %B %Y, %H:%M')}")

    st.markdown("---")

    if not st.session_state.brief_generated:
        st.info("💡 Brief henüz oluşturulmadı. Aşağıdaki butona tıklayarak AI briefini üret.")

        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            if st.button("🚀 AI Brief Oluştur", use_container_width=True, type="primary"):
                with st.spinner("Claude API'ye bağlanıyor..."):
                    time.sleep(1)
                with st.spinner("Kampanya verisi analiz ediliyor..."):
                    time.sleep(1.5)
                with st.spinner("Brief yazılıyor..."):
                    time.sleep(2)
                st.session_state.brief_generated = True
                st.rerun()
    else:
        # Brief içeriği
        if is_amazon:
            brief_text = """
## 📋 Haftalık Performans Özeti — Shadesu (Amazon US)

**Genel Durum:** Bu hafta toplam harcama $10,610, toplam gelir $29,200 olarak gerçekleşti.
Ortalama ACOS %36.3 ile hâlâ hedef (%25) üzerinde seyretmekte; ancak Monitor Arm ve Cable
Management kampanyaları verimli çalışıyor. Standing Desk ve Ergonomic Chair kampanyalarındaki
yüksek ACOS tüm hesabı aşağı çekiyor.

---

### 🔴 3 Kritik Bulgu

**1. Standing Desk [Exact] — Acil Müdahale Gerekiyor**
ACOS %43.1 ile hedefin neredeyse iki katında. Bu kampanya tek başına $4,820 harcıyor
ve toplam harcamanın %45'ini oluşturuyor. Teklifin %12 düşürülmesi 4 hafta içinde
~$600-800 tasarruf sağlayabilir.

**2. Laptop Stand [Exact] — Duraklatma Sinyali**
ACOS %80.9 — her $1 gelir için $0.81 harcanıyor. Sadece 12,000 gösterim ve
bütçe kullanımı %45'te takılı. Bu kampanya için trafik kalitesi çok düşük;
negatif keyword listesi gözden geçirilmeli veya kampanya duraklatılmalı.

**3. Monitor Arm [Broad] — Büyüme Fırsatı Kaçırılıyor**
ACOS %18.2 ile hedefin çok altında ve verimli çalışıyor. Ancak bütçe
%91 kullanımda — muhtemelen gün ortasında tükeniyor. Bütçe artışı yapılmazsa
bu kampanyanın potansiyeli boşa gidecek.

---

### ✅ Bu Hafta Yapılacaklar

1. **Standing Desk [Exact]** — Teklifi $1.45'ten $1.27'ye düşür (%12 azalma)
2. **Laptop Stand [Exact]** — Kampanyayı duraklat; search term raporunu incele
3. **Monitor Arm [Broad]** — Günlük bütçeyi $41'dan $49'a artır (%20 artış)
4. **Cable Management [Auto]** — Dönüşüm sağlayan search termleri için exact match kampanya aç
5. **Tüm kampanyalar** — NJ, CT, MA, WA eyaletleri için teklif çarpanı +15% uygula (yüksek audience score)

---

### 📅 Bir Sonraki Haftanın Beklentisi

Monitor Arm bütçe artışı ve Standing Desk teklif düşüşü uygulanırsa,
ortalama ACOS'un %36'dan %31-32 bandına gerilemesi bekleniyor.
Laptop Stand duraklatması ~$150-200 anlık tasarruf sağlar.
"""
        else:
            brief_text = """
## 📋 Haftalık Performans Özeti — Anora Furniture (Google / Meta)

**Genel Durum:** Bu hafta toplam harcama $15,600, toplam gelir $61,600 olarak gerçekleşti.
Ortalama ROAS 3.95x ile hedefin (%4.5x) altında; ancak Bedroom Furniture ve Home Office
kampanyaları 5x+ ROAS üretiyor. Outdoor Furniture kampanyası ROAS 2.21x ile tüm hesabın
performansını aşağı çekiyor ve acil müdahale gerektiriyor.

---

### 🔴 3 Kritik Bulgu

**1. Outdoor Furniture [Search] — Sezonluk Sorun**
ROAS 2.21x, bütçe kullanımı sadece %61. Bu kampanya hem verimsiz hem de yetersiz trafik
çekiyor. Nisan-Mayıs dışı dönemde outdoor mobilya aramalarının düştüğü biliniyor;
kampanya bütçesi geçici olarak %40 azaltılmalı, kurtarılan bütçe Bedroom'a aktarılmalı.

**2. Bedroom Furniture PMax — Ölçekleme Fırsatı**
ROAS 5.65x ile hesabın en verimli kampanyası ve bütçe %93 kullanımda.
Bu kampanyanın günlük bütçesi artırılmadan büyüme potansiyeli gerçekleşemez.
$500/gün'den $625/gün'e çıkmak ayda ~$35,000+ ek gelir üretebilir.

**3. Home Office [Search] — Doğru Coğrafi Hedefleme Şansı**
ROAS 5.43x ve büyüyor. Audience score haritasına göre NJ, CT, MA, WA eyaletleri
yüksek WFH oranıyla tam hedef kitleye karşılık geliyor. Bu eyaletler için
teklif çarpanı uygulanmamış — uygulanırsa ROAS daha da artabilir.

---

### ✅ Bu Hafta Yapılacaklar

1. **Outdoor Furniture [Search]** — Günlük bütçeyi $63'ten $38'e düşür (%40 azalma)
2. **Bedroom Furniture PMax** — Günlük bütçeyi $500'den $625'e çıkar (%25 artış)
3. **Home Office [Search]** — NJ, CT, MA, WA eyaletleri için +20% teklif çarpanı ekle
4. **Living Room PMax** — Asset group içindeki düşük performanslı görselleri yenile
5. **Tüm kampanyalar** — Dönüşüm verisi yeterince biriktiğinde haftalık zaman dilimi analizi yap

---

### 📅 Bir Sonraki Haftanın Beklentisi

Bedroom bütçe artışı ve Outdoor bütçe azalması uygulanırsa,
ortalama ROAS'ın 3.95x'ten 4.3-4.5x bandına çıkması bekleniyor.
Home Office coğrafi çarpanı ek +0.2x katkı sağlayabilir.
"""

        # Brief kartı
        with st.container():
            st.markdown(brief_text)

        st.markdown("---")

        col1, col2, col3 = st.columns([1, 1, 2])

        with col1:
            st.write("**Bu brief ne kadar faydalıydı?**")
            rating = st.radio(
                "Puanla",
                ["⭐ Kötü", "⭐⭐ Orta", "⭐⭐⭐ İyi", "⭐⭐⭐⭐ Çok İyi", "⭐⭐⭐⭐⭐ Mükemmel"],
                label_visibility="collapsed"
            )

        with col2:
            st.write("**Brief bilgisi:**")
            st.caption(f"Model: claude-opus-4-6")
            st.caption(f"Veri dönemi: Son 30 gün")
            st.caption(f"Kampanya sayısı: {len(campaigns)}")
            st.caption(f"Öneri sayısı: {len([r for r in recommendations if r['action'] != '✅ Aksiyon Yok'])}")

        with col3:
            st.write("**Ham veri görüntüle:**")
            with st.expander("Claude API'ye gönderilen veri (JSON)"):
                import json
                payload = {
                    "account": account,
                    "platform": platform,
                    "week_ending": datetime.now().strftime("%Y-%m-%d"),
                    "total_spend": sum(c["spend"] for c in campaigns),
                    "total_revenue": sum(c["revenue"] for c in campaigns),
                    "campaigns": [
                        {k: v for k, v in c.items() if k not in ["id", "trend"]}
                        for c in campaigns
                    ]
                }
                st.json(payload)

        st.markdown("---")
        if st.button("🔄 Brief'i Yenile", use_container_width=False):
            st.session_state.brief_generated = False
            st.rerun()

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.markdown("---")
st.caption("🛋️ FurniSense v0.1 — AI Campaign Intelligence for Furniture E-Commerce | Built by Yusuf Elgaz")
