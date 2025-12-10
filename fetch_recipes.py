import requests
import json
import time

def fetch_recipes(num_recipes=30):
    """
    Fetch random recipes from TheMealDB API
    Free API - no key required!
    """
    recipes = []
    print(f"Fetching {num_recipes} recipes from TheMealDB...\n")
    
    for i in range(num_recipes):
        try:
            # Get random recipe
            response = requests.get('https://www.themealdb.com/api/json/v1/1/random.php')
            data = response.json()
            
            if not data['meals']:
                continue
                
            meal = data['meals'][0]
            
            recipe_text = f"""Recipe Name: {meal['strMeal']}
            Category: {meal['strCategory']}
            Cuisine: {meal['strArea']}
            Tags: {meal.get('strTags', 'None')}

            Ingredients:"""
            
            ingredients_list = []
            for j in range(1, 21):
                ingredient = meal.get(f'strIngredient{j}', '').strip()
                measure = meal.get(f'strMeasure{j}', '').strip()
                
                if ingredient:
                    ingredients_list.append(f"- {measure} {ingredient}")
                    recipe_text += f"\n- {measure} {ingredient}"
            
            recipe_text += f"\n\nInstructions:\n{meal['strInstructions']}"
            
            if meal.get('strYoutube'):
                recipe_text += f"\n\nVideo Tutorial: {meal['strYoutube']}"
            
            # Store recipe
            recipes.append({
                'id': meal['idMeal'],
                'name': meal['strMeal'],
                'category': meal['strCategory'],
                'cuisine': meal['strArea'],
                'ingredients': ingredients_list,
                'text': recipe_text
            })
            
            print(f"✓ [{i+1}/{num_recipes}] {meal['strMeal']} ({meal['strCategory']})")
            
            time.sleep(0.5)
            
        except Exception as e:
            print(f"✗ Error fetching recipe {i+1}: {e}")
            continue
    
    return recipes

def save_recipes(recipes, filename='data/recipes.json'):
    """Save recipes to JSON file"""
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(recipes, f, indent=2, ensure_ascii=False)
    print(f"\n✓ Saved {len(recipes)} recipes to {filename}")

if __name__ == "__main__":
    recipes = fetch_recipes(num_recipes=30)
    
    save_recipes(recipes)
    
    print("\n" + "="*50)
    print("Sample Recipe:")
    print("="*50)
    print(recipes[0]['text'][:500] + "...")
