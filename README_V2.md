# Todo
- How to provide all the components (291) to llm?
- Need to update the FlowSpec and EdgeSpec to accomodate all the 291 components.
- Add retry mechanism for invalid output by the agent.


- Currently, we are providing 28 components across 11 categories
- How to say a calculator component is a tool?
-> We can say. but tricky to find how to automate this for all the components.
- EdgeSpec has connection_type field but this can be deterministically computed from the souce and target node.