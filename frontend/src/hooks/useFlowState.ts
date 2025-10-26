import { useCallback, useEffect, useState } from "react";
import { config } from "../lib/config";

interface FlowState {
  flow_id?: string;
  flow_name?: string;
  status?: string;
  node_count?: number;
  edge_count?: number;
  last_updated?: string;
}

export function useFlowState(threadId: string | null) {
  const [flowState, setFlowState] = useState<FlowState | null>(null);

  const refreshFlowState = useCallback(async () => {
    if (!threadId) {
      console.log("useFlowState: No thread ID, clearing state");
      setFlowState(null);
      return;
    }

    console.log("useFlowState: Fetching flow state for thread:", threadId);
    console.log("useFlowState: API URL:", `${config.apiBaseUrl}/flow-state/${threadId}`);

    try {
      const response = await fetch(`${config.apiBaseUrl}/flow-state/${threadId}`);
      console.log("useFlowState: Response status:", response.status);
      
      if (response.ok) {
        const data = await response.json();
        console.log("useFlowState: Received data:", data);
        
        setFlowState({
          flow_id: data.flow_id,
          flow_name: data.flow_name,
          status: data.status,
          node_count: data.node_count,
          edge_count: data.edge_count,
        });
        
        console.log("useFlowState: State updated successfully");
      } else {
        console.warn("useFlowState: Flow state not found for thread:", threadId, "Status:", response.status);
        setFlowState(null);
      }
    } catch (error) {
      console.error("useFlowState: Failed to refresh flow state:", error);
      setFlowState(null);
    }
  }, [threadId]);

  // Auto-refresh when threadId changes
  useEffect(() => {
    refreshFlowState();
  }, [threadId, refreshFlowState]);

  return {
    flowState,
    refreshFlowState,
  };
}
