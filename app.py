import os
import gradio as gr
from gradio import ChatMessage
from typing import Iterator
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()
# get Gemini API Key from the environ variable
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
GEMINI_MODEL = os.environ.get("GEMINI_MODEL", "")
# Create client instance
client = genai.Client(api_key=GEMINI_API_KEY)

def format_chat_history(messages: list) -> list:
    """
    Formats the chat history into a structure Gemini can understand
    """
    formatted_history = []
    for message in messages:
        # Skip thinking messages (messages with metadata)
        if not (message.get("role") == "assistant" and "metadata" in message):
            formatted_history.append({
                "role": "user" if message.get("role") == "user" else "assistant",
                "parts": [message.get("content", "")]
            })
    return formatted_history

def stream_gemini_response(user_message: str, messages: list) -> Iterator[list]:
    """
    Streams thoughts and response with conversation history support.
    """
    try:
        print(f"\n=== New Request ===")
        print(f"User message: {user_message}")
        
        # Format chat history for Gemini
        chat_history = format_chat_history(messages)
        
        # Convert history to the format expected by the client
        history_for_client = []
        for msg in chat_history:
            history_for_client.append({
                "role": msg["role"],
                "parts": [{"text": part} for part in msg["parts"]]
            })
        
        # Initialize buffers and flags
        thought_buffer = ""
        response_buffer = ""
        thinking_complete = False
        thinking_message_added = False
        
        # Add initial thinking message
        if not thinking_message_added:
            messages.append(
                ChatMessage(
                    role="assistant",
                    content="",
                    metadata={"title": "⚙️ Thinking: *The thoughts produced by the model are experimental"}
                )
            )
            thinking_message_added = True
            yield messages
        
        # Stream the response with thinking enabled
        for chunk in client.models.generate_content_stream(
            model=GEMINI_MODEL,
            contents=user_message,
            config=types.GenerateContentConfig(
                thinking_config=types.ThinkingConfig(
                    include_thoughts=True
                )
            )
        ):
            if not chunk.candidates or not chunk.candidates[0].content.parts:
                continue
                
            for part in chunk.candidates[0].content.parts:
                if not part.text:
                    continue
                    
                if hasattr(part, 'thought') and part.thought:
                    # This is a thinking part
                    thought_buffer += part.text
                    print(f"\n=== Thinking Chunk ===\n{part.text}")
                    
                    # Update thinking message
                    messages[-1] = ChatMessage(
                        role="assistant",
                        content=thought_buffer,
                        metadata={"title": "⚙️ Thinking: *The thoughts produced by the model are experimental"}
                    )
                    yield messages
                    
                else:
                    # This is a response part
                    if not thinking_complete:
                        # Transition from thinking to response
                        thinking_complete = True
                        
                        # Start response message
                        response_buffer = part.text
                        print(f"\n=== Starting Response ===\n{response_buffer}")
                        
                        messages.append(
                            ChatMessage(
                                role="assistant",
                                content=response_buffer
                            )
                        )
                    else:
                        # Continue streaming response
                        response_buffer += part.text
                        print(f"\n=== Response Chunk ===\n{part.text}")
                        
                        messages[-1] = ChatMessage(
                            role="assistant",
                            content=response_buffer
                        )
                    
                    yield messages
                
        print(f"\n=== Final Thought ===\n{thought_buffer}")
        print(f"\n=== Final Response ===\n{response_buffer}")
                
    except Exception as e:
        print(f"\n=== Error ===\n{str(e)}")
        messages.append(
            ChatMessage(
                role="assistant",
                content=f"I apologize, but I encountered an error: {str(e)}"
            )
        )
        yield messages

def user_message(msg: str, history: list) -> tuple[str, list]:
    """Adds user message to chat history"""
    history.append(ChatMessage(role="user", content=msg))
    return "", history
    

# Create the Gradio interface
with gr.Blocks(theme=gr.themes.Citrus(), fill_height=True) as demo:
    gr.Markdown("# Chat with Gemini 2.5 Flash and See its Thoughts 💭")

    chatbot = gr.Chatbot(
        type="messages",
        label="Gemini2.5 'Thinking' Chatbot",
        render_markdown=True,
        scale=1,
        avatar_images=(None,"https://lh3.googleusercontent.com/oxz0sUBF0iYoN4VvhqWTmux-cxfD1rxuYkuFEfm1SFaseXEsjjE4Je_C_V3UQPuJ87sImQK3HfQ3RXiaRnQetjaZbjJJUkiPL5jFJ1WRl5FKJZYibUA=w214-h214-n-nu")
    )

    with gr.Row(equal_height=True):
        input_box = gr.Textbox(
            lines=1,
            label="Chat Message",
            placeholder="Type your message here...",
            scale=4
        )

        clear_button = gr.Button("Clear Chat", scale=1)

    # Set up event handlers
    msg_store = gr.State("")  # Store for preserving user message
    
    input_box.submit(
        lambda msg: (msg, msg, ""),  # Store message and clear input
        inputs=[input_box],
        outputs=[msg_store, input_box, input_box],
        queue=False
    ).then(
        user_message,  # Add user message to chat
        inputs=[msg_store, chatbot],
        outputs=[input_box, chatbot],
        queue=False
    ).then(
        stream_gemini_response,  # Generate and stream response
        inputs=[msg_store, chatbot],
        outputs=chatbot
    )

    clear_button.click(
        lambda: ([], "", ""),
        outputs=[chatbot, input_box, msg_store],
        queue=False
    )

# Launch the interface
if __name__ == "__main__":
    demo.launch(debug=True, # If you want to print logs
                server_port=os.environ.get("PORT",)
                )