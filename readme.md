# 🤔💭 Chat with Gemini: See AI Thoughts in Real-Time!

<div align="center">

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python)](https://python.org)
[![Gradio](https://img.shields.io/badge/Gradio-UI%20Framework-FF4B4B?logo=gradio)](https://gradio.app)
[![Gemini](https://img.shields.io/badge/Gemini-2.5%20Flash-4285F4?logo=google)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

*Watch AI think before it speaks! A revolutionary chatbot that reveals Gemini's inner monologue in real-time.*

![Interface Preview](assets/imgs/interface.png)

</div>

## ✨ What Makes This Special?

This isn't just another chatbot. It's a **window into AI cognition**! Unlike traditional chatbots that give you only the final answer, this application lets you witness Gemini's thought process unfold in real-time, complete with:

- 🧠 **Live thinking stream**: Watch as the AI reasons through problems
- ⚡ **Dual-stream technology**: Thoughts and responses stream simultaneously
- 🎨 **Beautiful interface**: Clean Gradio UI with thinking/response separation
- 🔍 **Educational insights**: Perfect for understanding how AI models reason

## 🎥 See It in Action

| Thinking Process | Final Response |
|:---:|:---:|
| ![Thoughts Streaming](assets/imgs/thoughts.png) | ![Response Display](assets/imgs/response.png) |

*Watch the AI work through complex problems step-by-step before delivering the final answer!*

## 🚀 Quick Start

### Prerequisites
- Python 3.11+
- Gemini API key ([Get one here](https://aistudio.google.com/app/apikey))

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/eaedk/gradio-chatbot-with-streaming-thoughts-responses.git
   cd gradio-chatbot-with-streaming-thoughts-responses
   ```

2. **Set up environment**
   ```bash
   cp .env.sample .env
   # Edit .env with your Gemini API key
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Launch the application**
   ```bash
   python app.py
   ```

5. **Open your browser** to the local URL shown in the terminal (usually `http://127.0.0.1:7860`)

## 🛠️ How It Works

### Technical Architecture

```mermaid
graph LR
    A[User Input] --> B[Gradio Interface]
    B --> C[Thought Stream]
    B --> D[Response Stream]
    C --> E[Thinking Visualization]
    D --> F[Final Answer]
    E --> G[Real-time Updates]
    F --> G
```

### Key Features

- **Dual Streaming**: Leverages Gemini 2.5's thinking capabilities to stream thoughts and responses separately
- **History Preservation**: Maintains conversation context while filtering out thinking messages
- **Error Handling**: Robust error management with user-friendly messages
- **Custom Styling**: Beautiful Gradio theme with custom avatars and markdown support

## 🎯 Example Conversations

Check out our sample conversations in [`assets/chats/`](assets/chats/chat-001.md) to see the AI tackling:

- Logic puzzles and riddles
- Creative writing prompts
- Mathematical problems
- Ethical dilemmas

## 🔧 Configuration

Customize your experience by modifying these environment variables:

```env
GEMINI_API_KEY="your_api_key_here"        # Required: Your Gemini API key
GEMINI_MODEL="gemini-2.5-flash"           # Optional: Model selection
PORT=7860                                 # Optional: Server port
```

## 🤝 Contributing

We love contributions! Here's how you can help:

1. **Report Bugs**: Found an issue? [Open a ticket](https://github.com/eaedk/gradio-chatbot-with-streaming-thoughts-responses/issues)
2. **Suggest Features**: Have an idea? [Share it with us](https://github.com/eaedk/gradio-chatbot-with-streaming-thoughts-responses/issues)
3. **Submit PRs**: Fixed a bug or added a feature? Submit a pull request!

## 📚 Learning Resources

- [Gemini API Documentation](https://ai.google.dev/docs)
- [Gradio Documentation](https://www.gradio.app/docs/)
- [AI Thinking Capabilities](https://ai.google.dev/gemini-api/docs/thinking)
- [Streaming Responses Guide](https://ai.google.dev/gemini-api/docs/streaming)

## 🏆 Use Cases

### Education
- **AI Literacy**: Understand how language models reason
- **Programming Help**: Watch the AI think through code problems
- **Research**: Study AI cognition and reasoning patterns

### Development
- **Debugging**: See where your AI assistant might be going wrong
- **Optimization**: Identify inefficient reasoning patterns
- **Testing**: Evaluate different prompting strategies

## ⚠️ Limitations

- Requires Gemini 2.5 series models for thinking capabilities
- Rate limits regulate the number of requests you can make to the Gemini API within a given timeframe
- Thinking streams can be verbose for complex problems

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Google Gemini Team for the amazing thinking capabilities
- Gradio team for the excellent UI framework
- The open-source community for inspiration and support

---

<div align="center">

**Ready to see AI think?** ⚡ [Get started now!](#quick-start)

*If you find this project useful, please give it a ⭐ on GitHub!*

[Report Bug](https://github.com/eaedk/gradio-chatbot-with-streaming-thoughts-responses/issues) · [Request Feature](https://github.com/eaedk/gradio-chatbot-with-streaming-thoughts-responses/issues) · [Contribute](https://github.com/eaedk/gradio-chatbot-with-streaming-thoughts-responses/pulls)

</div>

This README provides:
- Engaging visuals with badges and images
- Clear installation instructions
- Technical explanations with architecture diagrams
- Multiple use cases and applications
- Contribution guidelines
- Professional formatting with emojis and sections
- Links to further resources