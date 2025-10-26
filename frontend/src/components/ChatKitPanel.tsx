import { useCallback, useState } from "react";
import { ChatKit, useChatKit } from "@openai/chatkit-react";

import { ColorScheme } from "../hooks/useColorScheme";
import { config } from "../lib/config";

interface ChatKitPanelProps {
  theme: ColorScheme;
  onResponseEnd?: () => void;
  onThemeRequest?: (theme: ColorScheme) => void;
  onThreadChange?: (threadId: string | null) => void;
}

export function ChatKitPanel({
  theme,
  onResponseEnd,
  onThemeRequest,
  onThreadChange,
}: ChatKitPanelProps) {
  const [composerPlaceholder, setComposerPlaceholder] = useState(
    "Describe the Langflow flow you want to create..."
  );
  const BUSY_PLACEHOLDER = "Creating your flow...";

  const setBusy = useCallback((busy: boolean) => {
    setComposerPlaceholder(
      busy ? BUSY_PLACEHOLDER : "Describe the Langflow flow you want to create..."
    );
  }, []);

  const chatkit = useChatKit({
    api: {
      url: config.apiBaseUrl,
      domainKey: config.chatkitApiDomainKey,
    },
    theme,
    header: {},
    startScreen: {
      greeting: "Welcome to Langflow Flow Builder! 🚀",
      prompts: [
        {
          label: "Simple chatbot",
          prompt: "Create a simple chatbot that answers questions",
          icon: "sparkle",
        },
        {
          label: "Calculator flow",
          prompt: "Build a calculator with tools for math operations",
          icon: "cube",
        },
        {
          label: "Data processor",
          prompt: "Create a data processing flow",
          icon: "calendar",
        },
        {
          label: "Support agent",
          prompt: "Make a customer support agent",
          icon: "sparkle",
        },
      ],
    },
    composer: {
      placeholder: composerPlaceholder,
      attachments: {
        enabled: false,
      },
    },
    onClientTool: async (invocation) => {
      if (invocation.name === "switch_theme") {
        const requested = invocation.params.theme;
        if (requested === "light" || requested === "dark") {
          onThemeRequest?.(requested);
          return { success: true };
        }
        return { success: false };
      }
      return { success: false };
    },
    onResponseStart: () => {
      setBusy(true);
    },
    onResponseEnd: () => {
      setBusy(false);
      onResponseEnd?.();
    },
    onThreadChange: ({ threadId }) => {
      setBusy(false);
      onThreadChange?.(threadId ?? null);
    },
    onError: ({ error }) => {
      console.error("ChatKit error", error);
      setBusy(false);
    },
  });

  return (
    <div className="relative h-full w-full overflow-hidden">
      <div className="pointer-events-none absolute left-5 top-5 z-10 rounded-full border border-slate-200/60 bg-white/85 px-4 py-1 text-xs font-semibold uppercase tracking-wide text-slate-600 shadow-sm dark:border-slate-700/60 dark:bg-slate-900/70 dark:text-slate-300">
        Langflow Flow Builder
      </div>
      <ChatKit control={chatkit.control} className="block h-full w-full" />
    </div>
  );
}