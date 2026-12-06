import { defineConfig } from "vite";

export default defineConfig({
  server: {
    proxy: {
      "/health": "http://127.0.0.1:8000",
      "/api/chat": "http://127.0.0.1:8000",
      "/api/sandbox": "http://127.0.0.1:8000",
      "/api/demo/evaluation": "http://127.0.0.1:8000",
    },
  },
});
