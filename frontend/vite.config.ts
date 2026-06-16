import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import path from "node:path";

export default defineConfig({
    plugins: [
        react(),
    ],

    resolve: {
        alias: {
            "@": path.resolve(
                __dirname,
                "./src",
            ),
        },
    },

    server: {
        host: "0.0.0.0",

        port: 5173,

        strictPort: true,

        proxy: {
            "/api": {
                target:
                    process.env
                        .VITE_API_URL ??
                    "http://localhost:8000",

                changeOrigin: true,

                secure: false,
            },
        },
    },

    preview: {
        host: "0.0.0.0",

        port: 4173,
    },

    build: {
        outDir: "dist",

        sourcemap: true,

        target: "es2022",

        chunkSizeWarningLimit: 1000,
    },

    test: {
        globals: true,

        environment: "jsdom",

        setupFiles: [
            "./src/tests/setup.ts",
        ],

        coverage: {
            provider: "v8",

            reporter: [
                "text",
                "html",
                "lcov",
            ],

            reportsDirectory:
                "./coverage",

            exclude: [
                "node_modules/",
                "dist/",
                "src/tests/",
            ],
        },
    },
});
