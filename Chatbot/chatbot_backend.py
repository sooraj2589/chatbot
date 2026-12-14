# Import AI model from AWS
from langchain_aws import ChatBedrockConverse

# Function 1: Set up the AI model connection
def demo_chatbot():
    # Create connection to DeepSeek R1 model on AWS Bedrock
    demo_llm = ChatBedrockConverse(
        credentials_profile_name='default',  # Use default AWS credentials
        model="us.deepseek.r1-v1:0",  # DeepSeek reasoning model
        temperature=0.1,  # Lower = more focused answers
        max_tokens=1000  # Max length of response
    )
    return demo_llm

# Function 2: Create empty memory for storing conversation history
def demo_memory():
    # Return empty list to store messages
    return {"history": []}

# Function 3: Take user message, get AI response, save to memory
def demo_coversation(input_text, memory):
    # Get the AI model
    llm = demo_chatbot()
    
    # Save user message to memory
    memory["history"].append({"role": "user", "content": input_text})
    
    # Format message for AWS API
    messages = [{"role": "user", "content": [{"text": input_text}]}]
    
    # Send to AI model and get response
    response = llm.invoke(messages)
    
    # Extract just the text answer (ignore reasoning/metadata)
    chat_reply = ""
    if isinstance(response.content, list):
        for block in response.content:
            if isinstance(block, dict) and block.get("type") == "text":
                # Found the text answer
                chat_reply = block.get("text", "").strip()
                break
    else:
        chat_reply = str(response.content).strip()
    
    # Save AI response to memory
    memory["history"].append({"role": "assistant", "content": chat_reply})
    
    # Return the answer
    return chat_reply

#Links
#https://docs.aws.amazon.com/bedrock/latest/userguide/conversation-inference-call.html
#https://docs.aws.amazon.com/bedrock/latest/APIReference/API_runtime_Converse.html
#https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-deepseek.html
