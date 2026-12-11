import marimo

__generated_with = "0.25.1"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.Html("""
    <div style="background:#173B56;color:white;text-align:center;padding:12px;letter-spacing:3px;font-size:11px;">HANDCRAFTED COASTAL ART · INSPIRED BY NANTUCKET</div>
    <div id="home" style="text-align:center; padding:30px 0;
                background-color:#FAF8F3;">

        <p style="color:#788D9C; letter-spacing:5px;
                  font-size:12px;">
            COASTAL ART & DESIGN
        </p>

        <h1 style="font-family:Georgia; font-size:52px;
                   color:#173B56; margin:10px;">
            Nantucket Shells
        </h1>

        <p style="font-family:Georgia; font-size:18px;
                  color:#657786; font-style:italic;">
            A little piece of the coast, brought home.
        </p>

        <hr style="width:80px; border:1px solid #B5A48B;
                   margin:25px auto;">
    <p style="font-size:12px;letter-spacing:2px;"><a href="#our-story">OUR STORY</a> &nbsp; · &nbsp; <a href="#collection">COLLECTION</a> &nbsp; · &nbsp; <a href="#contact">CONTACT</a></p>
    </div>
    """)
    return

@app.cell
def _(mo):
    mo.hstack([
        mo.video(
    src="videos/featured.mov",
    width=600,
    height=600
),

        mo.Html("""
        <div style="background:#E8EFF1;
                    padding:65px 45px;
                    text-align:center;">

            <p style="color:#657786;
                      letter-spacing:4px;
                      font-size:12px;">
                THE ART OF COASTAL LIVING
            </p>

            <h2 style="font-family:Georgia,serif;
                       font-weight:normal;
                       color:#173B56;
                       font-size:48px;
                       line-height:1.2;">
                Inspired by the Coast.
            </h2>

            <hr style="width:60px;
                       border:1px solid #B5A48B;
                       margin:25px auto;">

            <p style="color:#657786;
                      font-family:Georgia,serif;
                      font-size:18px;
                      line-height:1.9;">
                Discover the beauty of Nantucket through
                hand-painted seashells, thoughtfully
                transformed into framed works of art.
                A timeless touch of coastal charm
                for your home.
            </p>

            <p style="color:#173B56; font-style:italic; font-family:Georgia;">
                Hand-painted. Uniquely crafted. Coastal inspired.
            </p>

        </div>
        """)
    ], widths="equal", align="center", gap=4)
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
    mo.hstack([
        mo.Html("""
        <div id="our-story" style="padding:30px; background-color:#FAF8F3;">

            <p style="color:#788D9C; letter-spacing:3px;
                      font-size:12px;">
                THE STORY BEHIND THE SHELLS
            </p>

            <h2 style="font-family:Georgia; font-size:36px;
                       color:#173B56;">
                Our Story
            </h2>

            <p style="color:#657786; font-size:16px;
                      line-height:1.8;">
                Nantucket Shells was born from a lifelong
                love of art and a special connection to
                Nantucket. For nearly 15 years, our family
                has been visiting the island, spending
                countless moments exploring its beaches
                and collecting seashells along the shoreline.
            </p>

            <p style="color:#657786; font-size:16px;
                      line-height:1.8;">
                Combining a passion for creativity with
                a love for Nantucket, these coastal treasures
                are transformed into individually hand-painted
                and thoughtfully framed pieces of art.
            </p>

            <p style="font-family:Georgia; color:#173B56;
                      font-style:italic;">
                From the shores of Nantucket to your home.
            </p>

        </div>
        """),
        mo.image(
            src="Images/collection.jpeg",
            width=500
        )
    ], widths="equal", align="center", gap=4)
    return
@app.cell
def _(mo):
    mo.Html("""
    <div id="collection" style="text-align:center; padding:30px;
                background-color:#FAF8F3;">
        <h2 style="font-family:Georgia; font-size:36px;
                   color:#173B56;">
            Shop the Collection
        </h2>
        <p style="color:#657786; font-size:16px;">
            Find the perfect piece of coastal charm for your home.
        </p>
        <hr style="width:60px; border:1px solid #B5A48B;
                   margin:20px auto;">
    </div>
    """)
    return
