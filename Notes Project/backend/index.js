 import express from "express";
import dotenv from "dotenv";
import cors from "cors";
import axios from "axios";
import connectDB from "./config/db.js";
import authRoutes from "./routes/authroutes.js";

dotenv.config();

const app = express();

// =========================
// ⚙️ MIDDLEWARES
// =========================
app.use(cors({ origin: "*" })); // Allow all origins (you can restrict later)
app.use(express.json());

// =========================
// 🔌 CONNECT TO MONGODB
// =========================
const startServer = async () => {
  try {
    console.log("🔌 Connecting to MongoDB...");
    await connectDB();
    console.log("✅ MongoDB connected.");
  } catch (err) {
    console.error("❌ Failed to connect MongoDB:", err.message);
  }
};

// =========================
// 🧠 GROQ API CONFIG
// =========================
const GROQ_API_KEY = process.env.GROQ_API_KEY;
const GROQ_BASE_URL = "https://api.groq.com/openai/v1/chat/completions";

// =========================
// ✨ SUMMARIZER ROUTE
// =========================
app.post("/api/summarize", async (req, res) => {
  const { text } = req.body;

  if (!text) {
    return res.status(400).json({ error: "Text is required for summarization." });
  }

  try {
    const response = await axios.post(
      GROQ_BASE_URL,
      {
        model: "llama-3.3-70b-versatile",
        messages: [
          { role: "system", content: "Summarize the given text clearly and briefly." },
          { role: "user", content: text },
        ],
      },
      {
        headers: {
          Authorization: `Bearer ${GROQ_API_KEY}`,
          "Content-Type": "application/json",
        },
      }
    );

    const summary = response.data?.choices?.[0]?.message?.content || "No summary generated.";
    console.log("🧠 Summary generated:", summary);
    res.json({ summary });
  } catch (error) {
    console.error("❌ Groq Summarization Error:", error.response?.data || error.message);
    res.status(500).json({ error: "Failed to summarize text using Groq API." });
  }
});

// =========================
// 🤖 CHATBOT ROUTE
// =========================
app.post("/api/chat", async (req, res) => {
  const { message } = req.body;

  if (!message) {
    return res.status(400).json({ error: "Message is required." });
  }

  try {
    const response = await axios.post(
      GROQ_BASE_URL,
      {
        model: "llama-3.3-70b-versatile",
        messages: [
          {
            role: "system",
            content: "You are a friendly and knowledgeable chatbot that helps users clearly and politely.",
          },
          { role: "user", content: message },
        ],
      },
      {
        headers: {
          Authorization: `Bearer ${GROQ_API_KEY}`,
          "Content-Type": "application/json",
        },
      }
    );

    const reply = response.data?.choices?.[0]?.message?.content || "No response generated.";
    console.log("🤖 Chatbot Reply:", reply);
    res.json({ reply });
  } catch (error) {
    console.error("❌ Groq Chatbot Error:", error.response?.data || error.message);
    res.status(500).json({ error: "Failed to generate chatbot response using Groq API." });
  }
});

// =========================
// 🔐 AUTH ROUTES
// =========================
app.use("/api", authRoutes);

// =========================
// 🚀 START SERVER
// =========================
const PORT = process.env.PORT || 5600;
app.listen(PORT, async () => {
  await startServer();
  console.log(`✅ Server running on http://localhost:${PORT}`);
});






