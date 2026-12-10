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


if __name__ == "__main__":
    app.run()
