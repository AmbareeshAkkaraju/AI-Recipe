import gradio as gr
from transformers import pipeline

# Load a text generation model from Hugging Face
generator = pipeline("text-generation", model="gpt2")

def generate_recipe(ingredients, cuisine="Any", diet="None"):
    prompt = f"Create a {diet} {cuisine} recipe using the following ingredients: {ingredients}. Provide step-by-step instructions."
    
    recipe = generator(prompt, max_length=250, do_sample=True, temperature=0.7)[0]['generated_text']
    
    return recipe

# Gradio UI
with gr.Blocks() as demo:
    gr.Markdown("# 🍳 AI Recipe Generator")
    gr.Markdown("Enter your ingredients and get a delicious recipe instantly!")

    with gr.Row():
        ingredients = gr.Textbox(label="Ingredients (comma separated)", placeholder="chicken, rice, onion, garlic")
    
    with gr.Row():
        cuisine = gr.Dropdown(["Any", "Indian", "Italian", "Chinese", "Mexican"], label="Cuisine")
        diet = gr.Dropdown(["None", "Vegetarian", "Vegan", "Keto"], label="Diet Preference")
    
    generate_btn = gr.Button("Generate Recipe 🍲")
    output = gr.Textbox(label="Generated Recipe", lines=12)

    generate_btn.click(generate_recipe, inputs=[ingredients, cuisine, diet], outputs=output)

# Launch app
demo.launch()
