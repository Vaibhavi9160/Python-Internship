import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
// Note: @vitejs/plugin-react and vite are required dependencies
// Install with: npm install

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true,
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8000',
        changeOrigin: true,
        rewrite: (path: string) => path.replace(/^\/api/, ''),
      },
    },
  },
  build: {
    outDir: 'dist',
    sourcemap: true,
  },
})
