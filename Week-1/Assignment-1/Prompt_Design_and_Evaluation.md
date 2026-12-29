
# WEEK 1 – ASSIGNMENT 1
# Prompt Design and Evaluation

**Internship:** Generative AI and LLM Development  
**Organization:** Skill Nexis  
**Topic:** Generative AI and Language Model Fundamentals

---

## 1. Introduction

Large Language Models (LLMs) are Artificial Intelligence models that can understand and generate human language. They are used for summarization, question answering, classification, translation and many other tasks.

Prompt engineering is the process of designing clear instructions to get useful and accurate responses from AI models.

The objective of this assignment is to understand important LLM concepts, design effective prompts and evaluate the quality of AI-generated responses.

## 2. Important LLM Concepts

### 2.1 Tokens

Tokens are small units of text processed by a language model. A token can be a complete word, part of a word or punctuation mark.

Example:

Input: "I love Artificial Intelligence."

The tokenizer converts this sentence into smaller units called tokens before the model processes it.

### 2.2 Context Window

A context window is the maximum amount of information a language model can process or consider in a single interaction.

For example, when a user provides a long document to an AI model, the model can process only an amount that fits within its context limit.

### 2.3 Inference

Inference is the process of using a trained AI model to generate a prediction or response.

Example:

1. A user enters a question.
2. The trained model processes the input.
3. The model generates an answer.

This process is called inference.

### 2.4 Hallucinations

Hallucination occurs when an AI model generates incorrect, misleading or fabricated information and presents it as if it were true.

Example:

An AI model may provide a fake publication date or an incorrect author name when asked about a book.

Ways to reduce hallucinations:

- Provide clear and specific prompts.
- Use trusted information sources.
- Ask the model to use only the supplied context.
- Verify names, dates and facts.
- Evaluate the generated response before using it.

## 3. Types of Prompts

A prompt is an instruction or question given to an AI model to generate a response.

### 3.1 Summarization Prompt

Purpose: To convert lengthy text into a shorter version while preserving important information.

Example:

"You are a professional summarizer. Summarize the given text in simple English using 50 to 70 words. Include only important points and do not add information that is not present in the original text."

### 3.2 Information Extraction Prompt

Purpose: To identify and extract specific information from text.

Example:

"Read the given text and extract the person's name, organization, date and location. Return the information in a structured format. If any information is missing, write Not Mentioned."

### 3.3 Classification Prompt

Purpose: To categorize text into predefined classes.

Example:

"Classify the given message into Positive, Negative or Neutral. Return only one category without additional explanation."

### 3.4 Question Answering Prompt

Purpose: To answer questions using supplied information.

Example:

"Answer the question using only the given context. If the answer is not available in the context, respond with Information Not Found."

## 4. Comparison of Basic and Improved Prompts

A basic prompt gives a general instruction, whereas an improved prompt provides clear details, context, constraints and expected output format.

| No. | Task | Basic Prompt | Improved Prompt |
|---|---|---|---|
| 1 | Summarization | Summarize this text. | Summarize the text in 50 words using only important facts. |
| 2 | Summarization | Explain this article shortly. | Summarize the article in three bullet points using simple English. |
| 3 | Summarization | Make this paragraph short. | Rewrite the paragraph as two sentences without changing its meaning. |
| 4 | Extraction | Find details. | Extract name, date and location. Write Not Mentioned for missing information. |
| 5 | Extraction | Find email addresses. | Extract all email addresses and return them as a list. |
| 6 | Extraction | Find numbers. | Extract dates, amounts and percentages separately without modifying them. |
| 7 | Classification | Is this positive? | Classify the message as Positive, Negative or Neutral. Return only one label. |
| 8 | Classification | Identify spam. | Classify the email as Spam or Not Spam and provide one short reason. |
| 9 | Question Answering | Answer this question. | Answer using only the supplied context. If unavailable, write Information Not Found. |
| 10 | Question Answering | Tell me about AI. | Explain AI using the supplied passage in five simple bullet points without adding outside information. |

### Observation

Basic prompts may produce broad or unclear responses because they provide fewer instructions.

Improved prompts provide specific requirements such as output length, format, context and limitations.

The quality of an AI response depends partly on how clearly the prompt is designed. However, an improved prompt does not guarantee a factually correct answer.

## 5. Evaluation Criteria

The responses generated by AI models can be evaluated using the following criteria.

### 5.1 Correctness

Correctness checks whether the generated response contains accurate information.

### 5.2 Instruction Following

Instruction following checks whether the model follows the requested format, length, language and other instructions.

### 5.3 Scoring Method

| Score | Description |
|---|---|
| 1 | Fully correct |
| 0.5 | Partially correct |
| 0 | Incorrect |

The same AI model should be used to compare basic and improved prompts under similar conditions.

Actual generated responses and scores will be recorded in the separate Prompt Comparison and Evaluation files.

## 6. Prompting vs RAG vs Fine-Tuning

### 6.1 Prompting

Prompting means giving instructions to an existing AI model to obtain a desired response.

Example: Asking an AI model to summarize an article.

### 6.2 Retrieval-Augmented Generation (RAG)

RAG is a technique that retrieves relevant information from external documents or databases and provides it to an AI model before generating an answer.

Example: Asking questions about college notes stored in a document database.

### 6.3 Fine-Tuning

Fine-tuning means further training an existing pretrained model using additional task-specific examples to adapt its behavior.

Example: Adapting a language model using customer support conversations.

### Comparison Table

| Feature | Prompting | RAG | Fine-Tuning |
|---|---|---|---|
| Purpose | Give instructions | Retrieve external information | Adapt model behavior |
| Additional model training | Not required | Not required | Required |
| External information | Supplied in prompt | Retrieved from external sources | May be learned from training examples |
| Example | Summarizing text | Asking questions about PDFs | Specialized customer support model |

## 7. Conclusion

Through this assignment, I learned the basic concepts of Large Language Models, including tokens, context windows, inference and hallucinations.

I also understood how prompt design affects AI-generated responses and how to evaluate correctness and instruction following.

Finally, I learned the differences between prompting, Retrieval-Augmented Generation and fine-tuning.

This assignment provided a foundation for understanding and developing Generative AI applications.
