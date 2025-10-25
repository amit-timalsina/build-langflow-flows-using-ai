import { ColorScheme } from "../hooks/useColorScheme";

interface ThemeToggleProps {
  value: ColorScheme;
  onChange: (value: ColorScheme) => void;
}

export function ThemeToggle({ value, onChange }: ThemeToggleProps) {
  return (
    <div className="flex items-center gap-2">
      <span className="text-sm font-medium text-slate-600 dark:text-slate-300">
        Theme
      </span>
      <div className="flex rounded-lg border border-slate-200 bg-white p-1 dark:border-slate-700 dark:bg-slate-800">
        <button
          onClick={() => onChange("light")}
          className={`rounded-md px-3 py-1 text-sm font-medium transition-colors ${
            value === "light"
              ? "bg-slate-100 text-slate-900 dark:bg-slate-700 dark:text-slate-100"
              : "text-slate-600 hover:text-slate-900 dark:text-slate-300 dark:hover:text-slate-100"
          }`}
        >
          Light
        </button>
        <button
          onClick={() => onChange("dark")}
          className={`rounded-md px-3 py-1 text-sm font-medium transition-colors ${
            value === "dark"
              ? "bg-slate-100 text-slate-900 dark:bg-slate-700 dark:text-slate-100"
              : "text-slate-600 hover:text-slate-900 dark:text-slate-300 dark:hover:text-slate-100"
          }`}
        >
          Dark
        </button>
      </div>
    </div>
  );
}