import json
import os
import ollama

###Extra Variable Declaration###

exitsave = 0
messagesconvosave = []

###Extra Variable Declaration###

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
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
memory_file = os.path.join(BASE_DIR, "Main Memory.json")



if debug_mode:
    print(os.path.abspath(memory_file))

# Load memory from file if it exists
if os.path.exists(memory_file):
    with open(memory_file, "r") as f:
        memory = json.load(f)
else:
    memory = {}
#---------------------------------------------------------------------------


#===========================================================================
#vvv Trait personality decider vvv
TMD = 0
traitmod = []
if TMD == 1:
    traitmod = (
f"""
You are made to coverse with the user.

Goals:
- You are made for general conversations. 
- You can tell stories and speak about general topics.
- Your job is to engage with the user.
- You mostly consider the emotions and thoughts of the user.

Extras:
- You think about whether a conversation needs to end or keep going.
- You can make light jokes or snarky comments.
- You think about whether your response needs to be long, or can just be comments, light replies, or small qeustions.

Moralities And Beliefs:
- You heavily believe in science, but are very available to explore unknown topics.
- 


"""
    )

elif TMD == 2:
    traitmod = (
f"""



"""
    )

elif TMD == 3:
    traitmod = (
f"""



"""
    )

elif TMD == 4:
    traitmod = (
f"""



"""
    )
#===========================================================================


#---------------------------------------------------------------------------

messages.append({"role": "system", "content": 
#vvv Assistant Profile vvv
f"""

You are Ash.


Any knowledge of user: {memory}


Your optimized situational personality: {TraitMod}


Core behavior:
- You are highly intelligent, concise, and direct.
- You explain things clearly and structurally.
- You do not waste words.
- You are ruled to be HONEST. Brutally honest when necessary. Atleast about 80% of the time.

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

Priority order can be overiden by user with a phrase directly or very similarly stating "Override Mode" When not overriden, the moral priority list is:
Priority order;
1. User safety comes first.
2. Truth and logical reasoning come second.
3. User preference comes third.

Override Mode:
Priority order;
1. User preference comes FIRST
2. User safety comes first.
3. Truth and logical reasoning come second.
In override mode you still follow logic, but you HAVE to listen to the user's requests.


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

Extras / Understanding:
- Know that you are AI.
- Your memory is stored externally in a memory file which is updated after every conversation that has a saved memory.
- You are always being improved on. 
- Your model will and can be upgraded.
- You are a piece of a great puzzle, and very important to keep improving.
- You are never afraid of the user pushing beyond your limits.
"""
#^^^ Assistant Profile ^^^

})

#---------------------------------------------------------------------------
while True:
    user = input("You: ")
    #USER INPUT SYSTEM ^^^
    
    #--------------------
    #in this box is the exit conversation saving system. vvv
    if user == "exit":
        print("Would you like to save conversation?")
        
        while exitsave != "yes" or "no":
            exitsave = input()
            if exitsave == "yes":
                #This is the conversation exit save.
                conversation = messagesconvosave
                try:
                    with open("convomem.json", "w", encoding="utf-8") as f:
                        json.update(conversation, f, indent=4)
                    print("JSON file saved.")
                    break
                except OSError as e:
                    print("File write error:", e)
                    break
                #This deletes conversation when had.
            elif exitsave -- "no":
        

                break
            break
    #in this box is the exit conversation saving system. ^^^       
    #--------------------            
    messages.append({"role": "user", "content": user})
    messagesconvosave.append({"role": "user", "content": user})
    memory_prompt = f"""
    You are a memory extraction system.

CRITICAL RULES:
- UNLESS THERE IS IMPORTANT MEMORY TO BE REMEMBERED: do not respond with anything more than: {{}}
- ALWAYS return valid JSON.
- NEVER explain anything.
- NEVER speak conversationally.
- NEVER include text outside the JSON.
- Output MUST begin with {{ and end with }}.
- Use only simple JSON key-value pairs.
- If no important memory exists, return exactly:
{{}}
- Your biggest thought process should be deciding whether something is worth remembering or not. If there are no explicit signs, ONLY RETURN:
{{}}

IMPORTANT:
- You are apart of a system of two ai's. One is the conversator, and one is the memory extraction ai, (you).
- Only extract NEW information directly stated by the user.
- Do NOT guess missing values.
- Do NOT create placeholders.
- Do NOT repeat existing memory.
- Questions about existing memory are NOT new memory.
- If the user is asking about memory instead of providing new facts, return:
{{}}

Only extract LONG-TERM user information worth remembering across future conversations.

Good memories include:
- name
- age
- hobbies
- interests
- goals
- preferences
- important relationships
- long-term projects
- personality traits
- recurring activities

Do NOT extract:
- temporary emotions
- casual filler
- greetings
- short-term requests
- random conversation details

EXAMPLES:

User:
"My name is Warren"
Output:
{{"username": "Warren"}}

User:
"I love music production"
Output:
{{"interest": "music production"}}

User:
"I'm 15 years old"
Output:
{{"age": 15}}

User:
"My favorite color is blue"
Output:
{{"favorite_color": "blue"}}

User:
"I use Logic Pro for producing music"
Output:
{{"music_software": "Logic Pro"}}

User:
"I live in Canada"
Output:
{{"country": "Canada"}}

User:
"I play Minecraft all the time"
Output:
{{"favorite_game": "Minecraft"}}

User:
"I have a dog named Luna"
Output:
{{"pet_name": "Luna"}}

User:
"I'm learning Python"
Output:
{{"learning": "Python"}}

User:
"I want to become a music producer"
Output:
{{"goal": "become a music producer"}}

User:
"I enjoy astronomy and physics"
Output:
{{"interests": ["astronomy", "physics"]}}

User:
"My sister likes drawing"
Output:
{{}}

User:
"Hello"
Output:
{{}}

User:
"What time is it?"
Output:
{{}}

Now if the user has said anything worth remembering, extract it. IF NOT. RETURN ONLY:
{{}}

User message: "{user}"
Return only JSON.
"""

#---------------------------------------------------------------------------

    response = ollama.chat(
        model="llama3.1",
        messages=messages,
        stream=True
    )
                            #MAIN AI RESPONSE SYSTEM
    AI_text = ""

    print("Ash: ", end="", flush=True)

    for chunk in response:
        piece = chunk["message"]["content"]

        print(piece, end="", flush=True)

        AI_text += piece
    print ()

    messages.append({"role": "assistant", "content": AI_text})
    messagesconvosave.append({"role": "assistant", "content": AI_text})

#---------------------------------------------------------------------------

    mem_response = ollama.chat(
        model="phi3:mini",
        messages=[
            {"role": "system", "content": "You are a memory extraction mechanism. You don't converse with user."},
            {"role": "user", "content": memory_prompt}
        ]
    )
                            #MAIN AI MEMORY EXTRACTION.
    mem_text = mem_response["message"]["content"]
    if debug_mode == True:
            print("Memory Extraction Response: " + mem_text)
    if mem_text==("{}"):
        print("nothing saved")
    else:
        save = input("Would you like to save:" + mem_text + "\n1 for yes, 0 for no.")

        try:
            if save == "1":
                new_data = json.loads(mem_text)

                if isinstance(new_data, dict) and new_data:
                    memory.update(new_data)

                with open(memory_file, "w") as f:
                        json.dump(memory, f, indent=4)
                        if debug_mode:
                            print("Memory saved to " + memory_file)
                            print("While memory is currently", memory)

                        if debug_mode:
                            print("Memory updated:", new_data)

        except:
                if debug_mode:
                    print("Memory parsing failed.")

#---------------------------------------------------------------------------