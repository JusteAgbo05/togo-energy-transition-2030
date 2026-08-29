import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import os
import base64


# CONFIGURATION DE LA PAGE

st.set_page_config(
    page_title="Énergie, Climat & Forêts au Togo | datalab.gouv.tg",
    page_icon="🇹🇬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# DESIGN SYSTEM & CSS SUR MESURE (Thème Institutionnel Premium)

st.markdown("""
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    /* Sidebar Background & Dimensions */
    [data-testid="stSidebar"] {
        background: #0f2c22 !important;
        border-right: 1px solid #1a4234;
        padding-top: 1rem;
    }

    [data-testid="stSidebar"] * {
        color: #e2e8f0;
    }

    /* Header in Sidebar */
    .brand-container {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 6px 12px 18px 12px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.08);
        margin-bottom: 20px;
    }
    .brand-logo {
        width: 42px;
        height: 52px;
        background: transparent;
        display: flex;
        align-items: center;
        justify-content: center;
    }
    .brand-logo img {
        width: 38px;
        height: 38px;
        object-fit: contain;
    }
    .brand-text-title {
        font-size: 1.05rem;
        font-weight: 700;
        color: #ffffff;
        line-height: 1.25;
        margin: 0;
    }
    .brand-text-sub {
        font-size: 0.78rem;
        color: #4ade80;
        font-weight: 500;
        margin-top: 2px;
    }

    /* Custom Navigation Buttons (Radio Buttons as Pill Menus) */
    div[data-testid="stRadio"] > div {
        gap: 6px !important;
    }
    div[data-testid="stRadio"] > div > label {
        background: transparent !important;
        border-radius: 10px !important;
        padding: 10px 14px !important;
        transition: all 0.2s ease-in-out !important;
        margin: 2px 0 !important;
        border: 1px solid transparent !important;
        cursor: pointer !important;
        width: 100% !important;
    }
    div[data-testid="stRadio"] > div > label:hover {
        background: rgba(255, 255, 255, 0.06) !important;
        border: 1px solid rgba(74, 222, 128, 0.2) !important;
        transform: translateX(4px);
    }
    div[data-testid="stRadio"] > div > label[data-checked="true"],
    div[data-testid="stRadio"] > div > label:has(input:checked) {
        background: #1c4738 !important;
        border: 1px solid #34d399 !important;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25) !important;
    }
    div[data-testid="stRadio"] > div > label > div:first-child {
        display: none !important; /* Hide radio circles */
    }
    div[data-testid="stRadio"] > div > label p {
        font-size: 0.96rem !important;
        font-weight: 600 !important;
        color: #f1f5f9 !important;
        margin: 0 !important;
        letter-spacing: 0.2px;
    }

    /* Main Container Titles */
    .dash-header {
        margin-bottom: 1.6rem;
    }
    .dash-badge {
        display: inline-block;
        background: #dcfce7;
        color: #166534;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 4px 12px;
        border-radius: 9999px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 8px;
    }
    .dash-title {
        font-size: 2.1rem;
        font-weight: 800;
        color: #0f2c22;
        letter-spacing: -0.5px;
        margin: 0 0 6px 0;
    }
    .dash-subtitle {
        font-size: 1.02rem;
        color: #4b5563;
        font-weight: 400;
        line-height: 1.5;
    }

    /* KPI Cards */
    .kpi-card-pro {
        background: #ffffff;
        border-radius: 14px;
        padding: 18px 20px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        position: relative;
        overflow: hidden;
    }
    .kpi-card-pro:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.06);
    }
    .kpi-card-pro::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg, #10b981, #059669);
    }
    .kpi-card-pro.warning::before {
        background: linear-gradient(90deg, #f59e0b, #d97706);
    }
    .kpi-card-pro.danger::before {
        background: linear-gradient(90deg, #ef4444, #b91c1c);
    }
    .kpi-card-pro.info::before {
        background: linear-gradient(90deg, #3b82f6, #1d4ed8);
    }
    .kpi-lbl {
        font-size: 0.82rem;
        font-weight: 700;
        color: #64748b;
        text-transform: uppercase;
        letter-spacing: 0.6px;
    }
    .kpi-val {
        font-size: 2.1rem;
        font-weight: 800;
        color: #0f172a;
        margin: 6px 0;
    }
    .kpi-desc {
        font-size: 0.85rem;
        color: #059669;
        font-weight: 600;
    }
    .kpi-desc.subtle {
        color: #64748b;
        font-weight: 500;
    }

    /* Sidebar Footer */
    .sidebar-footer {
        margin-top: 30px;
        padding-top: 15px;
        border-top: 1px solid rgba(255, 255, 255, 0.08);
        font-size: 0.78rem;
        color: #94a3b8;
    }
    </style>
""", unsafe_allow_html=True)


# CHARGEMENT ET CACHE DES DONNÉES

@st.cache_data
def load_data():
    df_elec = pd.read_csv('indicateurs_electricite_energie.csv')
    df_em_co2 = pd.read_csv('emissions_co2_energie.csv')
    df_ges = pd.read_csv('ges_sectoriel_2018.csv')
    df_forets = pd.read_csv('forets_classees_table.csv')
    df_renouv = pd.read_csv('renouvelables_combustibles.csv')
    df_temp = pd.read_csv('temperatures_stations.csv')
    
    df_temp['date'] = pd.to_datetime(df_temp['date'])
    df_temp['year'] = df_temp['date'].dt.year
    df_temp['month'] = df_temp['date'].dt.month
    
    return df_elec, df_em_co2, df_ges, df_forets, df_renouv, df_temp

df_elec, df_em_co2, df_ges, df_forets, df_renouv, df_temp = load_data()


# BARRE LATÉRALE - MENU INSTITUTIONNEL

with st.sidebar:
    # Logo officiel haute fidélité intégré directement en Base64
    OFFICIAL_LOGO_B64 = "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"
    logo_img_html = f'<img src="data:image/png;base64,{OFFICIAL_LOGO_B64}" style="width:100%; height:100%; object-fit:contain; border-radius:50%;" alt="Armoiries Togo">'

    st.markdown(f"""
        <div class="brand-container">
            <div class="brand-logo">
                {logo_img_html}
            </div>
            <div>
                <div class="brand-text-title">Énergie, Climat<br>& Forêts au Togo</div>
                <div class="brand-text-sub">datalab.gouv.tg</div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    # Navigation épurée avec icônes modernes
    menu = st.radio(
        "Navigation principale :",
        [
            "  Diagnostic",
            "  Électrification",
            "  Cuisson",
            "  Inventaire",
            "  Climat & Météo",
            "  Forêts",
            "  Recommandations"
        ],
        label_visibility="collapsed"
    )
    
    st.markdown("""
        <div class="sidebar-footer">
            <div style="font-weight: 700; color: #cbd5e1; margin-bottom: 4px;">🇹🇬 Vision Togo 2030</div>
            <div style="color: #94a3b8; font-size: 0.74rem; line-height: 1.4;">
                Plateforme d'aide à la décision stratégique pour la transition énergétique et la résilience forestière.
            </div>
            <div style="margin-top: 10px; color: #64748b; font-size: 0.7rem;">
                Sources : DGE • DGSC • MERF • Banque Mondiale
            </div>
        </div>
    """, unsafe_allow_html=True)


# 1. PAGE : DIAGNOSTIC

if menu == "  Diagnostic":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Vue Stratégique Globale</span>
            <h1 class="dash-title">Diagnostic National & Indicateurs Clés</h1>
            <p class="dash-subtitle">Synthèse transversale des performances d'accès à l'énergie, de la pression sur la biomasse et des engagements climatiques à l'horizon 2030.</p>
        </div>
    """, unsafe_allow_html=True)
    
    # KPIs Cards
    k1, k2, k3, k4 = st.columns(4)
    with k1:
        st.markdown("""
            <div class="kpi-card-pro">
                <div class="kpi-lbl">Accès Électricité Global</div>
                <div class="kpi-val">57.2%</div>
                <div class="kpi-desc">↑ +26.4 pts depuis 2010</div>
            </div>
        """, unsafe_allow_html=True)
    with k2:
        st.markdown("""
            <div class="kpi-card-pro danger">
                <div class="kpi-lbl">Accès Électricité Rural</div>
                <div class="kpi-val">25.0%</div>
                <div class="kpi-desc subtle">vs 96.5% en milieu urbain</div>
            </div>
        """, unsafe_allow_html=True)
    with k3:
        st.markdown("""
            <div class="kpi-card-pro warning">
                <div class="kpi-lbl">Dépendance Biomasse</div>
                <div class="kpi-val">89.4%</div>
                <div class="kpi-desc subtle">Bois (51.8%) + Charbon (37.6%)</div>
            </div>
        """, unsafe_allow_html=True)
    with k4:
        st.markdown("""
            <div class="kpi-card-pro info">
                <div class="kpi-lbl">Couvert Forestier</div>
                <div class="kpi-val">22.18%</div>
                <div class="kpi-desc subtle">53 Forêts classées protégées</div>
            </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    col_left, col_right = st.columns([6, 4])
    with col_left:
        st.subheader(" Trajectoire Historique d'Électrification (1998 - 2022)")
        df_acc = df_elec[['Year', 'Access to electricity (% of population)', 
                          'Access to electricity, rural (% of rural population)', 
                          'Access to electricity, urban (% of urban population)']].dropna()
        
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df_acc['Year'], y=df_acc['Access to electricity, urban (% of urban population)'], mode='lines+markers', name='Urbain (%)', line=dict(color='#1976d2', width=3)))
        fig.add_trace(go.Scatter(x=df_acc['Year'], y=df_acc['Access to electricity (% of population)'], mode='lines+markers', name='National Total (%)', line=dict(color='#059669', width=3)))
        fig.add_trace(go.Scatter(x=df_acc['Year'], y=df_acc['Access to electricity, rural (% of rural population)'], mode='lines+markers', name='Rural (%)', line=dict(color='#dc2626', width=3)))
        fig.update_layout(height=380, template='plotly_white', margin=dict(t=20, b=20, l=10, r=10), legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1))
        st.plotly_chart(fig, use_container_width=True)
        
    with col_right:
        st.subheader(" Répartition des Émissions Directes de GES (2018)")
        df_ges_pie = df_ges[(df_ges['gaz'] == 'Total') & (df_ges['secteur'] != 'Total')]
        fig_pie = px.pie(df_ges_pie, values='valeur_gg', names='secteur', hole=0.5,
                         color_discrete_sequence=['#ef4444', '#3b82f6', '#10b981', '#f59e0b'])
        fig_pie.update_layout(height=380, margin=dict(t=20, b=20, l=10, r=10))
        st.plotly_chart(fig_pie, use_container_width=True)


# 2. PAGE : ÉLECTRIFICATION

elif menu == "  Électrification":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Réseau & Accès</span>
            <h1 class="dash-title">Fracture Énergétique & Diagnostic de Raccordement</h1>
            <p class="dash-subtitle">Évaluation de l'écart territorial entre les zones urbaines et les villages ruraux non raccordés au réseau conventionnel.</p>
        </div>
    """, unsafe_allow_html=True)
    
    df_acc_full = df_elec[['Year', 'Access to electricity (% of population)', 
                           'Access to electricity, rural (% of rural population)', 
                           'Access to electricity, urban (% of urban population)',
                           'Population, total', 'Rural population', 'Urban population',
                           'Time required to get electricity (days)']].dropna(subset=['Access to electricity (% of population)'])
    
    col1, col2 = st.columns([7, 3])
    with col1:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df_acc_full['Year'], y=df_acc_full['Access to electricity, urban (% of urban population)'], name='Urbain (96.5%)', fill=None, line_color='#0288d1'))
        fig.add_trace(go.Scatter(x=df_acc_full['Year'], y=df_acc_full['Access to electricity, rural (% of rural population)'], name='Rural (25.0%)', fill='tonexty', fillcolor='rgba(239, 68, 68, 0.15)', line_color='#ef4444'))
        fig.update_layout(title="Écart d'Électrification Urbain vs Rural (71.5 points en 2022)", height=400, template='plotly_white')
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("####  Faits Saillants (2022)")
        latest = df_acc_full.iloc[-1]
        st.info(f"**Population totale :** {latest['Population, total']:,.0f} hab.")
        st.warning(f"**Population rurale non électrifiée :** {latest['Rural population'] * (1 - latest['Access to electricity, rural (% of rural population)']/100):,.0f} hab.")
        st.success(f"**Délai moyen raccordement :** ~66 jours")

    st.subheader(" Données Historiques de Raccordement")
    st.dataframe(df_acc_full.tail(10).style.format({'Population, total': '{:,.0f}', 'Rural population': '{:,.0f}', 'Urban population': '{:,.0f}'}), use_container_width=True)


