import { useCallback, useState } from "react";

interface FlowState {
  flow_id?: string;
  flow_name?: string;
  status?: string;
  node_count?: number;
  edge_count?: number;
  last_updated?: string;
}

export function useFlowState() {
  const [flowState, setFlowState] = useState<FlowState | null>(null);

  const refreshFlowState = useCallback(async () => {
    try {
      // TODO: Implement actual API call to get flow state
      // For now, just return a mock state
      console.log("Refreshing flow state...");
    } catch (error) {
      console.error("Failed to refresh flow state:", error);
    }
  }, []);

  return {
    flowState,
    refreshFlowState,
  };
}
