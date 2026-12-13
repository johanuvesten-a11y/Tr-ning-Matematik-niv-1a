import numpy as np
import plotly.graph_objects as go


def rita_plotly_graf(
    f,
    visa_facit=False,
    q_vis_type="vis_none",
    trace_x=None,
    trace_y=None,
    trace_alla_x=None,
):
    fig = go.Figure()
    x_plot = np.linspace(-10, 10, 400)
    y_plot = f(x_plot)
    fig.add_trace(
        go.Scatter(
            x=x_plot,
            y=y_plot,
            mode="lines",
            line=dict(color="blue", width=2),
            hoverinfo="skip",
        )
    )

    tx = (trace_x[0] if trace_x else None) if isinstance(trace_x, list) else trace_x
    ty = (trace_y[0] if trace_y else None) if isinstance(trace_y, list) else trace_y

    if visa_facit:
        if q_vis_type == "vis_find_y" and tx is not None and ty is not None:
            fig.add_trace(
                go.Scatter(
                    x=[tx, tx, 0],
                    y=[0, ty, ty],
                    mode="lines+markers",
                    line=dict(color="red", dash="dash", width=2),
                    marker=dict(size=8, color="red"),
                    showlegend=False,
                    hoverinfo="skip",
                )
            )
        elif q_vis_type == "vis_find_x" and ty is not None:
            ax_list = trace_alla_x if trace_alla_x else ([tx] if tx is not None else [])
            if ax_list:
                min_ax, max_ax = min(ax_list + [0]), max(ax_list + [0])
                fig.add_trace(
                    go.Scatter(
                        x=[min_ax, max_ax],
                        y=[ty, ty],
                        mode="lines",
                        line=dict(color="red", dash="dash", width=2),
                        showlegend=False,
                        hoverinfo="skip",
                    )
                )
                for ax_v in ax_list:
                    fig.add_trace(
                        go.Scatter(
                            x=[ax_v, ax_v],
                            y=[ty, 0],
                            mode="lines+markers",
                            line=dict(color="red", dash="dash", width=2),
                            marker=dict(size=8, color="red"),
                            showlegend=False,
                            hoverinfo="skip",
                        )
                    )

    tick_vals = [-10, -5, 5, 10]
    fig.add_trace(
        go.Scatter(
            x=tick_vals,
            y=[-0.4] * 4,
            mode="text",
            text=[str(v) for v in tick_vals],
            textposition="bottom center",
            showlegend=False,
            hoverinfo="skip",
            textfont=dict(color="black", size=14),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[-0.4] * 4,
            y=tick_vals,
            mode="text",
            text=[str(v) for v in tick_vals],
            textposition="middle left",
            showlegend=False,
            hoverinfo="skip",
            textfont=dict(color="black", size=14),
        )
    )
    fig.add_trace(
        go.Scatter(
            x=[-0.35],
            y=[-0.4],
            mode="text",
            text=["0"],
            textposition="bottom left",
            showlegend=False,
            hoverinfo="skip",
            textfont=dict(color="black", size=14),
        )
    )

    def _axel_layout(extra=None):
        cfg = dict(
            range=[-11.2, 11.4],
            dtick=5,
            zeroline=True,
            zerolinewidth=2.5,
            zerolinecolor="black",
            showgrid=True,
            gridwidth=1.5,
            gridcolor="#cccccc",
            minor=dict(dtick=1, gridwidth=1, gridcolor="#e6e6e6"),
            showticklabels=False,
            fixedrange=True,
            constrain="domain",
        )
        if extra:
            cfg.update(extra)
        return cfg

    pil_inst = dict(
        showarrow=True, arrowhead=2, arrowsize=1, arrowwidth=2, arrowcolor="black"
    )
    fig.update_layout(
        xaxis=_axel_layout(),
        yaxis=_axel_layout(dict(scaleanchor="x", scaleratio=1)),
        showlegend=False,
        margin=dict(l=20, r=20, t=20, b=20),
        height=550,
        plot_bgcolor="white",
        hovermode=False,
        dragmode=False,
        annotations=[
            dict(x=11.0, y=0, ax=9.8, ay=0, xref="x", yref="y", axref="x", ayref="y", **pil_inst),
            dict(x=10.8, y=-0.7, text="<b>x</b>", showarrow=False, xref="x", yref="y", font=dict(size=16, color="black")),
            dict(x=0, y=11.0, ax=0, ay=9.8, xref="x", yref="y", axref="x", ayref="y", **pil_inst),
            dict(x=-0.7, y=10.8, text="<b>y</b>", showarrow=False, xref="x", yref="y", font=dict(size=16, color="black")),
        ],
    )
    return fig


