# ♻️ EcoLens

Ever looked at a piece of waste and wondered — *should this go in the recycling bin or not?* That's exactly the problem EcoLens was built to solve.

EcoLens is a simple AI-powered web app where you upload a photo of any waste item and it tells you whether it's **recyclable** or **organic** — along with tips on what to do with it next.

---

## 💡 Why I Built This

Waste mismanagement is something most of us contribute to without even realizing it. We throw things in the wrong bin, mix recyclables with organic waste, and end up doing more harm than good. I wanted to build something practical that anyone could use — no expertise needed, just take a photo and get an answer.

---

## 🔍 What It Does

- You upload an image of any waste item
- The AI model analyzes it and predicts whether it's recyclable or organic
- It shows you a confidence score so you know how sure the model is
- It gives you practical tips — either recycling advice or composting suggestions

That's it. Simple, fast, and useful.

---

## 🛠️ What I Used to Build It

I kept the tech stack straightforward and free:

- **Python** — for everything
- **Keras & TensorFlow** — to build and train the CNN model
- **Streamlit** — to turn the model into a usable web app
- **HuggingFace Spaces** — to deploy it online for free
- **NumPy & Pillow** — for image processing
- **gdown** — to load the model from Google Drive

---

## 🧠 How the Model Works

I built a Convolutional Neural Network (CNN) from scratch using Keras. It takes a 224x224 image as input and passes it through multiple convolutional and pooling layers to extract features, then makes a binary prediction — recyclable or organic.

The model was trained on a labeled dataset of waste images and uses a sigmoid output, so anything above 0.5 is classified as recyclable and below 0.5 as organic.

---

## 🚀 Try It Live

👉 [Open EcoLens]([https://huggingface.co/spaces/amaaaaaaaaaaaaan/Ecolens-peoject])  

---

## 🖥️ Run It Locally

If you want to run it on your own machine:

```bash
git clone https://github.com/yourusername/EcoLens.git
cd EcoLens
pip install -r requirements.txt
streamlit run streamlit_app.py
```

---

## 📁 Files in This Repo

```
EcoLens/
├── streamlit_app.py      # The main app
├── requirements.txt      # Dependencies
└── README.md             # You're reading it
```

---

## 📝 Project Description 

**Problem Statement:**
Most people don't know whether their waste is recyclable or organic, which leads to improper disposal and environmental damage. There's a need for a simple tool that can instantly identify waste type from an image.

**Objectives:**
To build and deploy an AI model that classifies waste images into recyclable or organic categories, and provides actionable disposal advice to the user.

**Key Features:**
Image upload and instant classification, confidence score display, recycling and composting tips, and a fully deployed web interface accessible to anyone.

**Technologies Used:**
Python, Keras, TensorFlow, Streamlit, HuggingFace Spaces, NumPy, Pillow, gdown.

**Outcome:**
A fully functional, deployed web application that helps users make better waste disposal decisions using AI.

---

Built by **Aman Ullah** | SMIT Final Year Project 2026 
