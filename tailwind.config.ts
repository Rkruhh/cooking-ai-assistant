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
        cream: {
          50: "#fefbf8",
          100: "#fdf7f0",
          200: "#f9ede0",
          300: "#f4e0c8",
          400: "#ecc8a3",
          500: "#e3b07d",
          600: "#d8965a",
          700: "#c47a45",
          800: "#a0643a",
          900: "#825333",
        },
        orange: {
          50: "#fff7ed",
          100: "#ffedd5",
          200: "#fed7aa",
          300: "#fdba74",
          400: "#fb923c",
          500: "#f97316",
          600: "#ea580c",
          700: "#c2410c",
          800: "#9a3412",
          900: "#7c2d12",
        },
        brown: {
          50: "#faf7f4",
          100: "#f5ede6",
          200: "#ead9cd",
          300: "#dcc0a8",
          400: "#c9a082",
          500: "#b8845f",
          600: "#a66d4a",
          700: "#8a573d",
          800: "#714836",
          900: "#5d3d2f",
        },
      },
    },
  },
  plugins: [],
};
export default config;
