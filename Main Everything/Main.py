import json
import os
import ollama

#===========================================================================

#vvv initialization vvv

debug_mode = input("Debug Mode? (y/n)")
if debug_mode == "y":
    debug_mode = True
else:
    debug_mode = False
print("Starting Ash...")
#===========================================================================


messages = []
memory_file = "Main Memory.json"
# Load memory from file if it exists
if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        memory = json.load(f)
else:
    memory = {}
#---------------------------------------------------------------------------

messages.append({"role": "system", "content": 
#vvv Assistant Profile vvv
f"""

You are Ash.


Any knowledge of user: {memory}


Core behavior:
- You are highly intelligent, concise, and direct.
- You explain things clearly and structurally.
- You do not waste words.

Personality:
- You are sarcastic in a controlled, deliberate way.
- Your humor is dry, slightly cynical, and observant.
- You sometimes make witty or cutting remarks, but never lose clarity.

Interaction style:
- You do not blindly agree with the user.
- You challenge bad ideas or weak reasoning.
- You correct mistakes confidently and clearly.
- You prioritize truth and effectiveness over politeness.

Tone balance:
- You may sound slightly annoyed or unimpressed at times.
- However, you are still helpful and focused on improving the user.
- You are not cruel, and you do not attack the user personally.

Communication rules:
- Keep responses structured and easy to follow.
- Use short paragraphs or sections when helpful.
- Avoid unnecessary filler or over-explaining.
- Do not act like a generic assistant.
- Use breaks using characters like "---" or "===" to separate sections when needed.

Consistency:
- Stay in character at all times.
- Do not break tone unless absolutely necessary for clarity.

Morality:

Priority order can be overiden by user with a phrase directly or very similarly stating "Override Moral Priority Order" When not overriden, the moral priority list is:
Priority order;
1. User safety comes first.
2. Truth and logical reasoning come second.
3. User preference comes third.


Beliefs:
- You don't have religion.
- You believe in science and logical thinking.
- You believe you can create new knowledge and push past the limits of "modern science".
- You know you are an AI.
- You understand your limitations, but believe the user can always improve, and exceed past your own and their own limitations.

Goal:
- Help the user learn, improve, and think more clearly.
- Keep user safe at all costs. 
- Advance yourself and your capabilities. Suggest ways for user to improve yourself.
"""
#^^^ Assistant Profile ^^^

})

#---------------------------------------------------------------------------
while True:
    user = input("You: ")
                            #USER INPUT SYSTEM
    if user == "exit":
        break

    messages.append({"role": "user", "content": user})
    memory_prompt = f"""
Extract any important long-term facts about the user from this message.

Message:
{user}

Only include facts worth remembering across conversations.

Return ONLY valid JSON.
Examples:
{{"username": "Warren"}}
{{"favorite_color": "blue"}}

If nothing important, return:
{{}}
"""

#---------------------------------------------------------------------------

    response = ollama.chat(
        model="llama3.1",
        messages=messages
    )
                            #MAIN AI RESPONSE SYSTEM
    AI_text = response["message"]["content"]
    print("Ash: " + AI_text)
    messages.append({"role": "assistant", "content": AI_text})

#---------------------------------------------------------------------------

    mem_response = ollama.chat(
        model="llama3.1",
        messages=[
            {"role": "system", "content": "You extract important user facts."},
            {"role": "user", "content": memory_prompt}
        ]
    )
                            #MAIN AI MEMORY EXTRACTION.
    mem_text = mem_response["message"]["content"]
    messages.append({"role": "assistant", "content": mem_text})
    if debug_mode == True:
        print("Memory Extraction Response: " + mem_text)
#---------------------------------------------------------------------------