def rita_traddiagram(grenar, farg1, farg2, farg3=None):
    """
    Ritar ett träddiagram i två steg.
    - 2 utfall (farg3=None): lodrätt träd (6 grenar).
    - 3 utfall (farg3 angiven): liggande träd från vänster till höger (12 grenar)
      så att sannolikheterna på steg 2 aldrig krockar.
    """
    if farg3 is not None:
        return _rita_traddiagram_3(grenar, farg1, farg2, farg3)

    fig = go.Figure()
    nodes_x = [0.5, 0.25, 0.75, 0.11, 0.39, 0.61, 0.89]
    nodes_y = [1.0, 0.5, 0.5, 0.0, 0.0, 0.0, 0.0]
    edges = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]

    for i, (start, end) in enumerate(edges):
        fig.add_trace(
            go.Scatter(
                x=[nodes_x[start], nodes_x[end]],
                y=[nodes_y[start], nodes_y[end]],
                mode="lines",
                line=dict(color="#222222", width=2),
                hoverinfo="skip",
            )
        )
        if i < len(grenar):
            forskjutning = 0.54 if i < 2 else 0.58
            # Skjut ut etiketterna en aning på rad 2 för extra luft på små skärmar
            if i >= 2:
                xshift = -6 if (i % 2 == 0) else 6
            else:
                xshift = 0
            fig.add_annotation(
                x=nodes_x[start] + forskjutning * (nodes_x[end] - nodes_x[start]),
                y=nodes_y[start] + forskjutning * (nodes_y[end] - nodes_y[start]),
                text=f"<b>{grenar[i]}</b>",
                showarrow=False,
                xshift=xshift,
                font=dict(size=15, color="red" if grenar[i] == "x" else "#0056b3"),
                bgcolor="rgba(255, 255, 255, 0.94)",
                borderpad=3,
            )

    fig.add_trace(
        go.Scatter(
            x=nodes_x,
            y=nodes_y,
            mode="markers+text",
            marker=dict(size=46, color="white", line=dict(color="#222222", width=2)),
            text=[f"<b>{lbl}</b>" for lbl in ["Start", farg1, farg2, farg1, farg2, farg1, farg2]],
            textposition="middle center",
            textfont=dict(color="black", size=13),
            hoverinfo="skip",
        )
    )
    fig.add_annotation(
        x=-0.06, y=0.5, text="<b>Dragning 1</b>", showarrow=False,
        font=dict(size=14, color="gray"), xanchor="right",
    )
    fig.add_annotation(
        x=-0.06, y=0.0, text="<b>Dragning 2</b>", showarrow=False,
        font=dict(size=14, color="gray"), xanchor="right",
    )
    fig.update_layout(
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-0.38, 1.06], fixedrange=True),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-0.2, 1.15], fixedrange=True),
        margin=dict(l=10, r=10, t=10, b=10),
        height=400,
        plot_bgcolor="white",
        showlegend=False,
        hovermode=False,
        dragmode=False,
    )
    return fig