# 3. PAGE : CUISSON

elif menu == "  Cuisson":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Biomasse & Déforestation</span>
            <h1 class="dash-title">Énergie Domestique & Pression sur les Forêts</h1>
            <p class="dash-subtitle">Mesure de la dépendance au bois-énergie, recul du couvert forestier et adoption des technologies propres de cuisson.</p>
        </div>
    """, unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        st.subheader(" Mix des Combustibles de Cuisson des Ménages")
        fuels_data = pd.DataFrame({
            'Combustible': ['Bois de feu', 'Charbon de bois', 'GPL / Gaz / Biogaz', 'Électricité & Autres'],
            'Part (%)': [51.8, 37.6, 8.8, 1.8]
        })
        fig_fuels = px.bar(fuels_data, x='Combustible', y='Part (%)', color='Combustible',
                           color_discrete_sequence=['#8d6e63', '#475569', '#0288d1', '#10b981'],
                           text='Part (%)')
        fig_fuels.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig_fuels.update_layout(height=380, showlegend=False, template='plotly_white')
        st.plotly_chart(fig_fuels, use_container_width=True)
        
    with c2:
        st.subheader(" Régression de la Couverture Forestière (1990 - 2021)")
        df_for_ts = df_elec[['Year', 'Forest area (% of land area)', 'Forest area (sq. km)']].dropna()
        fig_for = px.line(df_for_ts, x='Year', y='Forest area (% of land area)', markers=True)
        fig_for.update_traces(line_color='#059669', line_width=3)
        fig_for.update_layout(height=380, template='plotly_white', yaxis_title="% Surface Nationale")
        st.plotly_chart(fig_for, use_container_width=True)
        
    st.markdown("---")
    st.subheader(" Accès aux Solutions Propres de Cuisson")
    df_clean = df_elec[['Year', 'Access to clean fuels and technologies for cooking, rural (% of rural population)',
                        'Access to clean fuels and technologies for cooking, urban (% of urban population)']].dropna()
    fig_clean = px.line(df_clean, x='Year', y=['Access to clean fuels and technologies for cooking, urban (% of urban population)',
                                                'Access to clean fuels and technologies for cooking, rural (% of rural population)'],
                        labels={"value": "Taux d'accès (%)", "variable": "Milieu"},
                        title="Taux d'accès aux technologies propres de cuisson (Urbain vs Rural)")
    st.plotly_chart(fig_clean, use_container_width=True)


# 4. PAGE : INVENTAIRE

elif menu == "  Inventaire":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Bilan Carbone</span>
            <h1 class="dash-title">Inventaire National des Émissions de GES & Énergie</h1>
            <p class="dash-subtitle">Décomposition sectorielle des émissions directes de CO2, Méthane et Protoxyde d'azote au Togo.</p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([6, 4])
    with col1:
        st.subheader("Inventaire Sectoriel Direct (2018)")
        df_ges_sub = df_ges[(df_ges['gaz'] != 'Total') & (df_ges['secteur'] != 'Total')]
        fig_bar = px.bar(df_ges_sub, x='secteur', y='valeur_gg', color='gaz', barmode='group',
                         title="Émissions par secteur et par type de gaz (Gg CO2eq)")
        fig_bar.update_layout(height=400, template='plotly_white', xaxis_tickangle=-20)
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with col2:
        st.subheader("Évolution CO2 Secteur Énergie")
        fig_em = px.area(df_em_co2, x='annee', y='co2_secteur_energie_mtco2e',
                         title="Émissions CO2 Énergie (MtCO2eq)", color_discrete_sequence=['#f59e0b'])
        fig_em.update_layout(height=400, template='plotly_white')
        st.plotly_chart(fig_em, use_container_width=True)
        
    st.info(" **Constat clé :** Le secteur AFAT (Agriculture, Foresterie et Utilisation des Terres) représente 87.7% des émissions directes en 2018 (35 830 Gg CO2e), directement amplifié par le déboisement pour le bois-énergie.")


# 5. PAGE : CLIMAT & MÉTÉO

elif menu == "  Climat & Météo":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Gradient Sud-Nord</span>
            <h1 class="dash-title">Dynamique Climatique & Potentiel Solaire Régional</h1>
            <p class="dash-subtitle">Analyse thermique comparative sur 10 stations météorologiques (Lomé au Sud jusqu'à Dapaong au Nord).</p>
        </div>
    """, unsafe_allow_html=True)
    
    lat_order = ['Lomé', 'Tabligbo', 'Kouma konda', 'Atakpamé', 'Sotouboua', 'Sokodé', 'Kara', 'Niamtougou', 'Mango', 'Dapaong']
    
    selected_stations = st.multiselect("Sélectionner des stations météorologiques :", lat_order, default=lat_order)
    df_temp_filtered = df_temp[df_temp['station'].isin(selected_stations)]
    
    t1, t2 = st.columns(2)
    with t1:
        st.subheader("Températures Maximales Moyennes (°C)")
        df_max = df_temp_filtered[df_temp_filtered['type_mesure'] == 'Températures maximales']
        fig_tmax = px.box(df_max, x='station', y='temperature_c', color='station', category_orders={'station': lat_order})
        fig_tmax.update_layout(showlegend=False, template='plotly_white', height=380)
        st.plotly_chart(fig_tmax, use_container_width=True)
        
    with t2:
        st.subheader("Profil Mensuel Moyen (Saisonnalité)")
        monthly_avg = df_temp_filtered.groupby(['month', 'type_mesure'])['temperature_c'].mean().reset_index()
        fig_mon = px.line(monthly_avg, x='month', y='temperature_c', color='type_mesure', markers=True,
                          labels={'month': 'Mois (1-12)', 'temperature_c': 'Température (°C)'})
        fig_mon.update_layout(template='plotly_white', height=380)
        st.plotly_chart(fig_mon, use_container_width=True)
        
    st.success(" **Gisement Solaire Exceptionnel :** Les régions du Nord (Savanes, Kara) enregistrent des maximales moyennes > 34°C et une irradiation > 5.2 kWh/m²/jour, optimale pour les mini-réseaux et le pompage solaire agricole.")


