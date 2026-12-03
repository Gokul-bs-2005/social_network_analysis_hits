import html
import math

import networkx as nx
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from dataset import create_network
from hits_algorithm import calculate_hits


st.set_page_config(
    page_title="LinkSphere | Intelligent Hub & Authority Analysis",
    page_icon="🌐",
    layout="wide",
)

st.markdown(
    """
    <style>
    @keyframes backgroundShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .stApp {
        background:
            radial-gradient(ellipse at 10% 5%, #153b58 0%, transparent 35%),
            radial-gradient(ellipse at 90% 20%, #321b50 0%, transparent 34%),
            linear-gradient(135deg, #07111f, #101a2d, #0b1423);
        background-size: 180% 180%;
        animation: backgroundShift 22s ease infinite;
        color: #eef5ff;
    }

    [data-testid="stSidebar"] {
        background: rgba(8, 17, 31, 0.94);
        border-right: 1px solid rgba(115, 205, 255, 0.18);
    }

    .hero {
        padding: 28px 30px;
        margin: 8px 0 24px;
        border: 1px solid rgba(117, 205, 255, 0.28);
        border-radius: 22px;
        background: linear-gradient(
            120deg,
            rgba(18, 54, 78, 0.82),
            rgba(35, 27, 68, 0.78)
        );
        box-shadow: 0 0 34px rgba(48, 177, 255, 0.14);
    }

    .hero h1 {
        margin: 0;
        color: #f3f8ff;
        font-size: clamp(2rem, 4vw, 3.2rem);
        letter-spacing: -1.5px;
    }

    .hero p {
        margin: 10px 0 0;
        color: #b7c9df;
        font-size: 1.05rem;
    }

    .score-card {
        min-height: 120px;
        padding: 19px;
        border: 1px solid rgba(130, 205, 255, 0.2);
        border-radius: 18px;
        background: rgba(16, 29, 48, 0.78);
        box-shadow: 0 8px 28px rgba(0, 0, 0, 0.2);
        transition: transform 180ms ease, box-shadow 180ms ease;
    }

    .score-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 0 25px rgba(60, 190, 255, 0.2);
    }

    .score-label {
        color: #a9bfd5;
        font-size: 0.9rem;
    }

    .score-value {
        margin-top: 8px;
        color: #f4f8ff;
        font-size: 1.45rem;
        font-weight: 700;
        overflow-wrap: anywhere;
    }

    .score-detail {
        margin-top: 5px;
        color: #61d9ff;
        font-size: 0.92rem;
    }

    h2, h3 {
        color: #e8f4ff;
    }

    [data-testid="stMetric"] {
        padding: 16px;
        border: 1px solid rgba(130, 205, 255, 0.2);
        border-radius: 16px;
        background: rgba(16, 29, 48, 0.72);
    }

    [data-testid="stMetricValue"] {
        color: #eff8ff;
    }

    .stButton button, .stDownloadButton button {
        border: 1px solid rgba(97, 217, 255, 0.45);
        border-radius: 10px;
        background: linear-gradient(100deg, #146b91, #5845a6);
        color: white;
    }

    .stButton button:hover, .stDownloadButton button:hover {
        border-color: #75e3ff;
        color: white;
        box-shadow: 0 0 18px rgba(70, 195, 255, 0.28);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


if "hits_graph" not in st.session_state:
    st.session_state.hits_graph = create_network()

graph = st.session_state.hits_graph


st.markdown(
    """
    <div class="hero">
        <h1>🌐 LinkSphere</h1>
        <p>Intelligent Hub &amp; Authority Analysis</p>
    </div>
    """,
    unsafe_allow_html=True,
)


with st.sidebar:
    st.header("🎛️ Network controls")
    st.caption("Add pages and directed links to explore how scores change.")

    with st.form("add_page_form", clear_on_submit=True):
        new_page = st.text_input("New page name", placeholder="e.g. Data Portal")
        add_page = st.form_submit_button("＋ Add page", use_container_width=True)

        if add_page:
            page_name = new_page.strip()
            if not page_name:
                st.warning("Enter a page name first.")
            elif page_name in graph:
                st.info("That page already exists.")
            else:
                graph.add_node(page_name)
                st.success(f"Added {page_name}.")

    if len(graph.nodes) >= 2:
        page_names = list(graph.nodes)

        with st.form("add_link_form", clear_on_submit=False):
            source = st.selectbox("Link from", page_names)
            target = st.selectbox("Link to", page_names, index=1)
            add_link = st.form_submit_button("↗ Add directed link", use_container_width=True)

            if add_link:
                if source == target:
                    st.warning("Choose two different pages.")
                elif graph.has_edge(source, target):
                    st.info("That link already exists.")
                else:
                    graph.add_edge(source, target)
                    st.success(f"Added {source} → {target}.")

    st.divider()
    st.caption("Hub = points to useful pages")
    st.caption("Authority = receives links from useful hubs")


try:
    hubs, authorities = calculate_hits(graph)
except nx.PowerIterationFailedConvergence:
    st.error("HITS did not converge. Try adding a different link.")
    st.stop()


results = pd.DataFrame(
    {
        "Page": list(graph.nodes),
        "Hub Score": [hubs[page] for page in graph.nodes],
        "Authority Score": [authorities[page] for page in graph.nodes],
    }
)

top_hub = max(hubs, key=hubs.get) if hubs else "N/A"
top_authority = max(authorities, key=authorities.get) if authorities else "N/A"

metric_columns = st.columns(4)
metric_columns[0].metric("📄 Pages", graph.number_of_nodes())
metric_columns[1].metric("🔗 Links", graph.number_of_edges())
metric_columns[2].metric("🧭 Top hub", top_hub)
metric_columns[3].metric("🏆 Top authority", top_authority)


def score_card(label, page, score, detail):
    return f"""
    <div class="score-card">
        <div class="score-label">{label}</div>
        <div class="score-value">{html.escape(str(page))}</div>
        <div class="score-detail">{detail}: {score:.5f}</div>
    </div>
    """


hub_score = hubs[top_hub] if top_hub in hubs else 0
authority_score = authorities[top_authority] if top_authority in authorities else 0

hub_column, authority_column = st.columns(2)
with hub_column:
    st.markdown(
        score_card("✨ Strongest hub", top_hub, hub_score, "Hub score"),
        unsafe_allow_html=True,
    )
with authority_column:
    st.markdown(
        score_card("💎 Strongest authority", top_authority, authority_score, "Authority score"),
        unsafe_allow_html=True,
    )


st.subheader("🕸️ Explore the network")
st.caption("Node size represents hub score; node color represents authority score. Hover over a node for details.")


positions = nx.spring_layout(graph, seed=42, k=1.2 / math.sqrt(max(graph.number_of_nodes(), 1)))
edge_x = []
edge_y = []
annotations = []

for source, target in graph.edges:
    x1, y1 = positions[source]
    x2, y2 = positions[target]
    edge_x.extend([x1, x2, None])
    edge_y.extend([y1, y2, None])

    annotations.append(
        {
            "x": x1 + 0.82 * (x2 - x1),
            "y": y1 + 0.82 * (y2 - y1),
            "ax": x1 + 0.65 * (x2 - x1),
            "ay": y1 + 0.65 * (y2 - y1),
            "xref": "x",
            "yref": "y",
            "axref": "x",
            "ayref": "y",
            "showarrow": True,
            "arrowhead": 3,
            "arrowsize": 1.1,
            "arrowwidth": 1.3,
            "arrowcolor": "rgba(133, 190, 230, 0.72)",
        }
    )

edge_trace = go.Scatter(
    x=edge_x,
    y=edge_y,
    mode="lines",
    line={"width": 1.2, "color": "rgba(110, 160, 205, 0.42)"},
    hoverinfo="skip",
)

node_names = list(graph.nodes)
node_x = [positions[page][0] for page in node_names]
node_y = [positions[page][1] for page in node_names]
max_hub_score = max(hubs.values(), default=0)

node_sizes = [
    25 + 40 * hubs[page] / max_hub_score if max_hub_score else 25
    for page in node_names
]
hover_text = [
    (
        f"<b>{html.escape(page)}</b>"
        f"<br>Hub score: {hubs[page]:.5f}"
        f"<br>Authority score: {authorities[page]:.5f}"
    )
    for page in node_names
]

glow_trace = go.Scatter(
    x=node_x,
    y=node_y,
    mode="markers",
    marker={
        "size": [size + 16 for size in node_sizes],
        "color": "#42cfff",
        "opacity": 0.12,
    },
    hoverinfo="skip",
)

node_trace = go.Scatter(
    x=node_x,
    y=node_y,
    mode="markers+text",
    text=[html.escape(page) for page in node_names],
    textposition="top center",
    textfont={"size": 11, "color": "#eaf5ff"},
    hovertext=hover_text,
    hoverinfo="text",
    marker={
        "size": node_sizes,
        "color": [authorities[page] for page in node_names],
        "colorscale": "Turbo",
        "showscale": True,
        "colorbar": {
            "title": {"text": "Authority", "font": {"color": "#d8eaff"}},
            "tickfont": {"color": "#d8eaff"},
            "outlinewidth": 0,
        },
        "line": {"width": 1.5, "color": "#c6f4ff"},
    },
)

figure = go.Figure(data=[edge_trace, glow_trace, node_trace])
figure.update_layout(
    height=610,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font={"color": "#eaf5ff"},
    showlegend=False,
    margin={"l": 10, "r": 30, "t": 15, "b": 10},
    hovermode="closest",
    annotations=annotations,
    xaxis={"visible": False, "showgrid": False, "zeroline": False},
    yaxis={"visible": False, "showgrid": False, "zeroline": False},
    dragmode="pan",
    uirevision="hits-network",
)

st.plotly_chart(figure, use_container_width=True, config={"displayModeBar": True})


rankings_tab, links_tab, scores_tab = st.tabs(
    ["🏅 Rankings", "🔗 Network links", "📊 All scores"]
)

with rankings_tab:
    hub_column, authority_column = st.columns(2)

    with hub_column:
        st.markdown("#### ✨ Top hubs")
        st.dataframe(
            results.nlargest(5, "Hub Score")[["Page", "Hub Score"]].style.format(
                {"Hub Score": "{:.5f}"}
            ),
            use_container_width=True,
            hide_index=True,
        )

    with authority_column:
        st.markdown("#### 💎 Top authorities")
        st.dataframe(
            results.nlargest(5, "Authority Score")[["Page", "Authority Score"]].style.format(
                {"Authority Score": "{:.5f}"}
            ),
            use_container_width=True,
            hide_index=True,
        )

with links_tab:
    links = pd.DataFrame(list(graph.edges), columns=["From page", "To page"])
    st.dataframe(links, use_container_width=True, hide_index=True)

with scores_tab:
    st.dataframe(
        results.sort_values("Authority Score", ascending=False).style.format(
            {"Hub Score": "{:.5f}", "Authority Score": "{:.5f}"}
        ),
        use_container_width=True,
        hide_index=True,
    )


csv_data = results.to_csv(index=False).encode("utf-8")
st.download_button(
    "⬇️ Download scores as CSV",
    data=csv_data,
    file_name="hits_scores.csv",
    mime="text/csv",
)

st.caption(
    "Scores are relative to the network shown. A hub links to useful authorities; "
    "an authority is linked by useful hubs."
)