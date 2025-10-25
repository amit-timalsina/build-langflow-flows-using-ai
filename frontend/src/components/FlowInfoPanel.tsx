import { ColorScheme } from "../hooks/useColorScheme";

interface FlowState {
  flow_id?: string;
  flow_name?: string;
  status?: string;
  node_count?: number;
  edge_count?: number;
  last_updated?: string;
}

interface FlowInfoPanelProps {
  flowState: FlowState | null;
  onRefresh: () => void;
}

export function FlowInfoPanel({ flowState, onRefresh }: FlowInfoPanelProps) {
  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-lg font-semibold text-slate-700 dark:text-slate-200">
          Current Flow
        </h2>
        <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
          Information about your active flow and recent activity.
        </p>
      </div>
      
      <div className="rounded-3xl border border-slate-200/60 bg-white/70 shadow-[0_35px_90px_-55px_rgba(15,23,42,0.45)] ring-1 ring-slate-200/50 backdrop-blur-sm dark:border-slate-800/70 dark:bg-slate-900/50 dark:shadow-[0_45px_95px_-60px_rgba(15,23,42,0.85)] dark:ring-slate-900/60">
        <div className="max-h-[50vh] overflow-y-auto p-6 sm:max-h-[40vh]">
          {!flowState?.flow_id ? (
            <div className="flex flex-col items-start justify-center gap-3 text-slate-600 dark:text-slate-300">
              <span className="text-base font-medium text-slate-700 dark:text-slate-200">
                No active flow.
              </span>
              <span className="text-sm text-slate-500 dark:text-slate-400">
                Start a conversation to create your first flow.
              </span>
            </div>
          ) : (
            <div className="space-y-4">
              <div className="flex items-center justify-between">
                <h3 className="text-lg font-medium text-slate-700 dark:text-slate-200">
                  {flowState.flow_name || "Untitled Flow"}
                </h3>
                <span className="rounded-full bg-green-100 px-2 py-1 text-xs font-medium text-green-800 dark:bg-green-900/20 dark:text-green-400">
                  {flowState.status || "Active"}
                </span>
              </div>
              
              <div className="grid grid-cols-2 gap-4 text-sm">
                <div>
                  <span className="text-slate-500 dark:text-slate-400">Nodes:</span>
                  <span className="ml-2 font-medium text-slate-700 dark:text-slate-200">
                    {flowState.node_count || 0}
                  </span>
                </div>
                <div>
                  <span className="text-slate-500 dark:text-slate-400">Edges:</span>
                  <span className="ml-2 font-medium text-slate-700 dark:text-slate-200">
                    {flowState.edge_count || 0}
                  </span>
                </div>
              </div>
              
              {flowState.flow_id && (
                <div className="pt-2">
                  <button
                    onClick={() => window.open(`http://localhost:7860/flows/${flowState.flow_id}`, "_blank")}
                    className="text-sm text-blue-600 hover:text-blue-800 dark:text-blue-400 dark:hover:text-blue-300"
                  >
                    View in Langflow →
                  </button>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
      
      <div>
        <h2 className="text-lg font-semibold text-slate-700 dark:text-slate-200">
          Quick Actions
        </h2>
        <p className="mt-1 text-sm text-slate-500 dark:text-slate-400">
          Common tasks and shortcuts.
        </p>
        
        <div className="mt-4 grid grid-cols-1 gap-3">
          <button
            onClick={onRefresh}
            className="rounded-lg border border-slate-200 bg-white px-4 py-2 text-sm font-medium text-slate-700 shadow-sm hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-slate-700"
          >
            Refresh Flow State
          </button>
          
          <button
            onClick={() => window.open("http://localhost:7860", "_blank")}
            className="rounded-lg border border-slate-200 bg-white px-4 py-2 text-sm font-medium text-slate-700 shadow-sm hover:bg-slate-50 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-200 dark:hover:bg-slate-700"
          >
            Open Langflow UI
          </button>
        </div>
      </div>
    </div>
  );
}
