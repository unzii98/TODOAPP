import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    extend: {
      colors: {
        background: "var(--background)",
        foreground: "var(--foreground)",
        primary: {
          DEFAULT: "var(--primary)",
          hover: "var(--primary-hover)",
        },
        success: "var(--success)",
        danger: "var(--danger)",
        cardBg: "var(--card-bg)",
        border: "var(--border)",
        heading: "var(--heading)",
        text: "var(--text)",
        textMuted: "var(--text-muted)",
      },
    },
  },
  plugins: [],
};

export default config;