def _rita_traddiagram_3(grenar, farg1, farg2, farg3):
    """Liggande 3-grenars träddiagram (Start -> 3 utfall -> 9 utfall) utan överlapp."""
    fig = go.Figure()
    farger = [farg1, farg2, farg3]

    # Kolumn 0: Start | Kolumn 1: 3 noder | Kolumn 2: 9 slutnoder
    nodes_x = [0.0, 1.0, 1.0, 1.0] + [2.0] * 9
    nodes_y = [4.0, 7.0, 4.0, 1.0, 8.0, 7.0, 6.0, 5.0, 4.0, 3.0, 2.0, 1.0, 0.0]
    labels = ["Start"] + farger + farger * 3
    edges = [
        (0, 1), (0, 2), (0, 3),
        (1, 4), (1, 5), (1, 6),
        (2, 7), (2, 8), (2, 9),
        (3, 10), (3, 11), (3, 12),
    ]

    for i, (start, end) in enumerate(edges):
        fig.add_trace(
            go.Scatter(
                x=[nodes_x[start], nodes_x[end]],
                y=[nodes_y[start], nodes_y[end]],
                mode="lines",
                line=dict(color="#222222", width=2),
                hoverinfo="skip",
            )
        )
        if i < len(grenar):
            if i < 3:
                t = 0.54
            else:
                # Förskjut mittengrenen något åt vänster jämfört med övre/undre gren
                lokal_idx = (i - 3) % 3
                t = 0.45 if lokal_idx == 1 else 0.62
            fig.add_annotation(
                x=nodes_x[start] + t * (nodes_x[end] - nodes_x[start]),
                y=nodes_y[start] + t * (nodes_y[end] - nodes_y[start]),
                text=f"<b>{grenar[i]}</b>",
                showarrow=False,
                font=dict(size=13, color="red" if grenar[i] == "x" else "#0056b3"),
                bgcolor="rgba(255, 255, 255, 0.95)",
                borderpad=2,
            )

    fig.add_trace(
        go.Scatter(
            x=nodes_x,
            y=nodes_y,
            mode="markers+text",
            marker=dict(size=36, color="white", line=dict(color="#222222", width=2)),
            text=[f"<b>{lbl}</b>" for lbl in labels],
            textposition="middle center",
            textfont=dict(color="black", size=12),
            hoverinfo="skip",
        )
    )
    fig.add_annotation(
        x=1.0, y=8.95, text="<b>Dragning 1</b>", showarrow=False,
        font=dict(size=14, color="gray"),
    )
    fig.add_annotation(
        x=2.0, y=8.95, text="<b>Dragning 2</b>", showarrow=False,
        font=dict(size=14, color="gray"),
    )
    fig.update_layout(
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-0.28, 2.28], fixedrange=True),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, range=[-0.7, 9.5], fixedrange=True),
        margin=dict(l=10, r=10, t=10, b=10),
        height=500,
        plot_bgcolor="white",
        showlegend=False,
        hovermode=False,
        dragmode=False,
    )
    return fig


def rita_stat_graf(x, y):
    x_arr = np.asarray(x, dtype=float)
    y_arr = np.asarray(y, dtype=float)
    x_max = max(100.0, float(np.max(x_arr)) * 1.05) if x_arr.size else 100.0
    y_max = max(160.0, float(np.max(y_arr)) * 1.05) if y_arr.size else 160.0
    x_min = min(0.0, float(np.min(x_arr))) if x_arr.size else 0.0
    y_min = min(0.0, float(np.min(y_arr))) if y_arr.size else 0.0

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=x,
            y=y,
            mode="markers",
            marker=dict(size=10, color="#8B008B", opacity=0.7),
            hoverinfo="skip",
        )
    )
    fig.update_layout(
        xaxis=dict(
            range=[x_min - x_max * 0.04, x_max * 1.06],
            showticklabels=False,
            showgrid=False,
            zeroline=False,
            showline=False,
            fixedrange=True,
        ),
        yaxis=dict(
            range=[y_min - y_max * 0.04, y_max * 1.06],
            showticklabels=False,
            showgrid=False,
            zeroline=False,
            showline=False,
            fixedrange=True,
        ),
        margin=dict(l=20, r=20, t=20, b=20),
        height=450,
        plot_bgcolor="white",
        showlegend=False,
        hovermode=False,
        dragmode=False,
    )
    fig.add_annotation(
        x=x_max, y=0, xref="x", yref="y", ax=0, ay=0, axref="x", ayref="y",
        showarrow=True, arrowhead=2, arrowsize=1.5, arrowwidth=2, arrowcolor="black",
    )
    fig.add_annotation(
        x=0, y=y_max, xref="x", yref="y", ax=0, ay=0, axref="x", ayref="y",
        showarrow=True, arrowhead=2, arrowsize=1.5, arrowwidth=2, arrowcolor="black",
    )
    return fig
