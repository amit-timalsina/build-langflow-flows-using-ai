import clsx from "clsx";

import { ChatKitPanel } from "./ChatKitPanel";
import { FlowInfoPanel } from "./FlowInfoPanel";
import { ThemeToggle } from "./ThemeToggle";
import { ColorScheme } from "../hooks/useColorScheme";
import { useFlowState } from "../hooks/useFlowState";

export default function Home({
  scheme,
  handleThemeChange,
}: {
  scheme: ColorScheme;
  handleThemeChange: (scheme: ColorScheme) => void;
}) {
  const { flowState, refreshFlowState } = useFlowState();

  const containerClass = clsx(
    "min-h-screen bg-gradient-to-br transition-colors duration-300",
    scheme === "dark"
      ? "from-slate-900 via-slate-950 to-slate-850 text-slate-100"
      : "from-slate-100 via-white to-slate-200 text-slate-900"
  );

  return (
    <div className={containerClass}>
      <div className="mx-auto flex min-h-screen w-full max-w-7xl flex-col-reverse gap-10 px-6 pt-4 pb-10 lg:flex-row">
        {/* Chat Panel */}
        <div className="relative w-full md:w-[55%] flex h-[90vh] items-stretch overflow-hidden rounded-3xl bg-white/80 shadow-[0_45px_90px_-45px_rgba(15,23,42,0.6)] ring-1 ring-slate-200/60 backdrop-blur md:h-[90vh] dark:bg-slate-900/70 dark:shadow-[0_45px_90px_-45px_rgba(15,23,42,0.85)] dark:ring-slate-800/60">
          <ChatKitPanel
            theme={scheme}
            onResponseEnd={refreshFlowState}
            onThemeRequest={handleThemeChange}
          />
        </div>
        
        {/* Info Panel */}
        <section className="flex-1 space-y-8 py-8">
          <header className="space-y-6">
            <div className="flex flex-wrap items-center justify-between gap-4">
              <div className="space-y-3">
                <h1 className="text-3xl font-semibold sm:text-4xl">
                  Langflow Flow Builder
                </h1>
                <p className="max-w-xl text-sm text-slate-600 dark:text-slate-300">
                  Create, modify, and test Langflow flows through natural language conversation.
                  Build complex workflows with AI agents, tools, and data processing components.
                </p>
              </div>
              <ThemeToggle value={scheme} onChange={handleThemeChange} />
            </div>
          </header>

          <FlowInfoPanel flowState={flowState} onRefresh={refreshFlowState} />
        </section>
      </div>
    </div>
  );
}