@app.cell
def _(mo):
    mo.Html("""
    <div style="background-color:#FAF8F3; padding:25px;
                text-align:center;">

        <p style="color:#788D9C; letter-spacing:3px;
                  font-size:12px;">
            YOUR PERSONAL SHOPPING ASSISTANT
        </p>

        <h2 style="font-family:Georgia; color:#173B56;
                   font-size:30px;">
            Find Your Perfect Piece
        </h2>

        <p style="color:#657786; font-size:16px;">
            Not sure which artwork is right for you?
            Describe what you are looking for and let
            our AI assistant help you discover your
            perfect coastal treasure.
        </p>

    </div>
    """)
    return
@app.cell
def _(mo):
    shopping_request = mo.ui.text_area(
        placeholder="I am looking for pink artwork under $200...",
        label="Describe your ideal artwork",
        full_width=True
    )

    search_button = mo.ui.run_button(
        label="Find My Artwork"
    )

    mo.vstack([
        mo.Html("""
        <div style="background-color:#E8F0F4;
                    padding:30px;
                    text-align:center;">

            <p style="font-size:11px;
                      letter-spacing:3px;
                      color:#657786;">
                YOUR PERSONAL ART SHOPPING ASSISTANT
            </p>

            <h2 style="font-family:Georgia;
                       font-weight:normal;
                       color:#173B56;
                       font-size:30px;">
                Let Us Find Your Perfect Piece
            </h2>

            <p style="color:#657786;
                      font-size:16px;
                      line-height:1.7;">
                Tell us what colors you love and how much
                you would like to spend. Our AI shopping
                assistant will find artwork from our
                collection that matches your preferences.
            </p>

            <p style="font-family:Georgia;
                      color:#173B56;
                      font-size:16px;">
                <i>Not sure where to start? Try one of these:</i>
            </p>

            <p style="color:#657786; font-size:14px;">
                "I love pink artwork under $200."
            </p>

            <p style="color:#657786; font-size:14px;">
                "Show me artwork with navy blue."
            </p>

            <p style="color:#657786; font-size:14px;">
                "Find me something with gold accents under $250."
            </p>

        </div>
        """),

        shopping_request,
        search_button

    ], gap=3)

    return shopping_request, search_button
@app.cell
def _():
    import os
    import json
    from openai import OpenAI

    client = OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=os.getenv("OPENROUTER_API_KEY", "").strip() or "missing-key"
    )

    return client, json
@app.cell
def _(mo, client, json, shopping_request, search_button):
    ai_preferences = None
    _message = ""

    if search_button.value and shopping_request.value.strip():
        try:
            response = client.chat.completions.create(
                model="openrouter/auto",
                messages=[
                    {
                        "role": "system",
                        "content": """
                        You are a shopping assistant for
                        Nantucket Shells, a coastal artwork boutique.

                        Extract the customer's preferred color
                        and maximum budget.

                        Available colors:
                        pink, light blue, navy blue, blue,
                        green, seafoam green, turquoise,
                        gold, white, cream.

                        If no color is specified, use "all".
                        If no budget is specified, use 250.

                        Return only valid JSON in this format:
                        {"color": "pink", "budget": 200}
                        """
                    },
                    {
                        "role": "user",
                        "content": shopping_request.value
                    }
                ],
                temperature=0
            )

            _raw = response.choices[0].message.content.strip()
            if _raw.startswith("```"):
                _raw = _raw.split("\n", 1)[1].rsplit("```", 1)[0].strip()
            _parsed = json.loads(_raw)
            _color = str(_parsed["color"]).strip().lower()
            _budget = float(_parsed["budget"])
            if _color not in {"all", "pink", "light blue", "navy blue", "blue",
                              "green", "seafoam green", "turquoise", "gold", "white", "cream"}:
                raise ValueError("Unsupported color")
            if not 0 <= _budget < float("inf"):
                raise ValueError("Invalid budget")
            ai_preferences = {"color": _color, "budget": _budget}
            _message = (
                f"**Preferred color:** {_color.title()}  \\n"
                f"**Maximum budget:** ${_budget:,.0f}"
            )
        except Exception as e:
            print("AI Error:", type(e).__name__)
            _message = "Unable to process your request. Please try again."

    mo.md(_message)

    return (ai_preferences,)
