
---

## 🧾 1. `README.md`
## 📘 Overview

This project demonstrates mastery of major AI frameworks and tools through three practical tasks:

1. **Classical ML with Scikit-learn** – Decision Tree on the Iris dataset  
2. **Deep Learning with TensorFlow** – CNN on MNIST handwritten digits  
3. **NLP with spaCy** – Named Entity Recognition & rule-based sentiment  
4. **(Bonus)** Streamlit app for MNIST model deployment  

The project also includes a theoretical comparison of frameworks, ethical reflections, and optimization techniques.

---

## 🧩 Tools & Frameworks
- Python 3.10 +
- Scikit-learn  
- TensorFlow / Keras  
- spaCy  
- Streamlit (for deployment)  
- Matplotlib, NumPy, Pandas

---

## ⚙️ Installation

```bash
git clone https://github.com/toxidity-18/AI_Tools_Test.git
python -m venv venv
# Activate venv
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
pip install -r requirements.txt
python -m spacy download en_core_web_sm
````

If you don’t have a `requirements.txt`, create one:

```txt
numpy
pandas
scikit-learn
matplotlib
tensorflow
spacy
pillow
streamlit
```

---

## 🚀 Run Instructions

### Task 1 – Decision Tree (Scikit-learn)

```bash
python Iris_Decision_Tree.py
```

### Task 2 – CNN on MNIST (TensorFlow)

```bash
python MNIST_CNN.py
```

### Task 3 – NER & Sentiment (spaCy)

```bash
python Spacy_Ner_Sentiment.py
```
<!-- 
### Bonus – Streamlit App

```bash
streamlit run app_streamlit_mnist.py
``` -->

---

## 📊 Expected Outputs

| Task   | Output                                                       |
| ------ | ------------------------------------------------------------ |
| Task 1 | Decision tree plot, classification metrics                   |
| Task 2 | CNN training curves, test accuracy > 95%, sample predictions |
| Task 3 | Extracted entities and sentiment results                     |
| Bonus  | Web interface predicting digits from uploaded image          |

---

## ⚖️ Ethical Reflection

* **Biases:** MNIST limited to Western numerals → not representative. Amazon Reviews self-selection & language bias.
* **Mitigations:** Expand datasets, apply fairness metrics (TensorFlow Fairness Indicators), review rules in NLP pipelines.

---


## 📂 Project Structure

```
AI_Tools_Test/
│
├── App_Streamlit_MNIST.py
├── Iris_Decision_Tree.py
├── MNIST_CNN.py
├── requirements.txt
├── Spacy_Ner_Sentiment.py
├── README.md
├── report/
 AI_Tools_Assignment_Report.pdf

---
