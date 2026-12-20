# Gen AI Cohort

## 1. Research

- Python
- Maths
- Statistics
- Neural Network
- Machine Learning
- Deep Learning

## 2. Application Developers

- Real world business usecase, product developement

## Chatbot vs AI Agent

### 1. Chatbot

**Reactive**

> You ask question, they will give you answer. that's it.

### 2. AI Agent

**Pro-active**

> They figure out steps to get the task done. Ex. Do the research and send me comparison mail.

## Core Concepts

- LLM (Large Language Model) : Predicts next word.
- Self Supervised Learning - Structure of i/p data is such, model knows what to do next.
- Fine Tuning :
- SLM : Small Language Models - trained on specific/propriotory data.
- Reinforcement Learning : When a chatgpt gives 2 responses and ask user to select one.

## The Core Agent Loop

> Perceive - Think - Act - Observe

(Continuous loop)

## ReAct Pattern

> Reasoning + Acting

## Memory

- LLMs doesn't have memory of past chats .
- Agents uses external DB to store "working memory" for current task and an "episodic memory" to remember past chats.

## RAG - (Retrieval Auumented Generation)

> Private AI Brain - give AI access to your private data without retraining your model.

## MCP

**MCP (Model Context Protocol)**

> Connects diff. apps requires messy custom code for every single tool.

## Smart Agent Architecture

> diff. problems requires diff. setups.

```text
1. Chain of thoughts
2. Plan and Execute
3. Eval - Retry till it gets right
```

## Multi Agent System Architecture

> For complex tasks, it has dedicated specialized worker agents.

## Safety and Guardrails

- Sandboxing
- Human-in-the-loop system.

## Cost Management

- 60-30-10 rule etc

## GPT - Generative Pre-trained Transformer\*\*

## Knowledge Cut Off

- knowledge cut off - last data trained to the model (time)

## Attention is all you need

- Google whitepaper "Attention is all you need" (2017) by Google reserach team made for "Google Translate"

## Tokenization

- Converting a user input into numbers - "Tokenization"

### Library

https://github.com/openai/tiktoken

### Find tokens of differnet models online

https://tiktokenizer.vercel.app/

## Vocab Size

> How many unique tokens

- whatever you type in chatGPT, your input gets converted into tokens first

## Vector Embedding

- Vector Embedding - words ka semantic meaning nikalana
- Then you store the location of that node in vector DB like Pinecone, Qdrant, Chroma etc

## Positional Encoding

> vector embeddings ko batati hei ki what is your position.

## Self Attention Mechanism

> Tokens talks to each other to adjusts their embeddings. hum token ko mauka dete hei ki ek dusre se baat karlo aur apne aap ko update kar lo.

### Example

> "The river bank" and "The SBI Bank" .. here "Bank and River" and "Bank and SBI" will talk to each other for context. It changes an entire meaning of the sentence.

- Self Attention will always have a one head.

## Multi-Head Attention

> Focusing on different aspects of nodes. (What, When, Who, How...etc)

## Neural Network

- Feed Forward Mechanism

## Modal Phases

### 1. Training Phase

> we gives "Input" => receives "Output" => we "Find Loss" by calculating diff between received output and desired output => "Back Propogation" => continue till final result

### 2. Inferencing

> Predicts next token

## Softmax

> picks highest probability output based on existing tokens

## Topics to explore in detail

1. Encoder
2. Decoder
3. Embedding
4. POsitional Encoding
5. Semantic Meaning
6. Self Attention
7. MultiHead Attention
8. Knowledge Cut off
9. Tokenization
10. Vocab Size
11. Temperature

## Assignement

> Build your own Tokenizer from scratch

## GIGO - Garbage In Garbage Out

> If you give garbage tokens, then you'll get garbage output.

- If you generate initial tokens from AI, then there is high probability that you'll get garbage output.

## Prompting Types

### 1. Alpaca Prompt

> You give "Instructions", then "Input" and receives format "Response"

```text
Instructions - Input - Response
```

### 2. INST Format

**Meta LLaMA -**

```text
[INST] this is users instructions, "hello" [/INST]
<<SYS>> this is system response "hii!" <</SYS>?
```

### 3. ChatML (OpenAI)

```text
{role: "system", content:"You are an assistant"}
{role: "user", content: "What is LRU cache in simple words?"}
```

### 4. Zero Short Prompting
- We directly asks questions to AI Agents

### 5. Few Short Programming
- We give some sample inputs and outputs examples in system prompts itself.

### 6. Self -Consistency Prompting
- Generate multiple responses and selects most consistent/coomon answer.

### System Prompt
- is used to give an initial context like - "You are an assistance named ABC, expert in finance domain, You should not answer any questions apart from Finance".

### 7. Persona-based Prompting
- Model is instructed as if it were a particular character/profession.

### 8. Role-Playing Prompting
- Assigning model to a particular role


## Billing of AI
```text
Charge = Input Tokens + Output Token
```