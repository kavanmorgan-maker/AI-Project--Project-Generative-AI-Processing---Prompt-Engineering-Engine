import json
from textblob import TextBlob

def prompt_engineering_simulation(feedback_text):
    """
    Prompt Engineering Layer: Simulates passing data into an LLM 
    system prompt to extract structured variables from raw text.
    """
    # Running local text analytics to mimic an LLM's classification abilities
    analysis = TextBlob(feedback_text)
    polarity = analysis.sentiment.polarity
    
    # AI System Logic & Prompt Parameter Mapping
    if polarity > 0.1:
        sentiment = "POSITIVE"
        recommended_action = "Generate automated thank-you email and log to CRM success board."
    elif polarity < -0.1:
        sentiment = "NEGATIVE"
        recommended_action = "Escalate immediately to high-priority support loop and trigger triage webhook."
    else:
        sentiment = "NEUTRAL"
        recommended_action = "Route to general operations queue for standard processing."
        
    # Structuring the AI output exactly how enterprise automated APIs expect it
    ai_structured_response = {
        "analyzed_text": feedback_text,
        "extracted_entities": {
            "sentiment_classification": sentiment,
            "confidence_score": round(abs(polarity), 2),
            "system_prompt_version": "GenAI-v4.2-Prod"
        },
        "orchestration_layer": {
            "next_step_action": recommended_action
        }
    }
    
    return ai_structured_response

def run_ai_pipeline():
    
    print("    AI & Intelligent Automation Pipeline Engine      ")
   
    
    # Raw unstructured incoming customer reviews
    incoming_data_stream = [
        "Your system is completely broken and crashed twice during our payroll run. Absolutely terrible experience.",
        "The automation portal works fine, no major issues but nothing extraordinary.",
        "Wow, this platform saved our operations team over 15 hours this week! Incredible tool."
    ]
    
    print(f"System Status: Ingesting {len(incoming_data_stream)} unparsed text objects...\n")
    
    # Process text through the AI automation framework
    for idx, raw_text in enumerate(incoming_data_stream, 1):
        print(f"🔮 Processing Job #{idx} through Generative AI Layer...")
        
        # Pass data through the prompt engine simulation
        ai_output = prompt_engineering_simulation(raw_text)
        
        # Display the beautiful structured JSON output from the AI
        print(json.dumps(ai_output, indent=4))
        print("-" * 52)

if __name__ == "__main__":
    run_ai_pipeline()