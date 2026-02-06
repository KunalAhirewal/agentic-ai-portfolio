from tools import summarize_text, analyze_text

def run_agent(goal: str):
    print("\n [Agent] Goal received:", goal)
    
    print('[Agent] Step 1: Planning...')
    step = [
        "Understand the goal",
        "Analyze the text",
        "Summarize the result"
    ]
    
    for i, step in enumerate(step, 1):
        print(f"[Agent] step {i}: {step}")
        
    print("[Agent] Step 2: Execution tools... ")
    
    
    # Dummy data for demo
    sample_text = """
        Artificial Intelligence is tranforming industries by automating task,
        improve decision making, and anbling new products and service.
    """
    
    
    analysis = analyze_text(sample_text)
    summary = summarize_text(sample_text)
    
    
    return f" Analysis: {analysis}\nSummary: {summary}"