/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './**/templates/**/*.html',
    './**/static/**/*.js',
  ],
  theme: {
    extend: {
      colors: {
        'accent-green': '#10b981', // Emerald 500
        'light-gray': '#f8f8f8',
      },
      fontFamily: {
        sans: ['Inter', 'sans-serif'],
      },
    },
  },
  plugins: [],
}
