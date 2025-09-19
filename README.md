# Query Gen

An intelligent query generation system powered by Google Gemini 2.0 Flash for enhanced database interactions and content discovery.

## 🚀 Overview

Query Gen is a sophisticated AI-powered application that transforms natural language queries into optimized database searches. Built with Google Gemini 2.0 Flash API, it combines advanced prompt engineering with hybrid scoring mechanisms to deliver precise and relevant results.

## ✨ Key Features

- **🤖 AI-Powered Query Generation**: Leverages Google Gemini 2.0 Flash for intelligent query processing
- **🔍 Hybrid Search Technology**: Combines BM25 and semantic search for optimal results
- **📊 Multi-Field Database Search**: Searches across summaries, descriptions, keywords, tags, and embeddings
- **🎨 Apple-Inspired UI**: Beautiful Streamlit interface with glassmorphic design
- **⚡ Real-time Processing**: Fast query processing with streaming responses
- **🎯 Prompt Optimization**: Fine-tuned prompts for maximum accuracy

## 🛠️ Technology Stack

- **Backend**: Python, SQLite
- **AI/ML**: Google Gemini 2.0 Flash API, Sentence Transformers
- **Frontend**: Streamlit
- **Search**: BM25, Semantic Embeddings
- **Styling**: CSS3 with glassmorphic design

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/kshitij12345678/Query-Gen.git
   cd Query-Gen
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up the database**
   - Configure your database connection in `sql_agent/database.py`
   - Ensure your data is properly indexed for optimal search performance

4. **Configure API Keys**
   - Obtain a Google Gemini API key
   - Enter your API key through the application interface

## 🚀 Usage

1. **Start the application**
   ```bash
   streamlit run app.py
   ```

2. **Access the interface**
   - Open your browser to the provided localhost URL
   - Enter your Gemini API key when prompted

3. **Start querying**
   - Type natural language queries in the search box
   - View intelligent results with relevance scoring
   - Explore multi-dimensional search capabilities

## 🏗️ Project Structure

```
Query-Gen/
├── app.py                          # Main Streamlit application
├── sql_agent/                      # Core agent modules
│   ├── __init__.py
│   ├── agent.py                    # Main AI agent logic
│   ├── database.py                 # Database operations
│   ├── scoring.py                  # Hybrid scoring system
│   └── semantic.py                 # Semantic search utilities
├── requirements.txt                # Python dependencies
├── hybrid_video_search_notebook.ipynb  # Development notebook
└── README.md                       # Project documentation
```

## ⚙️ Configuration

### Prompt Customization
- Modify prompts in `app.py` or `sql_agent/agent.py` for specific use cases
- Adjust scoring weights in `sql_agent/scoring.py` for different result priorities

### UI Customization
- Update CSS styles in `app.py` for interface modifications
- Add custom components or animations as needed

## 🔧 Advanced Features

- **Semantic Embeddings**: Utilizes state-of-the-art sentence transformers
- **BM25 Scoring**: Traditional information retrieval for keyword matching
- **Hybrid Ranking**: Combines multiple scoring mechanisms
- **Streaming Responses**: Real-time result updates
- **Error Handling**: Robust error management and user feedback

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests, report bugs, or suggest new features.

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙋‍♂️ Support

If you have any questions or need help with setup, please open an issue on GitHub or contact the maintainer.

---

**Built with ❤️ using Google Gemini 2.0 Flash and Streamlit**
