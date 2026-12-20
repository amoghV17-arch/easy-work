import { renderToStaticMarkup } from "react-dom/server";
import { expect, test } from "vitest";
import { App } from "./App";

test("renders the application title", () => {
  expect(renderToStaticMarkup(<App />)).toContain("<h1>EASY-WORK</h1>");
});
