# Mini Project 1: AI Text Summarizer

## 1. Introduction

The AI Text Summarizer is a Python-based application that uses a pretrained language model to convert long text into shorter summaries while preserving the main information.

## 2. Objective

The main objective is to develop a simple text summarization application that:
- Accepts text from the user.
- Generates summaries of different lengths.
- Handles empty input.
- Handles excessively long input.
- Evaluates summaries using sample examples.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Google Colab | Development environment |
| PyTorch | Model execution |
| Hugging Face Transformers | Loading and using the model |
| Pandas | Displaying evaluation results |

## 4. Model Used

**Model:** DistilBART CNN

**Model identifier:** `sshleifer/distilbart-cnn-12-6`

DistilBART is a pretrained sequence-to-sequence language model used for automatic text summarization. It generates shorter versions of input text.

## 5. Working Process

1. The user provides text as input.
2. The application checks whether the input is empty.
3. The tokenizer converts the text into tokens.
4. The application checks the input length.
5. The pretrained model generates a summary.
6. The user can select short, medium or long summary length.
7. The generated summary is displayed.

## 6. Main Features

- Automatic text summarization.
- Three summary length options: short, medium and long.
- Empty input validation.
- Excessively long input validation.
- User input support.
- Testing with five different examples.
- Manual factual accuracy evaluation.

## 7. Testing

The application was tested using five topics:

1. Artificial Intelligence
2. Education
3. Environment
4. Healthcare
5. Cloud Computing

The generated summaries were compared with their original input texts to check factual accuracy.

## 8. Evaluation

The summaries were manually checked against the original text. The number of correctly represented facts was recorded for each example.

The overall factual accuracy was calculated using:

Accuracy = (Total Correct Facts / Total Facts) × 100

The actual evaluation results are available in the Google Colab notebook.

## 9. Conclusion

This project demonstrates how pretrained language models can be used for automatic text summarization. It provides different summary length options, input validation and a basic evaluation process.

## 10. Future Improvements

- Add a graphical user interface.
- Support uploading text files.
- Improve handling of very large documents.
- Add more evaluation examples.
- Explore other summarization models.
- 
