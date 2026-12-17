import { StrictMode } from "react";
import { createRoot, type Root } from "react-dom/client";
import "./index.css";
import App from "./App";

const rootContainer: HTMLElement | null = document.getElementById("root");
if (!rootContainer) {
    throw new Error("Root container not found! Ensure index.html contains <div id=\"root\"></div>.");
}

const root: Root = createRoot(rootContainer);

root.render(
    <StrictMode>
        <App />
    </StrictMode>
);
