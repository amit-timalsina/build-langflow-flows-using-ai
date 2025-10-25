import { useCallback, useEffect, useState } from "react";

export type ColorScheme = "light" | "dark";

export function useColorScheme() {
  const [scheme, setScheme] = useState<ColorScheme>(() => {
    // Check localStorage first
    const stored = localStorage.getItem("color-scheme");
    if (stored === "light" || stored === "dark") {
      return stored;
    }
    
    // Check system preference
    if (typeof window !== "undefined" && window.matchMedia("(prefers-color-scheme: dark)").matches) {
      return "dark";
    }
    
    return "light";
  });

  const handleSchemeChange = useCallback((newScheme: ColorScheme) => {
    setScheme(newScheme);
    localStorage.setItem("color-scheme", newScheme);
  }, []);

  useEffect(() => {
    // Apply theme to document
    document.documentElement.setAttribute("data-theme", scheme);
  }, [scheme]);

  return {
    scheme,
    setScheme: handleSchemeChange,
  };
}