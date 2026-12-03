# Your project's name
Nantucket Shells: An AI-Powered Coastal Art Boutique
## The Plan
Who will use it: For my final project, I plan to create an interactive website for my mom's business Nantucket Shells. The website will be designed for potential customers interested in purchasing hand-painted seashells and framed coastal artwork. My mom, the owner of the business, will test the website and provide feedback. 
What they choose and what they see: Customers will be able to select their preferred colors, budget, and type of artwork or type a description of what they are looking for. The website will display matching products, including photos, prices, and descriptions. 
Which table holds real data: The colors table will contain real data from the publicly available XKCD Color Survey dataset. This dataset contains color names and their corresponding HEX codes. I will retrieve these using Python and load into my dataset. 
Which tables the answer come from: My database will consist of three tables which are products, colors, and product_colors. The product_colors table will connect the products and colors tables through product IDs and color IDs, allowing customers to find artwork that matches their preferred colors. 
What the AI step does for the user: The AI feature will act as a personalized shopping assistant that allows customers to describe what they are looking for in their own words. The AI will interpret these descriptions and convert them into search filters that will be used to retrieve relevant products from the database. 
Write your plan here and commit it before any code.

## How to use it

1. Open this folder in a terminal.
2. `uv sync`
3. `uv run marimo run <your-notebook>.py`, with the path to your notebook in place of `<your-notebook>.py`, angle brackets included.
