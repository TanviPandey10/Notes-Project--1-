 import express from "express";
import OpenAI from "openai";
import dotenv from "dotenv";

dotenv.config();
const router = express.Router();

const openai = new OpenAI({
  apiKey: process.env.OPENAI_API_KEY,
});

router.post("/summarize-voice", async (req, res) => {
  try {
    const { text } = req.body;
    if (!text) {
      return res.status(400).json({ error: "Text is required" });
    }

    const completion = await openai.chat.completions.create({
      model: "gpt-4o-mini",
      messages: [
        { role: "system", content: "You are a helpful assistant that summarizes text." },
        { role: "user", content: `Summarize this: ${text}` },
      ],
    });

    const summary = completion.choices[0].message.content;

    console.log("🧠 Summary generated:", summary);
    return res.json({ summary }); // ✅ Ensure return here
  } catch (error) {
    console.error("❌ Error:", error);
    // Decode buffer errors for better readability
    if (error.response && error.response.data) {
      return res.status(500).json({
        error: error.response.data.error.message,
      });
    }
    return res.status(500).json({
      error: error.message || "Internal Server Error",
    });
  }
});

export default router;





