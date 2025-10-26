import { useState } from "react";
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
  const [threadId, setThreadId] = useState<string | null>(null);
  const { flowState, refreshFlowState } = useFlowState(threadId);

  const containerClass = clsx(
    "min-h-screen bg-gradient-to-br transition-colors duration-300",
    scheme === "dark"
      ? "from-slate-900 via-slate-950 to-slate-850 text-slate-100"
      : "from-slate-100 via-white to-slate-200 text-slate-900"
  );

  return (
    <div className={containerClass}>
      {/* Background decoration */}
      <div className="absolute inset-0 overflow-hidden">
        <div className="absolute -right-1/4 -top-1/4 h-96 w-96 rounded-full bg-blue-500/10 blur-3xl dark:bg-blue-500/5" />
        <div className="absolute -bottom-1/4 -left-1/4 h-96 w-96 rounded-full bg-purple-500/10 blur-3xl dark:bg-purple-500/5" />
      </div>

      <div className="relative mx-auto flex min-h-screen w-full max-w-[1800px] flex-col-reverse gap-6 px-4 pt-6 pb-10 lg:flex-row lg:px-8">
        {/* Chat Panel */}
        <div className="relative w-full flex h-[calc(100vh-10rem)] items-stretch overflow-hidden rounded-3xl bg-white/90 shadow-2xl shadow-slate-200/50 ring-1 ring-slate-200/60 backdrop-blur-xl transition-all lg:h-[calc(100vh-5rem)] lg:w-[58%] dark:bg-slate-900/80 dark:shadow-slate-950/50 dark:ring-slate-800/60">
          <div className="absolute inset-0 bg-gradient-to-br from-blue-500/5 to-purple-500/5 dark:from-blue-500/10 dark:to-purple-500/10" />
          <div className="relative w-full">
            <ChatKitPanel
              theme={scheme}
              onResponseEnd={refreshFlowState}
              onThemeRequest={handleThemeChange}
              onThreadChange={(id) => {
                console.log("Home: Thread changed to:", id);
                setThreadId(id);
                if (id) {
                  console.log("Home: Refreshing flow state for new thread");
                  refreshFlowState();
                }
              }}
            />
          </div>
        </div>
        
        {/* Info Panel */}
        <section className="flex-1 space-y-6 py-2 lg:py-8">
          <header className="space-y-4">
            <div className="flex flex-wrap items-start justify-between gap-4">
              <div className="space-y-2">
                <div className="flex items-center gap-3">
                  <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-gradient-to-br from-blue-500 to-purple-600 shadow-lg shadow-blue-500/30">
                    <svg className="h-7 w-7 text-white" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M13 10V3L4 14h7v7l9-11h-7z" />
                    </svg>
                  </div>
                  <div>
                    <h1 className="text-2xl font-bold tracking-tight sm:text-3xl">
                      Langflow Flow Builder
                    </h1>
                    <p className="text-sm text-slate-500 dark:text-slate-400">
                      AI-powered workflow creation
                    </p>
                  </div>
                </div>
                <p className="max-w-xl text-sm leading-relaxed text-slate-600 dark:text-slate-400">
                  Create, modify, and test Langflow flows through natural language.
                  Watch as AI agents build complex workflows with real-time progress updates.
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