@app.cell
def _(ai_preferences, con):
    ai_artworks = []

    if ai_preferences is not None:
        ai_artworks = con.execute("""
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
                AND (? = 'all' OR c.color_name = ?)
            ORDER BY p.product_name
        """, [
            ai_preferences["budget"],
            ai_preferences["color"].lower(),
            ai_preferences["color"].lower()
        ]).fetchall()

    return (ai_artworks,)


@app.cell
def _(ai_artworks, ai_preferences, mo):
    from urllib.parse import quote

    ai_cards = [
        mo.vstack([
            mo.image(
                src=item[3],
                width=320,
                height=400,
                style={
                    "object-fit": "contain",
                    "background-color": "#FAF8F3"
                }
            ),

            mo.Html(f"""
            <div style="text-align:center;
                        padding:25px 15px;
                        background-color:#FAF8F3;
                        border-top:2px solid #B5A48B;
                        min-height:320px;
                        box-sizing:border-box;">

                <p style="color:#788D9C;
                          font-size:10px;
                          letter-spacing:3px;">
                    SELECTED FOR YOU
                </p>

                <h3 style="font-family:Georgia;
                           font-weight:normal;
                           color:#173B56;
                           font-size:26px;
                           margin:12px 0;">
                    {item[0]}
                </h3>

                <p style="color:#657786;
                          font-size:15px;
                          line-height:1.7;
                          min-height:85px;">
                    {item[1]}
                </p>

                <p style="font-family:Georgia;
                          color:#173B56;
                          font-size:23px;">
                    ${item[2]:,.0f}
                </p>

                <a href="mailto:1johnson.jackie@gmail.com?subject={quote('Purchase Inquiry - ' + item[0])}&amp;body={quote(f'Hi Jackie! I am interested in purchasing {item[0]} (${item[2]:,.0f}). Is this piece still available? Thank you!')}"
                   style="display:inline-block;
                          border:1px solid #173B56;
                          color:#173B56;
                          padding:12px 24px;
                          text-decoration:none;
                          font-size:11px;
                          letter-spacing:2px;">
                    INQUIRE TO PURCHASE
                </a>

            </div>
            """)
        ], align="center", gap=1)
        for item in ai_artworks
    ]

    mo.vstack([
        mo.Html("""
        <div style="text-align:center;
                    padding:25px;
                    background-color:#FAF8F3;">

            <h2 style="font-family:Georgia;
                       font-weight:normal;
                       color:#173B56;
                       font-size:30px;">
                Your Personalized Recommendations
            </h2>

            <p style="color:#657786;">
                Discover pieces from our collection
                selected to match your preferences.
            </p>

        </div>
        """),

        mo.md(f"**{len(ai_artworks)} matching pieces**"),

        mo.vstack([
            mo.hstack(
                ai_cards[i:i+3],
                widths="equal",
                align="start",
                gap=3
            )
            for i in range(0, len(ai_cards), 3)
        ], gap=5)

        if ai_cards else mo.md(
            "No artwork matches your preferences. "
            "Try another color or a different budget."
        )

    ], gap=3) if ai_preferences is not None else mo.md("")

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
    product_cards = [
        mo.vstack([
            mo.image(
    src=artwork[3],
    width=320,
    height=400,
    style={
        "object-fit": "contain",
        "background-color": "#FAF8F3"
    }
),

            mo.Html(f"""
            <div style="text-align:center;
            padding:25px 15px;
            background-color:#FAF8F3;
            border-top:2px solid #B5A48B;
            min-height:320px;
            box-sizing:border-box;">

                <p style="color:#788D9C;
                          font-size:10px;
                          letter-spacing:3px;">
                    HANDCRAFTED COASTAL ART
                </p>

                <h3 style="font-family:Georgia;
                           font-weight:normal;
                           color:#173B56;
                           font-size:26px;
                           margin:12px 0;">
                    {artwork[0]}
                </h3>

                <p style="color:#657786;
                          font-size:15px;
                          line-height:1.7;
                          min-height:85px;">
                    {artwork[1]}
                </p>

                <p style="font-family:Georgia;
                          color:#173B56;
                          font-size:23px;">
                    ${artwork[2]:,.0f}
                </p>

                <a href="mailto:1johnson.jackie@gmail.com?subject=Purchase%20Inquiry%20-%20{artwork[0]}&amp;body=Hi%20Jackie!%0A%0AI%20am%20interested%20in%20purchasing%20{artwork[0]}%20(${artwork[2]:,.0f}).%20Is%20this%20piece%20still%20available?%0A%0AThank%20you!"
                   style="display:inline-block;
                          border:1px solid #173B56;
                          color:#173B56;
                          padding:12px 24px;
                          text-decoration:none;
                          font-size:11px;
                          letter-spacing:2px;">
                    INQUIRE TO PURCHASE
                </a>

            </div>
            """)
        ], align="center", gap=1)
        for artwork in artworks
    ]

    mo.vstack([
        mo.md(f"**{len(artworks)} pieces in the collection**"),

        mo.vstack([
            mo.hstack(
                product_cards[i:i+3],
                widths="equal",
                align="start",
                gap=3
            )
            for i in range(0, len(product_cards), 3)
        ], gap=5)

    ]) if product_cards else mo.md(
        "No artwork matches your preferences. "
        "Please try adjusting your color or budget."
    )
    return
