# System Architecture
The AI Code Review Platform will use a microservices architecture, with separate services for code review, testing, and metrics.
## Service Boundaries
* Code Review Service: responsible for reviewing pull requests using CrewAI agents and semantic memory.
* Testing Service: responsible for performing automated testing of code.
* Metrics Service: responsible for providing code quality metrics.