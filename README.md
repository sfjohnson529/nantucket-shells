# Nantucket Shells: An AI-Powered Coastal Art Boutique

## The Plan

**Who will use it:** For my final project, I plan to create an interactive website for my mom's business Nantucket Shells. The website will be designed for potential customers interested in purchasing hand-painted seashells and framed coastal artwork. My mom, the owner of the business, will test the website and provide feedback.

**What they choose and what they see:** Customers will be able to select their preferred colors, budget, and type of artwork or type a description of what they are looking for. The website will display matching products, including photos, prices, and descriptions.

**Which table holds real data:** The colors table will contain real data from the publicly available XKCD Color Survey dataset. This dataset contains color names and their corresponding HEX codes. I will retrieve these using Python and load them into my database.

**Which tables the answer comes from:** My database will consist of three tables, which are products, colors, and product_colors. The product_colors table will connect the products and colors tables through product IDs and color IDs, allowing customers to find artwork that matches their preferred colors.

**What the AI step does for the user:** The AI feature will act as a personalized shopping assistant that allows customers to describe what they are looking for in their own words. The AI will interpret these descriptions and convert them into search filters that will be used to retrieve relevant products from the database.

## How to use it

**Live Website:** [Nantucket Shells](https://nantucket-shells.onrender.com)

Customers can browse the collection of hand-painted, framed seashell artwork and filter products based on their preferred color and maximum budget. Customers can also use the AI shopping assistant to describe what they are looking for in their own words and receive personalized recommendations. Once customers find a piece they like, they can click "Inquire to Purchase" to open an email directly to the business owner.

**Walkthrough Video:** 
Recording link: https://babson.webex.com/babson/ldr.php?RCID=d9480561dda62fd21d6f648569d975f1 

## The person who tried it

The person I selected to test my website was my mom, the owner of Nantucket Shells. Since I created this website specifically for her business, I wanted to make sure that it reflected her brand and was easy for potential customers to navigate.

Feedback from her testing includes:

- The website should have a clean, coastal aesthetic that reflects the Nantucket Shells brand.
- The artwork photographs should be large enough for customers to see the details of each piece.
- Customers should be able to contact her directly through email to inquire about purchasing artwork.
- The website should focus exclusively on framed artwork rather than individual seashells.
- The shopping experience should be simple enough for customers who may not be familiar with AI technology.

These considerations are reflected in my final website through a coastal color palette, consistent artwork photographs, personalized email purchase buttons, and example searches that help customers understand how to use the AI shopping assistant.

## How I know these numbers are right

To verify that my database is returning accurate results, I calculated the number of pieces of artwork containing pink that are priced at $200 or less using two different methods.

First, I used a SQL query that joins the products, colors, and product_colors tables. I then independently calculated the same result using Python by retrieving the three tables separately and identifying which products met both conditions.

Both methods returned two pieces of artwork: Coastal Garden and Pink Sand. The verification check is displayed at the bottom of the website and confirms that the SQL and Python results match.

## Your SQL join and your AI step

**SQL Join**
https://github.com/sfjohnson529/nantucket-shells/blob/e98956eececb43ff7bb6f79fdbb9f8783e445c55/app.py#L203-L223 

My SQL query joins the products, product_colors, and colors tables using product IDs and color IDs. This allows customers to search for artwork based on color even though individual products can contain multiple colors. The query also uses parameter placeholders to filter products based on the customer's selected color and maximum budget.

**AI Step**
https://github.com/sfjohnson529/nantucket-shells/blob/e98956eececb43ff7bb6f79fdbb9f8783e445c55/app.py#L392-L452

The AI shopping assistant uses OpenRouter to interpret a customer's description of their ideal artwork. The AI converts the description into structured information containing a preferred color and maximum budget. These values are then passed into a SQL query to retrieve matching products from the database.

For example, if a customer types "I love pink artwork under $200," the AI identifies pink as the preferred color and $200 as the maximum budget. The database then returns Coastal Garden and Pink Sand.

The AI does not generate products or prices. Instead, it helps customers search the existing database in a more personalized and convenient way.

**Source Code:** [app.py](https://github.com/sfjohnson529/nantucket-shells/blob/main/app.py)

## The verification question

**Database Verification code:** https://github.com/sfjohnson529/nantucket-shells/blob/e98956eececb43ff7bb6f79fdbb9f8783e445c55/app.py#L647-L701

To verify the accuracy of the AI shopping assistant, I tested several different customer requests and compared the recommendations with the actual products in my database.

For example, I searched for pink artwork under $200 and confirmed that both recommended products contained pink and were priced at $175. I also tested a request for artwork under $100 and confirmed that the website returned no matching products.

I added validation to ensure that the AI returns a supported color and a valid budget before those values are passed into the SQL query. This helps prevent invalid AI responses from producing inaccurate recommendations.

## Going further

I wanted to go beyond creating a basic interactive notebook and develop a website that my mom could realistically use for her business.

I incorporated her actual artwork photographs, a featured video, personalized branding, an Our Story section, and a link to her business's Instagram account. I also created personalized purchase inquiry buttons that automatically populate an email with the selected artwork's name and price.

During the development process, I adjusted my original plan to focus exclusively on framed coastal artwork because these are the products my mom currently sells. Therefore, customers can filter by color and budget rather than artwork type.

Finally, I deployed the website using Render so that potential customers can access it without downloading any software or running Python themselves. My goal was to create something that not only demonstrates the technical skills I learned throughout this course but also provides real value to my mom's business.