
const express = require("express");

const app = express();

app.use(express.json({ limit: "1mb" }));

const PORT = process.env.PORT || 10000;

const BREVO_API_KEY = process.env.BREVO_API_KEY;
const EMAIL_FROM = process.env.EMAIL_FROM;
const EMAIL_FROM_NAME =
  process.env.EMAIL_FROM_NAME || "Chick Cherry";

// Health endpoint
app.get("/health", (req, res) => {
  res.status(200).json({
    success: true,
    message: "Chick Cherry email service is running",
  });
});

// Send email through Brevo
app.post("/send-email", async (req, res) => {
  try {
    if (!BREVO_API_KEY || !EMAIL_FROM) {
      console.error("Brevo configuration is missing.");

      return res.status(500).json({
        success: false,
        error: "Email service is not configured",
      });
    }

    const { to, subject, html, text } = req.body || {};

    if (
      typeof to !== "string" ||
      !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(to)
    ) {
      return res.status(400).json({
        success: false,
        error: "A valid recipient email is required",
      });
    }

    if (
      typeof subject !== "string" ||
      !subject.trim() ||
      (!html && !text)
    ) {
      return res.status(400).json({
        success: false,
        error: "Subject and email content are required",
      });
    }

    if (
      (html && typeof html !== "string") ||
      (text && typeof text !== "string")
    ) {
      return res.status(400).json({
        success: false,
        error: "Invalid email content",
      });
    }

    const payload = {
      sender: {
        name: EMAIL_FROM_NAME,
        email: EMAIL_FROM,
      },
      to: [
        {
          email: to,
        },
      ],
      subject: subject,
      ...(html ? { htmlContent: html } : {}),
      ...(!html && text ? { textContent: text } : {}),
    };

    const response = await fetch(
      "https://api.brevo.com/v3/smtp/email",
      {
        method: "POST",
        headers: {
          "accept": "application/json",
          "api-key": BREVO_API_KEY,
          "content-type": "application/json",
        },
        body: JSON.stringify(payload),
        signal: AbortSignal.timeout(15000),
      }
    );

    const result = await response.json();

    if (!response.ok) {
      console.error("Brevo API error:", {
        status: response.status,
        code: result.code || "UNKNOWN",
        message: result.message || "Email rejected",
      });

      return res.status(502).json({
        success: false,
        error: "Brevo rejected the email request",
      });
    }

    console.log("Brevo accepted email:", result.messageId);

    return res.status(200).json({
      success: true,
      message: "Email accepted by Brevo",
      messageId: result.messageId,
    });

  } catch (error) {
    console.error("Email service error:", error.message);

    return res.status(502).json({
      success: false,
      error: "Unable to send email",
    });
  }
});

// Invalid JSON handler
app.use((err, req, res, next) => {
  if (err instanceof SyntaxError && err.status === 400) {
    return res.status(400).json({
      success: false,
      error: "Invalid JSON",
    });
  }

  console.error("Server error:", err.message);

  return res.status(500).json({
    success: false,
    error: "Internal server error",
  });
});

app.listen(PORT, "0.0.0.0", () => {
  console.log(`Email service running on port ${PORT}`);
});