@app.cell
def _(mo):
    mo.Html("""
    <div id="contact" style="background-color:#FAF8F3;
                text-align:center; padding:45px 25px;
                margin-top:30px;">

        <p style="color:#788D9C; letter-spacing:4px;
                  font-size:12px;">
            LET'S CONNECT
        </p>

        <h2 style="font-family:Georgia; color:#173B56;
                   font-size:36px;">
            Bring the Coast Home
        </h2>

        <p style="color:#657786; font-size:16px;
                  line-height:1.8;">
            Interested in a piece from our collection
            or looking for something special?
            We'd love to hear from you!
        </p>

        <a href="https://www.instagram.com/nantucketshells/"
           target="_blank"
           rel="noopener noreferrer"
           style="display:inline-block;
                  background-color:#173B56;
                  color:white;
                  padding:14px 30px;
                  text-decoration:none;
                  border-radius:4px;
                  margin:20px;">
            Follow Us on Instagram
        </a>

        <p style="color:#657786;">
            @nantucketshells
        </p>

        <hr style="width:80px; border:1px solid #B5A48B;
                   margin:30px auto;">

        <p style="color:#788D9C; font-size:11px;
                  letter-spacing:3px;">
            NANTUCKET SHELLS · HANDCRAFTED WITH LOVE
        </p>

    </div>
    """)
    return

@app.cell
def _(con, mo):
    # Calculate the answer using SQL
    sql_count = con.execute("""
        SELECT COUNT(DISTINCT p.product_id)
        FROM products p
        JOIN product_colors pc
            ON p.product_id = pc.product_id
        JOIN colors c
            ON pc.color_id = c.color_id
        WHERE c.color_name = 'pink'
            AND p.price <= 200
    """).fetchone()[0]

    # Load each table separately
    check_products = con.execute(
        "SELECT product_id, price FROM products"
    ).fetchall()

    check_colors = con.execute(
        "SELECT color_id, color_name FROM colors"
    ).fetchall()

    check_connections = con.execute(
        "SELECT product_id, color_id FROM product_colors"
    ).fetchall()

    # Independently calculate the answer using Python
    pink_ids = {
        c[0] for c in check_colors
        if c[1] == "pink"
    }

    pink_products = {
        pc[0] for pc in check_connections
        if pc[1] in pink_ids
    }

    python_count = sum(
        1 for p in check_products
        if p[0] in pink_products and p[1] <= 200
    )

    mo.accordion({
        "Database Verification": mo.md(f"""
        **Test:** Pink artwork priced at $200 or less

        **SQL result:** {sql_count}

        **Python result:** {python_count}

        **Results match:** {sql_count == python_count}
        """)
    })
    return
if __name__ == "__main__":
    app.run()