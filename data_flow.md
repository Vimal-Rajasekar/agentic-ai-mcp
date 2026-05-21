# Data Flow
The data flow between the services is as follows:
1. Code Review Service receives pull requests from Version Control System.
2. Code Review Service sends reviewed code to Testing Service.
3. Testing Service performs automated testing and sends results to Metrics Service.
4. Metrics Service provides code quality metrics and sends them to Code Review Service.