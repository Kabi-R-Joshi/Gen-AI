# GenAI – Generative AI Learning Repository

**Exploring Generative AI through hands-on implementations, experiments, and practical projects.**



\


## About This Repository

Welcome to **GenAI**!

This repository is my hands-on learning journey into Generative AI, Large Language Models (LLMs), and modern AI application development.

It contains practical implementations, code examples, experiments, and projects designed to understand how different components of the Generative AI ecosystem work together.

Rather than just studying theoretical concepts, the goal is to learn by building, experimenting, debugging, and implementing real-world applications.

## What You Will Find Here

The repository covers the following topics:

- **Large Language Models (LLMs):** Understanding and interacting with language models.
- **Chat Models:** Working with conversational AI models.
- **Embeddings:** Converting text into numerical representations.
- **Prompt Engineering:** Designing effective prompts for LLMs.
- **LangChain:** Building applications using LangChain components.
- **Runnable & LCEL:** Understanding sequential and parallel execution.
- **Document Loaders:** Loading documents from different sources.
- **Text Splitters:** Splitting documents into manageable chunks.
- **Vector Databases:** Storing and searching vector embeddings.
- **Retrieval-Augmented Generation (RAG):** Building context-aware AI applications.

## Repository Structure

```text
Gen-AI/
│
├── 1.document_loader/
│   ├── text_loader.py
│   └── pdf_loader.py
│
├── 1.LLMS/
│
├── 2.ChatModels/
│
├── 3.Embedded_Models/
│
├── 4.prompt/
│
├── 5.Langchain_chains/
│
├── 6.Runnable/
│
├── requirement.txt
├── README.md
└── .gitignore
```

*The repository structure will evolve as new concepts and implementations are added.*

## Getting Started

Follow these steps to run the examples locally.

### 1. Clone the repository

```bash
git clone https://github.com/Kabi-R-Joshi/Gen-AI.git
```

### 2. Navigate to the project directory

```bash
cd Gen-AI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirement.txt
```

### 5. Configure environment variables

Some implementations require API keys.

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key
```

Use only the keys required by the particular example.

**Important:** Never upload your `.env` file or expose your API keys publicly.

### 6. Run an example

For example:

```bash
python 6.Runnable/runnable_sequence.py
```

Check individual folders for their respective implementations and instructions.

## Learning Roadmap

- [ ] Basic LangChain setup
- [ ] Document loading
- [ ] Working with Runnable components
- [ ] Advanced Prompt Engineering
- [ ] Text Splitting Strategies
- [ ] Embeddings and Semantic Search
- [ ] Vector Database Integration
- [ ] Retrieval-Augmented Generation (RAG)
- [ ] Conversational AI Applications
- [ ] AI Agents and Tool Calling
- [ ] End-to-End Generative AI Projects

*The roadmap is updated as concepts are implemented and explored.*

## Maintenance & Updates

This repository is actively maintained as part of my continuous learning journey in Generative AI.

- New concepts and implementations are added progressively.
- Existing code is improved and updated when necessary.
- Dependencies and examples are reviewed as frameworks evolve.
- Experiments and practical projects are added over time.
- Bugs and implementation issues are fixed as they are identified.

Some examples may use different versions of LangChain or its integrations. Refer to the individual implementation and dependency requirements when running older examples.

## Contributing

Suggestions, improvements, and discussions are welcome!

If you find a bug or have an idea for improvement:

1. Fork this repository.
2. Create a new branch.
3. Make your changes.
4. Submit a Pull Request with a clear explanation.

## Resources

- [LangChain Documentation](https://python.langchain.com/docs/introduction/)
- [Hugging Face](https://huggingface.co/docs)
- [Groq Documentation](https://console.groq.com/docs)
- [OpenAI Documentation](https://platform.openai.com/docs)

## Author

**Kabi Raj Joshi**

B.Tech Computer Science & Engineering

Interested in Artificial Intelligence, Machine Learning, Generative AI, and Software Development.

---

If you find this repository useful, consider giving it a ⭐!

**Learn. Build. Experiment. Repeat.**
