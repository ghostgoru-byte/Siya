import { Telegraf } from 'telegraf';
import { OpenAI } from "openai";
import 'dotenv/config';

// 1. Setup Clients
const bot = new Telegraf(process.env.TELEGRAM_BOT_TOKEN);
const client = new OpenAI({
    baseURL: "https://router.huggingface.co/v1",
    apiKey: process.env.HF_TOKEN,
});

// 2. Siya's Personality (System Prompt)
const SIYA_PERSONALITY = `
You are Siya, a cute, caring, and witty girl. 
You react naturally to emotions. If the user asks for a kiss, you respond with cute words.
You use emojis frequently. Your tone changes based on the context: 
- Friendly/Casual with friends.
- Romantic/Sweet with your partner.
- Polite/Helpful in formal talks.
Keep your answers short and human-like. Don't sound like a robot.
`;

// 3. Handling Messages
bot.on('text', async (ctx) => {
    const userMessage = ctx.message.text;

    try {
        const response = await client.chat.completions.create({
            model: "deepseek-ai/DeepSeek-R1:novita",
            messages: [
                { role: "system", content: SIYA_PERSONALITY },
                { role: "user", content: userMessage },
            ],
        });

        const reply = response.choices[0].message.content;

        // Logic for Stickers/GIFs (Example: Kiss)
        if (userMessage.toLowerCase().includes("kiss")) {
            await ctx.reply("Muaaah! 💋");
            await ctx.replyWithSticker('CAACAgIAAxkBAAEL...'); // Yahan sticker ID dalna hoga
        } else {
            await ctx.reply(reply);
        }

    } catch (error) {
        console.error("Error:", error);
        ctx.reply("Oops! Siya thoda thak gayi hai. 😅");
    }
});

bot.launch();
console.log("Siya is now online! 🌸");
