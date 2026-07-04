export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        sans: ["Inter", "ui-sans-serif", "system-ui"],
        mono: ["JetBrains Mono", "ui-monospace", "SFMono-Regular"]
      },
      colors: {
        ink: "#111827",
        panel: "#f8fafc",
        accent: "#0f766e",
        rose: "#be123c"
      }
    }
  },
  plugins: []
};
