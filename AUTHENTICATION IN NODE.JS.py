const express = require("express");
const bodyParser = require("body-parser");
const bcrypt = require("bcrypt");

const app = express();
const PORT = 3000;

// Middleware
app.use(bodyParser.json());

// In-memory storage (instead of DB)
let users = [];

/**
 * POST /register
 * Accepts username & password, hashes password, stores user
 */
app.post("/register", async (req, res) => {
  const { username, password } = req.body;

  // Check if user already exists
  const existingUser = users.find(u => u.username === username);
  if (existingUser) {
    return res.status(400).json({ message: "User already exists" });
  }

  // Hash password
  const hashedPassword = await bcrypt.hash(password, 10);

  // Store user
  users.push({ username, password: hashedPassword });
  res.json({ message: "User registered successfully" });
});

/**
 * POST /login
 * Verifies username & password
 */
app.post("/login", async (req, res) => {
  const { username, password } = req.body;

  const user = users.find(u => u.username === username);
  if (!user) {
    return res.status(400).json({ message: "Invalid credentials" });
  }

  // Compare password with hashed password
  const isMatch = await bcrypt.compare(password, user.password);

  if (isMatch) {
    res.json({ message: "Login Successful" });
  } else {
    res.status(400).json({ message: "Invalid credentials" });
  }
});

// Start server
app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});