# Introduction and Problem Understanding

The proposed LLM agent was designed to support a retail chain on managing inventory by analysing local sales trends, checking warehouse inventory and assist in drafting purchase orders. However, it was found that the AI agent hallucinated sales figures which may cause decision made based on inaccurate information. It also ignores warehouse constraints which orders may exceed available inventory and attempted to order discontinued products which may cause invalid or unnecessary purchases occur. Therefore, a controlled agent architecture should be implemented to improve the accuracy and reliability of AI agent, ensure the agent compliance with business rules and prevent unauthorised or inappropriate actions during purchase order preparation.

# Prompt Engineering

Prompt engineering is the process of communicating with AI systems through using natural language by designing, refining and optimizing instructions to guide in generating relevant and appropriate outputs. Firstly, the company’s role definition for the AI agent is important to establish its responsibilities such as acting as a retail purchasing assistant responsible for analysing sales figures, checking warehouse inventory and preparing purchase orders. 

Next, clear and specific commands should be provided to guide the agent in performing its tasks. According to IBM, well-structured and specific prompts help to reduce ambiguity and improve relevant generated output. For example, the agent should only use retrieved sales figures, check available warehouse inventory before recommending purchase quantities and verify product status. In addition, constraints should be included to specify that the agent must not perform such as do not modify original sales or inventory records and do not submit purchase order without authorised approval. 

Lastly, uncertainty handling should be addressed by instructing the agent to request verification or notify responsible personnel when something unexpected happen such as missing, inconsistent or unclear information. However, prompt instructions alone are insufficient to guarantee AI agent will always follow the requirements. Therefore, additional mechanisms such as reliable data retrieval, backend validation and access controls are required.

# Context Engineering

Context engineering refers to the process of providing an AI agent with relevant and reliable information from external data sources. The agent requires reliable business data sources to access such as sales figures and historical sales records, warehouse database, product database on the details and availability status. Exact information should be retrieved from actual company instead of relying on its internal knowledge. Since there are different types of databases, relational databases such as MySQL or PostgreSQL are encouraged for warehouse stock or inventory details as to support efficient querying, filtering and joining across well-defined fields. 

In addition, to ensure the accuracy of data retrieved, the AI agent can check timestamps and validate missing or inconsistent information. Lastly, there is also data access and integrity where the company should implement access control to prevent the agent from accessing unauthorised store data. For example, only provide read-only access to original sales and inventory records which can prevent the agent from modifying the data.

# Harness Engineering

Harness engineering is designing and implementing the infrastructure and controls the surrounding of an AI agent. This can ensure the agent operates within predefined boundaries and follows authorised workflows. Firstly, the system should restrict the agent from accessing to company resources using access control and authorisation mechanisms. Several techniques can be implemented including Role-based Access Control (RBAC), Principle of Least Privilege and store-level access restrictions. For example, RBAC can assign different permissions based on agent’s responsibilities such as allowing it to retrieve sales records. 

Other than that, store-level access restriction can be applied to ensure an agent can only access its authorised records instead of accessing records from other stores. Authentication verifies the agent’s identity while authorisation determines which resources and actions can be access when it is permitted. Besides, human approval and backend validation are required to prevent the agent from executing risky actions. When purchasing any order, the agent can make comparison between the previous and current record and a backend validation can prevent agent from executing purchase order and allow human approval before final submission.

# Safety and Reliability
## Automated Validation and Fail-Safe Mechanism
Implementing above mechanism allows the agent to validate product status and purchasing order before proceed to final submission. Besides, the agent should also check requested quantity against inventory and sales history, reject any invalid or suspicious purchase orders. If there is any missing, outdated or inconsistent information, process should be stopped and request verification instead of making assumptions. If the purchase order passes the automated validation, approval is still required from authorised employee before final submission. This ensures that the AI agent cannot independently execute purchasing transactions.

## Human-in-the-loop and Monitoring
This process should be applied in the company as it is vital to have human participates in the operation, supervision or decision-making. Notifications or alerts can be provided when there is human approval required for high-risk purchasing decisions, errors or suspicious activities occur. Other than that, the team can monitor unusual purchasing patterns or repeated failed attempts which allows improvement to be made in the future. The system should also record the agent’s activities including retrieved information, recommendations, validation results and other to allow company to investigate errors.

## Testing and Continuous Improvement
The company should evaluate the system before and after deployment and continuously make improvement. Apart from that, evaluation should be done to check whether the agent retrieves correct information, testing whether any invalid purchase orders are blocked and use in different test scenarios such as discontinued products or insufficient warehouse stock. Performance is also monitored and update validation rules when necessary.

# System Architecture Diagram
![Proposed System Architecture](SystemArchitecture.drawio.png)

# Conclusion
It is important to have harness engineering together with safety and reliability mechanisms to develop a production-ready AI agent. These allows AI agent to follow clear instructions, retrieve accurate information or data and operates within authorized boundaries. In addition, backend validation, human approval and continuous monitoring is required as it can reduce the risk of incorrect recommendations and help in monitoring suspicious activities. Therefore, the retail chain can improve the accuracy, security and reliability of AI-driven inventory management process.

# References
Anthropic. (2025, September 29). Effective context engineering for AI agents. Anthropic. AnthropicAI. https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
Chen, D. S. (2026, March 5). What is harness engineering? The discipline that makes AI agents reliable. Harness Engineering. https://harness-engineering.ai/blog/what-is-harness-engineering/
Noble, J. (2026, April 28). Context engineering. Ibm.Com. https://www.ibm.com/think/topics/context-engineering
Stryker, C. (2025, July 8). What is human-in-the-Loop? Ibm.Com. https://www.ibm.com/think/topics/human-in-the-loop
