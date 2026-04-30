print("=" * 40)
print("🚀 AGENTFORGE - SMART AI PLANNER")
print("=" * 40)


def generate_plan(user_input, category):
    user_input = user_input.lower()

    if category == "youtube":
        return f"""
🚀 AgentForge Plan for: {user_input}

🎯 Category: YouTube

📌 Steps:
1. Choose a niche (tech, vlog, education, etc.)
2. Define your target audience
3. Create 5 video ideas
4. Record your first video (simple setup)
5. Upload consistently

🛠 Tools:
- Canva (thumbnails)
- CapCut / Premiere Pro (editing)
- YouTube Studio

💡 Tip:
Consistency beats perfection.
"""

    elif category == "business":
        return f"""
🚀 AgentForge Plan for: {user_input}

🎯 Category: Business

📌 Steps:
1. Identify a real problem to solve
2. Research market demand
3. Build a small MVP (minimum version)
4. Get your first customers
5. Improve based on feedback

🛠 Tools:
- Google Forms (feedback)
- Instagram / WhatsApp (marketing)
- Notion (planning)

💡 Tip:
Start small, scale fast.
"""

    else:
        return f"""
🚀 AgentForge Plan for: {user_input}

🎯 Category: General

📌 Steps:
1. Define your goal clearly
2. Break it into small steps
3. Start execution immediately
4. Track your progress
5. Improve continuously

💡 Tip:
Action creates clarity.
"""


def run_agent():
    print("\nBuild fast. Act smart.\n")

    print("🤖 Welcome to AgentForge")
    user_input = input("👉 Aap kya karna chahte ho? ")

    print("\nSelect category:")
    print("1. YouTube")
    print("2. Business")
    print("3. General")

    choice = input("👉 Enter choice (1/2/3): ")

    if choice == "1":
        category = "youtube"
    elif choice == "2":
        category = "business"
    else:
        category = "general"

    result = generate_plan(user_input, category)

    print("\n" + result)

    again = input("\n👉 Do you want another plan? (yes/no): ")

    if again.lower() == "yes":
        run_agent()
    else:
        print("\n👋 Exiting AgentForge. Keep building!")


if __name__ == "__main__":
    run_agent()