# 6. PAGE : FORÊTS

elif menu == "  Forêts":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Aires Protégées</span>
            <h1 class="dash-title">Répertoire & Spatialisation des 53 Forêts Classées</h1>
            <p class="dash-subtitle">Cartographie interactive et analyse de vulnérabilité territoriale des forêts classées togolaises.</p>
        </div>
    """, unsafe_allow_html=True)
    
    col_reg, col_search = st.columns([1, 2])
    with col_reg:
        regions_list = ["Toutes les régions"] + list(df_forets['region_nom_bdd'].unique())
        sel_reg = st.selectbox("Filtrer par Région :", regions_list)
    with col_search:
        search_query = st.text_input("🔍 Rechercher une forêt par nom ou préfecture :", "")
        
    df_map = df_forets.copy()
    if sel_reg != "Toutes les régions":
        df_map = df_map[df_map['region_nom_bdd'] == sel_reg]
    if search_query:
        df_map = df_map[df_map['etab_nom'].str.contains(search_query, case=False, na=False) | 
                        df_map['prefecture_nom_bdd'].str.contains(search_query, case=False, na=False)]
        
    # Carte OpenStreetMap sans filigrane
   map_func = getattr(px, 'scatter_map', getattr(px, 'scatter_mapbox', None))
    style_kw = {'map_style': 'open-street-map'} if hasattr(px, 'scatter_map') else {'mapbox_style': 'open-street-map'}
    fig_map = map_func(
        df_map,
        lat="centroid_lat",
        lon="centroid_lon",
        hover_name="etab_nom",
        hover_data={"region_nom_bdd": True, "prefecture_nom_bdd": True, "commune_nom_bdd": True, "etab_creation_date": True, "centroid_lat": False, "centroid_lon": False},
        color="region_nom_bdd",
        zoom=6.5,
        center={"lat": 8.6, "lon": 1.1},
        title=f"Aires protégées affichées : {len(df_map)} / 53",
        **style_kw
    )
    fig_map.update_traces(marker=dict(size=13, opacity=0.9))
    fig_map.update_layout(height=520, margin={"r":0,"t":40,"l":0,"b":0})
    st.plotly_chart(fig_map, use_container_width=True)
    
    st.subheader(" Liste Détaillée des Réserves et Forêts Sélectionnées")
    st.dataframe(df_map[['etab_nom', 'region_nom_bdd', 'prefecture_nom_bdd', 'commune_nom_bdd', 'etab_creation_date', 'centroid_lat', 'centroid_lon']], use_container_width=True)


# 7. PAGE : RECOMMANDATIONS & SIMULATEUR

elif menu == "  Recommandations":
    st.markdown("""
        <div class="dash-header">
            <span class="dash-badge">Horizon 2030</span>
            <h1 class="dash-title">Simulateur d'Investissement & Trajectoire 2030</h1>
            <p class="dash-subtitle">Modélisation paramétrique du mix technologique d'électrification rurale et quantification des impacts carbone et forestiers.</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("<div style='font-weight:700; color:#34d399; font-size:0.85rem; text-transform:uppercase;'>⚙️ Paramètres Simulateur</div>", unsafe_allow_html=True)
    
    unserved_households = 725000  # Estimatif ménages ruraux non raccordés
    
    pct_minigrid = st.sidebar.slider("Part Mini-réseaux Solaires (%)", 10, 70, 45, 5)
    pct_shs = st.sidebar.slider("Part Kits Solaires Autonomes (SHS) (%)", 10, 60, 35, 5)
    pct_grid = 100 - (pct_minigrid + pct_shs)
    
    st.sidebar.markdown(f"**Part Extension Réseau CEET :** `{pct_grid}%`")
    
    cost_minigrid = st.sidebar.number_input("Coût unitaire Mini-grid ($/ménage)", value=850, step=50)
    cost_shs = st.sidebar.number_input("Coût unitaire Kit SHS ($/kit)", value=180, step=20)
    cost_grid = st.sidebar.number_input("Coût unitaire Réseau ($/ménage)", value=1100, step=50)
    
    # Calculs
    hh_mg = int(unserved_households * (pct_minigrid / 100))
    hh_shs = int(unserved_households * (pct_shs / 100))
    hh_grid = int(unserved_households * (pct_grid / 100))
    
    inv_mg = hh_mg * cost_minigrid
    inv_shs = hh_shs * cost_shs
    inv_grid = hh_grid * cost_grid
    inv_total = inv_mg + inv_shs + inv_grid
    
    co2_avoided_tons = (hh_mg * 0.45 + hh_shs * 0.35) * 1.8
    forest_saved_ha = (hh_mg + hh_shs + hh_grid) * 0.08
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
            <div class="kpi-card-pro">
                <div class="kpi-lbl">Investissement Total Requis</div>
                <div class="kpi-val">{inv_total / 1e6:.1f} M$</div>
                <div class="kpi-desc">{(inv_total * 600) / 1e9:.1f} Mds FCFA</div>
            </div>
        """, unsafe_allow_html=True)
    with m2:
        st.markdown(f"""
            <div class="kpi-card-pro info">
                <div class="kpi-lbl">Ménages Électrifiés</div>
                <div class="kpi-val">{unserved_households:,.0f}</div>
                <div class="kpi-desc">100% Cible Rurale Atteinte</div>
            </div>
        """, unsafe_allow_html=True)
    with m3:
        st.markdown(f"""
            <div class="kpi-card-pro warning">
                <div class="kpi-lbl">Émissions CO2 Évitées</div>
                <div class="kpi-val">{co2_avoided_tons:,.0f} t/an</div>
                <div class="kpi-desc">-25% secteur résiduel</div>
            </div>
        """, unsafe_allow_html=True)
    with m4:
        st.markdown(f"""
            <div class="kpi-card-pro danger">
                <div class="kpi-lbl">Forêts Sauvegardées</div>
                <div class="kpi-val">{forest_saved_ha:,.0f} ha/an</div>
                <div class="kpi-desc">53 Forêts classées sécurisées</div>
            </div>
        """, unsafe_allow_html=True)
        
    st.markdown("<br>", unsafe_allow_html=True)
    
    c_left, c_right = st.columns([6, 4])
    with c_left:
        st.subheader("Répartition Budgétaire par Technologie")
        df_inv_res = pd.DataFrame({
            'Technologie': ['Mini-réseaux Solaires', 'Systèmes Solaires SHS', 'Extension Réseau CEET'],
            'Investissement (M$)': [inv_mg / 1e6, inv_shs / 1e6, inv_grid / 1e6],
            'Ménages Bénéficiaires': [hh_mg, hh_shs, hh_grid]
        })
        fig_res = px.bar(df_inv_res, x='Technologie', y='Investissement (M$)', color='Technologie',
                         text='Investissement (M$)', color_discrete_sequence=['#10b981', '#f59e0b', '#3b82f6'])
        fig_res.update_traces(texttemplate='%{text:.1f} M$', textposition='outside')
        fig_res.update_layout(template='plotly_white', height=360, showlegend=False)
        st.plotly_chart(fig_res, use_container_width=True)
        
    with c_right:
        st.subheader(" Recommandations Prioritaires")
        st.markdown("""
        1. **Programme CIZO 2.0 :** Accélérer les subventions ciblées pour les kits solaires Pay-As-You-Go dans les régions Savanes et Centrale.
        2. **Appel d'Offres Mini-Réseaux :** Déployer 300 mini-réseaux hybrides solaires PV + batteries dans les localités de plus de 500 habitants.
        3. **Initiative Cuisson Propre :** Subventionner 250 000 foyers améliorés et kits GPL pour diviser par deux le prélèvement de bois dans les 20 forêts des Plateaux.
        """)
