import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium", layout_file="layouts/app.grid.json")


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell
def _(mo):
    mo.md("""
    # Nantucket Shells
    """)
    return


@app.cell
def _(mo):
    mo.video(src="videos/featured.mov")
    return


@app.cell
def _():
    import duckdb

    con = duckdb.connect("nantucket.duckdb", read_only=True)
    return (con,)


@app.cell
def _(budget_filter, color_filter, con):
    artworks = con.execute("""
        SELECT DISTINCT
            p.product_name,
            p.description,
            p.price,
            p.image_url
        FROM products p
        JOIN product_colors pc
            ON p.product_id = pc.product_id
        JOIN colors c
            ON pc.color_id = c.color_id
        WHERE p.price <= ?
            AND (? = 'All Colors' OR c.color_name = ?)
        ORDER BY p.product_name
    """, [
        budget_filter.value,
        color_filter.value,
        color_filter.value.lower()
    ]).fetchall()
    return (artworks,)


@app.cell
def _(mo):
    mo.md("""
    ## Shop the Collection
    """)
    return


@app.cell
def _(mo):
    color_filter = mo.ui.dropdown(
        options=[
            "All Colors",
            "Pink",
            "Light Blue",
            "Navy Blue",
            "Blue",
            "Green",
            "Seafoam Green",
            "Turquoise",
            "Gold",
            "White",
            "Cream"
        ],
        value="All Colors",
        label="Choose your preferred color"
    )

    color_filter
    return (color_filter,)


@app.cell
def _(mo):
    budget_filter = mo.ui.slider(
        start=175,
        stop=250,
        step=25,
        value=250,
        label="Maximum Budget ($)",
        show_value=True
    )

    budget_filter
    return (budget_filter,)


@app.cell
def _(artworks, mo):
    mo.vstack([
        mo.hstack([
            mo.image(src=artwork[3], width=280),
            mo.md(f"""
    ### {artwork[0]}

    {artwork[1]}

    **${artwork[2]:,.0f}**
            """)
        ], justify="start", align="center")
        for artwork in artworks
    ], gap=2)
    return


if __name__ == "__main__":
    app.run()
